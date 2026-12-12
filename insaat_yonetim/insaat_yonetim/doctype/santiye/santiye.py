import frappe
from frappe.model.document import Document


class Santiye(Document):
    def validate(self):
        if self.project and self.company:
            project_company = frappe.db.get_value("Project", self.project, "company")
            if project_company and project_company != self.company:
                frappe.throw("Şantiye şirketi, bağlı olduğu projenin şirketiyle aynı olmalıdır.")

        if self.start_date and self.end_date and self.end_date < self.start_date:
            frappe.throw("Bitiş tarihi başlangıç tarihinden önce olamaz.")
