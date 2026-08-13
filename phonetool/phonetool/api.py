# Copyright (c) 2024, Your Company and contributors
# For license information, please see license.txt

"""
PhoneTool API — Whitelisted endpoints for the Vue.js frontend.

All endpoints are accessible at:
    /api/method/phonetool.phonetool.api.<function_name>
"""

import frappe
from frappe import _


@frappe.whitelist(allow_guest=True)
def search_employees(query="", department="", location="", skill="", page=1, page_size=20):
    """
    Search employees with optional filters. Returns paginated results
    with merged Employee + Phonetool Profile data.

    Args:
        query: Free-text search (matches name, nickname, designation, employee ID)
        department: Filter by department name
        location: Filter by office location
        skill: Filter by skill name
        page: Page number (1-indexed)
        page_size: Results per page (max 50)

    Returns:
        dict: { results: [...], total_count: int, page: int, page_size: int }
    """
    page = max(1, int(page))
    page_size = min(50, max(1, int(page_size)))
    offset = (page - 1) * page_size

    # Base conditions
    conditions = ["e.status = 'Active'"]
    values = {}

    # Free-text search
    if query:
        query_like = f"%{query}%"
        conditions.append("""(
            e.employee_name LIKE %(query)s
            OR e.name LIKE %(query)s
            OR e.designation LIKE %(query)s
            OR e.department LIKE %(query)s
            OR pp.nickname LIKE %(query)s
        )""")
        values["query"] = query_like

    # Department filter
    if department:
        conditions.append("e.department = %(department)s")
        values["department"] = department

    # Location filter
    if location:
        conditions.append("pp.office_location = %(location)s")
        values["location"] = location

    # Skill filter (requires join to child table)
    skill_join = ""
    if skill:
        skill_join = "INNER JOIN `tabEmployee Skill` es ON es.parent = pp.name"
        conditions.append("es.skill_name LIKE %(skill)s")
        values["skill"] = f"%{skill}%"

    where_clause = " AND ".join(conditions)

    # Count total results
    count_sql = f"""
        SELECT COUNT(DISTINCT e.name)
        FROM `tabEmployee` e
        LEFT JOIN `tabPhonetool Profile` pp ON pp.employee = e.name
        {skill_join}
        WHERE {where_clause}
    """
    total_count = frappe.db.sql(count_sql, values)[0][0]

    # Fetch paginated results
    data_sql = f"""
        SELECT DISTINCT
            e.name as employee_id,
            e.employee_name,
            e.image,
            e.designation,
            e.department,
            e.company,
            e.cell_number as cell_phone,
            e.company_email,
            e.reports_to,
            pp.nickname,
            pp.office_location,
            pp.bio
        FROM `tabEmployee` e
        LEFT JOIN `tabPhonetool Profile` pp ON pp.employee = e.name
        {skill_join}
        WHERE {where_clause}
        ORDER BY e.employee_name ASC
        LIMIT %(page_size)s OFFSET %(offset)s
    """
    values["page_size"] = page_size
    values["offset"] = offset

    results = frappe.db.sql(data_sql, values, as_dict=True)

    return {
        "results": results,
        "total_count": total_count,
        "page": page,
        "page_size": page_size,
    }


