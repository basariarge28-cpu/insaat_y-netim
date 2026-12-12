import frappe
from frappe.model.document import Document
from frappe.utils import flt


class SantiyeGideri(Document):
    def validate(self):
        if flt(self.amount) < 0:
            frappe.throw("Gider tutarı negatif olamaz.")
