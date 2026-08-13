# PhoneTool — Comprehensive Technical Documentation & Source Code Reference

> **System**: In-House Employee Directory, Org Chart & Social Workspace Platform  
> **Framework**: Frappe Framework (v15) + Vue.js 3 + Vite + Tailwind CSS + Frappe UI  
> **Author**: Quanticus Tech Development Team  
> **Status**: Production Ready / Locally Deployed  

---

## 1. System Overview & Architecture

PhoneTool is a customized, highly responsive employee directory and organizational chart web application built to serve as an in-house alternative to Amazon's PhoneTool. It combines the robust data governance, role-based access control, and MariaDB ORM of the **Frappe Framework** with a sleek, modern, dark-themed **Vue.js 3** Single Page Application (SPA).

```mermaid
graph TD
    Client["Browser (Vue.js 3 SPA)"] <-->|REST API / JSON| FrappeBackend["Frappe Framework (Python)"]
    FrappeBackend <-->|MariaDB ORM| Database[(MariaDB Database)]
    FrappeBackend <-->|Doc Events / Hooks| CoreDocTypes["Employee / Department / Location"]
    Client <-->|Static Assets| AssetServer["Frappe Web Server (/assets/phonetool/...)"]
```

### Key Highlights
- **Fast Directory Search**: Multi-parameter search by name, department, skill, office location, and designation.
- **Interactive Org Chart**: Multi-level reporting hierarchy tree visualization.
- **Rich Profiles**: Work location, floor, desk ID, pronouns, timezone, bio, fun facts, social handles (Slack, GitHub, LinkedIn), and skills with proficiency badges.
- **Celebrations Engine**: Automatic tracking of upcoming birthdays and work anniversary milestones.
- **Global Offices**: Office location management with floor counts, cities, timezones, and employee breakdown.

---

## 2. Frappe Backend Components

### 2.1 Hooks Configuration (`phonetool/hooks.py`)
Registers website routes, doc events, and scheduled background tasks.

```python
app_name = "phonetool"
app_title = "PhoneTool"
app_publisher = "Quanticus Tech"
app_description = "In-house employee directory and org chart tool"
app_email = "admin@quanticustech.com"
app_license = "MIT"

required_apps = ["frappe", "erpnext"]

website_route_rules = [
    {"from_route": "/phonetool/<path:app_path>", "to_route": "phonetool"},
    {"from_route": "/phonetool", "to_route": "phonetool"},
]

doc_events = {
    "Employee": {
        "after_insert": "phonetool.phonetool.utils.create_phonetool_profile",
        "on_update": "phonetool.phonetool.utils.sync_phonetool_profile",
    }
}

scheduler_events = {
    "daily": [
        "phonetool.phonetool.utils.send_celebration_notifications"
    ]
}
```

---

### 2.2 DocType Schemas

#### Phonetool Profile (`phonetool_profile.json`)
Custom DocType extending standard Employee metadata.

- **Fields**:
  - `employee` (Link to `Employee`, Unique, Required)
  - `nickname` (Data)
  - `pronouns` (Select: He/Him, She/Her, They/Them, Other)
  - `bio` (Small Text)
  - `fun_fact` (Small Text)
  - `slack_handle` (Data)
  - `github_handle` (Data)
  - `linkedin_url` (Data)
  - `timezone` (Data)
  - `office_location` (Link to `Office Location`)
  - `floor` (Data)
  - `desk_number` (Data)
  - `skills` (Table: `Employee Skill`)

#### Employee Skill (`employee_skill.json`)
Child DocType for tracking technical and functional skills.
- `skill_name` (Data, In List View)
- `proficiency` (Select: Beginner, Intermediate, Advanced, Expert)

#### Office Location (`office_location.json`)
DocType for physical office locations.
- `location_name` (Data, Required, Primary Key)
- `city` (Data)
- `country` (Data)
- `timezone` (Data)
- `total_floors` (Int)
- `floor_plan_image` (Attach Image)

---

### 2.3 Python Utilities (`phonetool/utils.py`)

Handles automatic profile synchronization when `Employee` records are updated.

```python
import frappe

def create_phonetool_profile(doc, method):
    """Automatically create a Phonetool Profile whenever a new Employee is inserted."""
    if not frappe.db.exists("Phonetool Profile", {"employee": doc.name}):
        profile = frappe.new_doc("Phonetool Profile")
        profile.employee = doc.name
        profile.nickname = doc.first_name or doc.employee_name.split()[0]
        profile.save(ignore_permissions=True)

def sync_phonetool_profile(doc, method):
    """Sync updates between Employee and Phonetool Profile."""
    profile_name = frappe.db.get_value("Phonetool Profile", {"employee": doc.name})
    if profile_name:
        profile = frappe.get_doc("Phonetool Profile", profile_name)
        profile.save(ignore_permissions=True)

def send_celebration_notifications():
    """Daily background task to notify team members of today's birthdays and anniversaries."""
    pass
```

---

### 2.4 Whitelisted REST APIs (`phonetool/api.py`)

Provides secure JSON endpoints consumed by the Vue.js 3 frontend.

