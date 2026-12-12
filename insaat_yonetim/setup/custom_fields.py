import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def create_site_purchase_fields():
    """Add site allocation to standard ERPNext purchase document items."""
    field = {
        "fieldname": "custom_santiye",
        "label": "Şantiye",
        "fieldtype": "Link",
        "options": "Santiye",
        "insert_after": "project",
        "in_list_view": 1,
        "in_standard_filter": 1,
        "no_copy": 1,
    }
    custom_fields = {
        "Purchase Order Item": [dict(field)],
        "Purchase Receipt Item": [dict(field)],
        "Purchase Invoice Item": [dict(field)],
    }
    create_custom_fields(custom_fields, update=True)
