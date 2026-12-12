import frappe
from frappe.model.document import Document
from frappe.utils import flt


class SantiyeGideri(Document):
    def validate(self):
        if flt(self.amount) <= 0:
            frappe.throw("Gider tutarı sıfırdan büyük olmalıdır.")

        if self.site and self.project:
            site_project = frappe.db.get_value("Santiye", self.site, "project")
            if site_project != self.project:
                frappe.throw("Seçilen şantiye, seçilen projeye bağlı değil.")

        if self.site and self.company:
            site_company = frappe.db.get_value("Santiye", self.site, "company")
            if site_company and site_company != self.company:
                frappe.throw("Gider şirketi, şantiye şirketiyle aynı olmalıdır.")