@frappe.whitelist(allow_guest=True)
def get_employee_profile(employee_id):
    """
    Get the full profile for a single employee.
    Merges Employee data + Phonetool Profile + Skills.

    Args:
        employee_id: The Employee record name (e.g., HR-EMP-00001)

    Returns:
        dict: Complete profile data
    """
    if not employee_id:
        frappe.throw(_("Employee ID is required"))

    # Get base employee data
    employee = frappe.get_doc("Employee", employee_id)

    profile_data = {
        "employee_id": employee.name,
        "employee_name": employee.employee_name,
        "image": employee.image,
        "designation": employee.designation,
        "department": employee.department,
        "company": employee.company,
        "date_of_joining": employee.date_of_joining,
        "date_of_birth": employee.date_of_birth,
        "cell_phone": employee.cell_number,
        "company_email": employee.company_email or employee.prefered_email,
        "personal_email": employee.personal_email,
        "reports_to": employee.reports_to,
        "reports_to_name": None,
        "reports_to_image": None,
        "reports_to_designation": None,
        "gender": employee.gender,
        "status": employee.status,
    }

    # Fetch manager info
    if employee.reports_to:
        manager = frappe.db.get_value(
            "Employee",
            employee.reports_to,
            ["employee_name", "image", "designation", "department"],
            as_dict=True,
        )
        if manager:
            profile_data["reports_to_name"] = manager.employee_name
            profile_data["reports_to_image"] = manager.image
            profile_data["reports_to_designation"] = manager.designation

    # Fetch direct reports
    direct_reports = frappe.get_all(
        "Employee",
        filters={"reports_to": employee_id, "status": "Active"},
        fields=["name as employee_id", "employee_name", "image", "designation", "department"],
        order_by="employee_name ASC",
    )
    profile_data["direct_reports"] = direct_reports

    # Fetch Phonetool Profile (extended data)
    phonetool_profile = frappe.db.get_value(
        "Phonetool Profile",
        {"employee": employee_id},
        [
            "name", "nickname", "pronouns", "bio", "fun_fact",
            "slack_handle", "github_handle", "linkedin_url",
            "timezone", "office_location", "floor", "desk_number",
        ],
        as_dict=True,
    )

    if phonetool_profile:
        profile_data.update({
            "profile_id": phonetool_profile.name,
            "nickname": phonetool_profile.nickname,
            "pronouns": phonetool_profile.pronouns,
            "bio": phonetool_profile.bio,
            "fun_fact": phonetool_profile.fun_fact,
            "slack_handle": phonetool_profile.slack_handle,
            "github_handle": phonetool_profile.github_handle,
            "linkedin_url": phonetool_profile.linkedin_url,
            "timezone": phonetool_profile.timezone,
            "office_location": phonetool_profile.office_location,
            "floor": phonetool_profile.floor,
            "desk_number": phonetool_profile.desk_number,
        })

        # Fetch skills
        skills = frappe.get_all(
            "Employee Skill",
            filters={"parent": phonetool_profile.name},
            fields=["skill_name", "proficiency"],
            order_by="skill_name ASC",
        )
        profile_data["skills"] = skills
    else:
        profile_data.update({
            "profile_id": None,
            "nickname": None, "pronouns": None, "bio": None,
            "fun_fact": None, "slack_handle": None, "github_handle": None,
            "linkedin_url": None, "timezone": None, "office_location": None,
            "floor": None, "desk_number": None, "skills": [],
        })

    # Fetch office location details if set
    if profile_data.get("office_location"):
        office = frappe.get_doc("Office Location", profile_data["office_location"])
        profile_data["office_details"] = {
            "location_name": office.location_name,
            "address": office.address,
            "city": office.city,
            "country": office.country,
            "floor_plan_image": office.floor_plan_image,
        }

    return profile_data


@frappe.whitelist(allow_guest=True)
def get_org_tree(root_employee=None, max_depth=5):
    """
    Build the organizational hierarchy tree from the reports_to field.

    Args:
        root_employee: Starting employee ID (defaults to top-level with no manager)
        max_depth: Maximum depth to traverse (prevent runaway recursion)

    Returns:
        list: Nested tree structure
    """
    max_depth = min(10, max(1, int(max_depth)))

    def build_node(employee_id, depth=0):
        if depth >= max_depth:
            return None

        emp = frappe.db.get_value(
            "Employee",
            employee_id,
            ["name", "employee_name", "image", "designation", "department"],
            as_dict=True,
        )
        if not emp:
            return None

        node = {
            "employee_id": emp.name,
            "employee_name": emp.employee_name,
            "image": emp.image,
            "designation": emp.designation,
            "department": emp.department,
            "children": [],
        }

        # Get direct reports
        children = frappe.get_all(
            "Employee",
            filters={"reports_to": employee_id, "status": "Active"},
            fields=["name"],
            order_by="employee_name ASC",
        )

        for child in children:
            child_node = build_node(child.name, depth + 1)
            if child_node:
                node["children"].append(child_node)

        return node

    if root_employee:
        tree = build_node(root_employee)
        return [tree] if tree else []
    else:
        # Find top-level employees (no manager, or manager not active)
        roots = frappe.db.sql("""
            SELECT e.name
            FROM `tabEmployee` e
            WHERE e.status = 'Active'
            AND (
                e.reports_to IS NULL
                OR e.reports_to = ''
                OR e.reports_to NOT IN (
                    SELECT name FROM `tabEmployee` WHERE status = 'Active'
                )
            )
            ORDER BY e.employee_name ASC
        """, as_dict=True)

        tree = []
        for root in roots:
            node = build_node(root.name)
            if node:
                tree.append(node)
        return tree


