# Copyright (c) 2026, Akhila and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class LibraryMember(Document):
    def validate(self):
        self.full_name = f"{self.first_name} {self.last_name or ''}".strip()
