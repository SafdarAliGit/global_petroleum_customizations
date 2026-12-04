import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def install():
	for fname in ["balance_column_break_4", "balance_column_break_5", "balance_column_break_6"]:
		name = f"Bank Clearance-{fname}"
		if frappe.db.exists("Custom Field", name):
			frappe.delete_doc("Custom Field", name, ignore_permissions=True)

	fields = {
		"Bank Clearance": [
			{"fieldname": "dr_cr_section", "fieldtype": "Section Break", "label": "Selection Totals", "insert_after": "payment_entries"},
			{"fieldname": "dr", "fieldtype": "Currency", "label": "Dr", "read_only": 1, "options": "account_currency", "insert_after": "dr_cr_section"},
			{"fieldname": "dr_cr_column_break_1", "fieldtype": "Column Break", "insert_after": "dr"},
			{"fieldname": "cr", "fieldtype": "Currency", "label": "Cr", "read_only": 1, "options": "account_currency", "insert_after": "dr_cr_column_break_1"},
			{"fieldname": "dr_cr_column_break_2", "fieldtype": "Column Break", "insert_after": "cr"},
			{"fieldname": "amt", "fieldtype": "Currency", "label": "Amt", "read_only": 1, "options": "account_currency", "insert_after": "dr_cr_column_break_2"},
			{"fieldname": "balance_section", "fieldtype": "Section Break", "label": "Statement Reconciliation", "insert_after": "amt"},
			{"fieldname": "balance_to_date", "fieldtype": "Date", "label": "To Date", "default": "Today", "insert_after": "balance_section"},
			{"fieldname": "balance_column_break_1", "fieldtype": "Column Break", "insert_after": "balance_to_date"},
			{"fieldname": "balance", "fieldtype": "Currency", "label": "Balance", "read_only": 1, "options": "account_currency", "insert_after": "balance_column_break_1"},
			{"fieldname": "balance_column_break_2", "fieldtype": "Column Break", "insert_after": "balance"},
			{"fieldname": "statement_balance", "fieldtype": "Currency", "label": "Statement Balance", "options": "account_currency", "insert_after": "balance_column_break_2"},
			{"fieldname": "balance_column_break_3", "fieldtype": "Column Break", "insert_after": "statement_balance"},
			{"fieldname": "difference", "fieldtype": "Currency", "label": "Difference", "read_only": 1, "options": "account_currency", "insert_after": "balance_column_break_3"},
		]
	}
	create_custom_fields(fields, update=True)
	frappe.clear_cache(doctype="Bank Clearance")
	frappe.db.commit()
	print("Bank Clearance custom fields installed.")


def uninstall():
	for fname in [
		"dr_cr_section", "dr", "dr_cr_column_break_1", "cr", "dr_cr_column_break_2", "amt",
		"balance_section", "balance_to_date", "balance_column_break_1",
		"balance", "balance_column_break_2", "statement_balance",
		"balance_column_break_3", "difference",
	]:
		name = f"Bank Clearance-{fname}"
		if frappe.db.exists("Custom Field", name):
			frappe.delete_doc("Custom Field", name, ignore_permissions=True)
	frappe.clear_cache(doctype="Bank Clearance")
	frappe.db.commit()
	print("Bank Clearance custom fields removed.")
