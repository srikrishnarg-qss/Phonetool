# Copyright (c) 2024, Your Company and contributors
# For license information, please see license.txt

"""
PhoneTool Utilities — Hook handlers, helpers, and scheduled tasks.
"""

import frappe
from frappe import _


def create_phonetool_profile(doc, method=None):
    """
    Hook: after_insert on Employee.
    Auto-creates a Phonetool Profile for every new employee.
    """
    if frappe.db.exists("Phonetool Profile", {"employee": doc.name}):
        return

    try:
        profile = frappe.new_doc("Phonetool Profile")
        profile.employee = doc.name
        profile.employee_name = doc.employee_name
        profile.insert(ignore_permissions=True)
        frappe.db.commit()
    except Exception:
        frappe.log_error(
            title=f"PhoneTool: Failed to create profile for {doc.name}",
            message=frappe.get_traceback(),
        )


def sync_phonetool_profile(doc, method=None):
    """
    Hook: on_update on Employee.
    Syncs the employee_name in the Phonetool Profile when Employee is updated.
    """
    profile_name = frappe.db.get_value("Phonetool Profile", {"employee": doc.name})
    if profile_name:
        frappe.db.set_value(
            "Phonetool Profile",
            profile_name,
            "employee_name",
            doc.employee_name,
            update_modified=False,
        )


def send_celebration_notifications():
    """
    Scheduler: daily.
    Sends email/notification for today's birthdays and work anniversaries.
    """
    today = frappe.utils.today()

    # --- Birthdays ---
    birthday_employees = frappe.db.sql("""
        SELECT name, employee_name, company_email, department, image
        FROM `tabEmployee`
        WHERE status = 'Active'
        AND date_of_birth IS NOT NULL
        AND MONTH(date_of_birth) = MONTH(%(today)s)
        AND DAY(date_of_birth) = DAY(%(today)s)
    """, {"today": today}, as_dict=True)

    for emp in birthday_employees:
        _send_celebration_notification(
            emp,
            celebration_type="Birthday",
            message=f"🎂 Happy Birthday to {emp.employee_name}!",
        )

    # --- Work Anniversaries ---
    anniversary_employees = frappe.db.sql("""
        SELECT
            name, employee_name, company_email, department, image,
            YEAR(%(today)s) - YEAR(date_of_joining) as years
        FROM `tabEmployee`
        WHERE status = 'Active'
        AND date_of_joining IS NOT NULL
        AND date_of_joining < %(today)s
        AND MONTH(date_of_joining) = MONTH(%(today)s)
        AND DAY(date_of_joining) = DAY(%(today)s)
    """, {"today": today}, as_dict=True)

    for emp in anniversary_employees:
        _send_celebration_notification(
            emp,
            celebration_type="Work Anniversary",
            message=(
                f"🎉 Congratulations to {emp.employee_name} on "
                f"{emp.years} year{'s' if emp.years != 1 else ''} at the company!"
            ),
        )


def _send_celebration_notification(employee, celebration_type, message):
    """
    Send an in-app notification for a celebration.
    Can be extended to send email or Slack messages.
    """
    try:
        # Send Frappe system notification to all active users
        # (could be scoped to the same department in a future update)
        notification = frappe.new_doc("Notification Log")
        notification.subject = f"{celebration_type}: {employee.employee_name}"
        notification.email_content = message
        notification.for_user = "Administrator"  # Broadcast target
        notification.type = "Alert"
        notification.document_type = "Employee"
        notification.document_name = employee.name
        notification.insert(ignore_permissions=True)
    except Exception:
        frappe.log_error(
            title=f"PhoneTool: Failed to send {celebration_type} notification",
            message=frappe.get_traceback(),
        )


def backfill_phonetool_profiles():
    """
    One-time utility: Create Phonetool Profiles for all existing employees
    that don't already have one. Run via:
        bench --site your-site execute phonetool.phonetool.utils.backfill_phonetool_profiles
    """
    employees = frappe.get_all(
        "Employee",
        filters={"status": "Active"},
        fields=["name", "employee_name"],
    )

    created = 0
    for emp in employees:
        if not frappe.db.exists("Phonetool Profile", {"employee": emp.name}):
            try:
                profile = frappe.new_doc("Phonetool Profile")
                profile.employee = emp.name
                profile.employee_name = emp.employee_name
                profile.insert(ignore_permissions=True)
                created += 1
            except Exception:
                frappe.log_error(
                    title=f"PhoneTool: Backfill failed for {emp.name}",
                    message=frappe.get_traceback(),
                )

    frappe.db.commit()
    print(f"PhoneTool: Created {created} profiles for {len(employees)} active employees.")
    return created