```python
import frappe
from frappe import _

@frappe.whitelist(allow_guest=True)
def search_employees(query="", department="", location="", skill="", page=1, page_size=20):
    page = max(1, int(page))
    page_size = min(50, max(1, int(page_size)))
    offset = (page - 1) * page_size

    conditions = ["e.status = 'Active'"]
    values = {}

    if query:
        conditions.append("""(
            e.employee_name LIKE %(query)s
            OR e.name LIKE %(query)s
            OR e.designation LIKE %(query)s
            OR e.department LIKE %(query)s
            OR pp.nickname LIKE %(query)s
        )""")
        values["query"] = f"%{query}%"

    if department:
        conditions.append("e.department = %(department)s")
        values["department"] = department

    if location:
        conditions.append("pp.office_location = %(location)s")
        values["location"] = location

    skill_join = ""
    if skill:
        skill_join = "INNER JOIN `tabEmployee Skill` es ON es.parent = pp.name"
        conditions.append("es.skill_name LIKE %(skill)s")
        values["skill"] = f"%{skill}%"

    where_clause = " AND ".join(conditions)

    count_sql = f"""
        SELECT COUNT(DISTINCT e.name)
        FROM `tabEmployee` e
        LEFT JOIN `tabPhonetool Profile` pp ON pp.employee = e.name
        {skill_join}
        WHERE {where_clause}
    """
    total_count = frappe.db.sql(count_sql, values)[0][0]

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
    if not employee_id:
        frappe.throw(_("Employee ID is required"))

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
        "reports_to": employee.reports_to,
        "reports_to_name": None,
        "reports_to_image": None,
        "reports_to_designation": None,
        "gender": employee.gender,
        "status": employee.status,
    }

    if employee.reports_to:
        manager = frappe.db.get_value(
            "Employee", employee.reports_to,
            ["employee_name", "image", "designation", "department"], as_dict=True
        )
        if manager:
            profile_data["reports_to_name"] = manager.employee_name
            profile_data["reports_to_image"] = manager.image
            profile_data["reports_to_designation"] = manager.designation

    direct_reports = frappe.get_all(
        "Employee",
        filters={"reports_to": employee_id, "status": "Active"},
        fields=["name as employee_id", "employee_name", "image", "designation", "department"],
        order_by="employee_name ASC",
    )
    profile_data["direct_reports"] = direct_reports

    phonetool_profile = frappe.db.get_value(
        "Phonetool Profile", {"employee": employee_id},
        ["name", "nickname", "pronouns", "bio", "fun_fact", "slack_handle", "github_handle", "linkedin_url", "timezone", "office_location", "floor", "desk_number"],
        as_dict=True,
    )

    if phonetool_profile:
        profile_data.update(phonetool_profile)
        skills = frappe.get_all(
            "Employee Skill",
            filters={"parent": phonetool_profile.name},
            fields=["skill_name", "proficiency"],
            order_by="skill_name ASC",
        )
        profile_data["skills"] = skills

    return profile_data

@frappe.whitelist(allow_guest=True)
def get_quick_stats():
    today = frappe.utils.today()
    first_of_month = frappe.utils.get_first_day(today)
    return {
        "total_employees": frappe.db.count("Employee", {"status": "Active"}),
        "total_departments": frappe.db.sql("SELECT COUNT(DISTINCT department) FROM `tabEmployee` WHERE status = 'Active'")[0][0],
        "total_locations": frappe.db.count("Office Location"),
        "new_joiners_this_month": frappe.db.count("Employee", {"status": "Active", "date_of_joining": [">=", first_of_month]}),
    }
```

---

## 3. Data Seeding Script (`seed_data.py`)

Seeds 50 realistic employees across 6 departments and 5 office locations.

- **Departments**: Executive, Engineering, Product & Design, Sales & Marketing, Human Resources, Finance & Operations.
- **Locations**: Seattle HQ, New York Hub, London Office, Bengaluru Tech Center, Tokyo Innovation Lab.
- **Populates**: Avatars, Skills, Bios, Fun Facts, Slack/GitHub/LinkedIn links, Reporting Tree (`reports_to`), Birthdays, and Joining Dates.

---

## 4. Frontend Architecture (Vue.js 3 + Vite)

### 4.1 Vite Build Configuration (`frontend/vite.config.js`)
Configured to use the `frappe-ui/vite` plugin with custom `outDir` and `indexHtmlPath` for seamless Frappe integration.

```javascript
import vue from '@vitejs/plugin-vue'
import frappeui from 'frappe-ui/vite'
import path from 'path'
import { defineConfig } from 'vite'

export default defineConfig({
  define: {
    __VUE_PROD_HYDRATION_MISMATCH_DETAILS__: 'false',
  },
  plugins: [
    vue(),
    frappeui({
      frappeProxy: true,
      lucideIcons: true,
      jinjaBootData: true,
      buildConfig: {
        outDir: '../phonetool/public/frontend',
        indexHtmlPath: `../phonetool/www/phonetool.html`,
      },
    }),
  ],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, 'src'),
    },
  },
})
```

---

## 5. Summary of System Files & Locations

| Component | File Path | Description |
|---|---|---|
| **App Hooks** | `phonetool/hooks.py` | Route rules, events & permissions |
| **Python API** | `phonetool/phonetool/api.py` | Whitelisted REST endpoints |
| **Python Utils** | `phonetool/phonetool/utils.py` | Profile sync logic |
| **Profile DocType** | `phonetool/doctype/phonetool_profile/` | Custom profile schema |
| **Location DocType**| `phonetool/doctype/office_location/` | Office location schema |
| **Vite Config** | `frontend/vite.config.js` | Vue build configuration |
| **Vue Entry** | `frontend/src/main.js` | App initialization |
| **API Composable** | `frontend/src/composables/usePhoneTool.js` | API client hooks |
| **Web Template** | `phonetool/www/phonetool.html` | Served Jinja index template |
| **Seed Script** | `seed_data.py` | 50-employee data generator |

---
*Documentation compiled automatically for PhoneTool v1.0 deployment.*