@frappe.whitelist(allow_guest=True)
def get_department_list():
    """
    Get all departments with employee counts and department head.

    Returns:
        list: [{ department, employee_count, head_name, head_image, ... }]
    """
    departments = frappe.db.sql("""
        SELECT
            d.name as department,
            d.company,
            COUNT(e.name) as employee_count
        FROM `tabDepartment` d
        LEFT JOIN `tabEmployee` e ON e.department = d.name AND e.status = 'Active'
        WHERE d.is_group = 0
        GROUP BY d.name, d.company
        HAVING employee_count > 0
        ORDER BY d.name ASC
    """, as_dict=True)

    # Enrich with department head info
    for dept in departments:
        # Try to find a department head (employee with no reports_to in same dept,
        # or use the most senior employee)
        head = frappe.db.sql("""
            SELECT name, employee_name, image, designation
            FROM `tabEmployee`
            WHERE department = %(dept)s AND status = 'Active'
            ORDER BY
                CASE WHEN reports_to IS NULL OR reports_to = '' THEN 0 ELSE 1 END,
                date_of_joining ASC
            LIMIT 1
        """, {"dept": dept.department}, as_dict=True)

        if head:
            dept["head_employee_id"] = head[0].name
            dept["head_name"] = head[0].employee_name
            dept["head_image"] = head[0].image
            dept["head_designation"] = head[0].designation

    return departments


@frappe.whitelist(allow_guest=True)
def get_team_members(department):
    """
    Get all active employees in a department.

    Args:
        department: Department name

    Returns:
        list: Employee records
    """
    if not department:
        frappe.throw(_("Department is required"))

    return frappe.get_all(
        "Employee",
        filters={"department": department, "status": "Active"},
        fields=[
            "name as employee_id", "employee_name", "image",
            "designation", "company_email", "cell_number as cell_phone",
            "reports_to", "date_of_joining",
        ],
        order_by="employee_name ASC",
    )


@frappe.whitelist(allow_guest=True)
def get_upcoming_celebrations(days=30):
    """
    Get upcoming birthdays and work anniversaries within N days.

    Args:
        days: Number of days to look ahead (default 30)

    Returns:
        dict: { birthdays: [...], anniversaries: [...] }
    """
    days = min(90, max(1, int(days)))

    today = frappe.utils.today()

    # Birthdays: match month-day within the date range
    birthdays = frappe.db.sql("""
        SELECT
            name as employee_id,
            employee_name,
            image,
            designation,
            department,
            date_of_birth,
            DATEDIFF(
                DATE_ADD(
                    DATE(CONCAT(YEAR(%(today)s), '-', MONTH(date_of_birth), '-', DAY(date_of_birth))),
                    INTERVAL IF(
                        DATE(CONCAT(YEAR(%(today)s), '-', MONTH(date_of_birth), '-', DAY(date_of_birth))) < %(today)s,
                        1, 0
                    ) YEAR
                ),
                %(today)s
            ) as days_until
        FROM `tabEmployee`
        WHERE status = 'Active'
        AND date_of_birth IS NOT NULL
        HAVING days_until >= 0 AND days_until <= %(days)s
        ORDER BY days_until ASC
    """, {"today": today, "days": days}, as_dict=True)

    # Work anniversaries: match month-day of date_of_joining
    anniversaries = frappe.db.sql("""
        SELECT
            name as employee_id,
            employee_name,
            image,
            designation,
            department,
            date_of_joining,
            YEAR(%(today)s) - YEAR(date_of_joining) as years_of_service,
            DATEDIFF(
                DATE_ADD(
                    DATE(CONCAT(YEAR(%(today)s), '-', MONTH(date_of_joining), '-', DAY(date_of_joining))),
                    INTERVAL IF(
                        DATE(CONCAT(YEAR(%(today)s), '-', MONTH(date_of_joining), '-', DAY(date_of_joining))) < %(today)s,
                        1, 0
                    ) YEAR
                ),
                %(today)s
            ) as days_until
        FROM `tabEmployee`
        WHERE status = 'Active'
        AND date_of_joining IS NOT NULL
        AND date_of_joining < %(today)s
        HAVING days_until >= 0 AND days_until <= %(days)s
        ORDER BY days_until ASC
    """, {"today": today, "days": days}, as_dict=True)

    return {
        "birthdays": birthdays,
        "anniversaries": anniversaries,
    }


