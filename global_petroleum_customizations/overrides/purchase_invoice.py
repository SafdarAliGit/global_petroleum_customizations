import frappe
from frappe import _
from frappe.query_builder import DocType
from global_petroleum_customizations.overrides.global_petroleum_utils import validate_tank_lease_warehouse
from global_petroleum_customizations.overrides.global_petroleum_utils import get_settings


def validate_warehouse(doc, method):
	if doc.update_stock:
		for item in doc.items:
			validate_tank_lease_warehouse(item.warehouse, item.item_code, doc.posting_date)


def validate_pro_items(doc, method):

	""" Validate that combination of custom_document_for_pro, custom_document_name_for_pro and item_code are unique for all Purchase Invoice and throw if not"""
	for item in doc.items:
		if not item.custom_document_for_pro or not item.custom_document_name_for_pro or not item.item_code:
			continue

		item_group = frappe.db.get_value("Item", item.item_code, "item_group")
		if frappe.db.get_value("Item Group", item_group, "custom_restrict_repeated_pro_item"):	
			existing_invoices = frappe.get_all(
				"Purchase Invoice Item",
				filters={
					"item_code": item.item_code,
					"custom_document_for_pro": item.custom_document_for_pro,
					"custom_document_name_for_pro": item.custom_document_name_for_pro,
					"docstatus": ["!=", 2],
					"parent": ["!=", doc.name]
				},
				fields=["parent"]
			)
			if existing_invoices:
				invoice_numbers = [frappe.get_desk_link("Purchase Invoice", invoice["parent"]) for invoice in existing_invoices]
				invoice_list_str = "<br>".join(invoice_numbers)

				frappe.throw(
					_("Purchase Invoice for {0} from {1} <br>Existing Purchase Invoices:<br>{2}")
					.format(frappe.get_desk_link("Item", item.item_code), frappe.get_desk_link(item.custom_document_for_pro, item.custom_document_name_for_pro), invoice_list_str)
				)


@frappe.whitelist()
def get_all_pro_items(pro_template):
	pro_items = frappe.db.get_all(
		"PRO Template Item",
		filters={
			"parenttype": "PRO Template",
			"parentfield": "pro_template_item",
			"parent": pro_template,
		},
		fields=["item"]
	)
	return pro_items


@frappe.whitelist()
def get_delivery_notes_for_transporter(supplier, from_date=None, to_date=None):
	if not supplier:
		return []

	filters = {
		"transporter": supplier,
		"docstatus": 1,
	}

	if from_date and to_date:
		filters["posting_date"] = ["between", [from_date, to_date]]
	elif from_date:
		filters["posting_date"] = [">=", from_date]
	elif to_date:
		filters["posting_date"] = ["<=", to_date]

	return frappe.get_all(
		"Delivery Note",
		filters=filters,
		fields=["name", "posting_date", "cost_center"],
		order_by="posting_date desc",
	)

@frappe.whitelist()
def get_sales_invoice_for_sales_person(sales_person, from_date=None, to_date=None):
    if not sales_person:
        return []

    settings = get_settings("EGP Settings")
    commission_item = (settings and settings.commission_item) or "Commission"

    sales_team_entries = frappe.get_all(
        "Sales Team",
        filters={
            "sales_person": sales_person,
            "parenttype": "Sales Invoice",
            "parentfield": "sales_team",
            "docstatus": 1,
        },
        fields=["parent"],
        distinct=True,
    )

    invoice_names = [row.parent for row in sales_team_entries]
    if not invoice_names:
        return []

    invoice_filters = {
        "name": ["in", invoice_names],
        "docstatus": 1,
    }

    if from_date and to_date:
        invoice_filters["posting_date"] = ["between", [from_date, to_date]]
    elif from_date:
        invoice_filters["posting_date"] = [">=", from_date]
    elif to_date:
        invoice_filters["posting_date"] = ["<=", to_date]

    invoices = frappe.get_all(
        "Sales Invoice",
        filters=invoice_filters,
        fields=["name", "posting_date", "cost_center", "total_qty"],
        order_by="posting_date desc",
    )

    if not invoices:
     return []
	
    for inv in invoices:
        inv["commission_item"] = commission_item

    return invoices
