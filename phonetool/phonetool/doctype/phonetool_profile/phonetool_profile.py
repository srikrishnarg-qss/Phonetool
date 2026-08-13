# Copyright (c) 2024, Your Company and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class PhonetoolProfile(Document):
    """
    Extends the ERPNext Employee with Phonetool-specific data:
    bio, social links, skills, workspace location.

    One-to-one relationship with Employee (employee field is unique).
    """

    def validate(self):
        """Ensure the linked employee exists and is active."""
        if self.employee:
            status = frappe.db.get_value("Employee", self.employee, "status")
            if status != "Active":
                frappe.msgprint(
                    f"Warning: Employee {self.employee} has status '{status}'.",
                    indicator="orange",
                    alert=True,
                )

    def before_save(self):
        """Auto-fetch employee_name if not set."""
        if self.employee and not self.employee_name:
            self.employee_name = frappe.db.get_value(
                "Employee", self.employee, "employee_name"
            )
