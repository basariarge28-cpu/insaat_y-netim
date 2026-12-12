import frappe
from frappe.model.document import Document
from frappe.utils import flt


class HakEdis(Document):
    def validate(self):
        if self.period_start and self.period_end and self.period_end < self.period_start:
            frappe.throw("Hakediş bitiş tarihi başlangıç tarihinden önce olamaz.")

        if flt(self.gross_amount) <= 0 or flt(self.deductions) < 0:
            frappe.throw("Brüt hakediş sıfırdan büyük, kesintiler sıfır veya daha büyük olmalıdır.")

        self.net_amount = flt(self.gross_amount) - flt(self.deductions)
        if flt(self.net_amount) < 0:
            frappe.throw("Kesintiler brüt hakediş tutarını aşamaz.")

        if self.site and self.project:
            site_project = frappe.db.get_value("Santiye", self.site, "project")
            if site_project != self.project:
                frappe.throw("Seçilen şantiye, seçilen projeye bağlı değil.")
