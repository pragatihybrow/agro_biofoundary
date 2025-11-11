
# Copyright (c) 2025, Pragati Dike and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class Biofoundary(Document):
    def before_insert(self):
        """Automatically assign experiment__version based on template."""
        existing_versions = frappe.db.get_all(
            "Biofoundary",
            filters={"template": self.template},
            pluck="experiment__version"
        )

        if not existing_versions:
            self.experiment__version = "1"
            return

        numeric_versions = []
        for v in existing_versions:
            try:
                numeric_versions.append(float(v))
            except (TypeError, ValueError):
                pass

        if numeric_versions:
            max_version = max(numeric_versions)
            new_version = round(max_version + 0.1, 1)
            self.experiment__version = str(new_version)
        else:
            self.experiment__version = "1"