@frappe.whitelist(allow_guest=True)
def get_office_locations():
    """
    Get all office locations with employee counts.

    Returns:
        list: Office location records with counts
    """
    locations = frappe.db.sql("""
        SELECT
            ol.name as location_id,
            ol.location_name,
            ol.address,
            ol.city,
            ol.country,
            ol.latitude,
            ol.longitude,
            ol.floor_plan_image,
            ol.total_floors,
            COUNT(pp.name) as employee_count
        FROM `tabOffice Location` ol
        LEFT JOIN `tabPhonetool Profile` pp ON pp.office_location = ol.name
        GROUP BY ol.name
        ORDER BY ol.location_name ASC
    """, as_dict=True)

    return locations


@frappe.whitelist(allow_guest=True)
def get_skills_directory():
    """
    Get all unique skills with employee counts (for filtering/browsing).

    Returns:
        list: [{ skill_name, count }]
    """
    return frappe.db.sql("""
        SELECT
            es.skill_name,
            COUNT(DISTINCT pp.employee) as employee_count
        FROM `tabEmployee Skill` es
        INNER JOIN `tabPhonetool Profile` pp ON es.parent = pp.name
        GROUP BY es.skill_name
        ORDER BY employee_count DESC, es.skill_name ASC
    """, as_dict=True)


@frappe.whitelist(allow_guest=True)
def update_my_profile(profile_data):
    """
    Allow the logged-in user to update their own Phonetool Profile.
    Only the profile owner can update their data.

    Args:
        profile_data: dict with updatable fields

    Returns:
        dict: Updated profile data
    """
    import json
    if isinstance(profile_data, str):
        profile_data = json.loads(profile_data)

    # Get the employee linked to the current user
    employee_id = frappe.db.get_value(
        "Employee", {"user_id": frappe.session.user, "status": "Active"}, "name"
    )

    if not employee_id:
        frappe.throw(_("No active employee record found for your user account."))

    # Get or create the Phonetool Profile
    profile_name = frappe.db.get_value("Phonetool Profile", {"employee": employee_id})

    if profile_name:
        profile = frappe.get_doc("Phonetool Profile", profile_name)
    else:
        profile = frappe.new_doc("Phonetool Profile")
        profile.employee = employee_id

    # Whitelist of updatable fields (prevent updating employee link, etc.)
    allowed_fields = [
        "nickname", "pronouns", "bio", "fun_fact",
        "slack_handle", "github_handle", "linkedin_url",
        "timezone", "office_location", "floor", "desk_number",
    ]

    for field in allowed_fields:
        if field in profile_data:
            setattr(profile, field, profile_data[field])

    # Handle skills update
    if "skills" in profile_data:
        profile.skills = []
        for skill in profile_data["skills"]:
            profile.append("skills", {
                "skill_name": skill.get("skill_name"),
                "proficiency": skill.get("proficiency", "Intermediate"),
            })

    profile.save(ignore_permissions=True)
    frappe.db.commit()

    return {"status": "success", "profile_id": profile.name}


@frappe.whitelist(allow_guest=True)
def get_quick_stats():
    """
    Get dashboard statistics for the home page.

    Returns:
        dict: { total_employees, total_departments, total_locations, new_joiners_this_month }
    """
    today = frappe.utils.today()
    first_of_month = frappe.utils.get_first_day(today)

    return {
        "total_employees": frappe.db.count("Employee", {"status": "Active"}),
        "total_departments": frappe.db.sql("""
            SELECT COUNT(DISTINCT department)
            FROM `tabEmployee`
            WHERE status = 'Active' AND department IS NOT NULL AND department != ''
        """)[0][0],
        "total_locations": frappe.db.count("Office Location"),
        "new_joiners_this_month": frappe.db.count("Employee", {
            "status": "Active",
            "date_of_joining": [">=", first_of_month],
        }),
    }
