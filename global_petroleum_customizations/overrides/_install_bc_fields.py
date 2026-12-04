import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def install():
	fields = {
		"Bank Clearance": [
			{"fieldname": "balance_section", "fieldtype": "Section Break", "label": "Statement Reconciliation", "insert_after": "payment_entries"},
			{"fieldname": "balance_to_date", "fieldtype": "Date", "label": "To Date", "default": "Today", "insert_after": "balance_section"},
			{"fieldname": "balance_column_break_1", "fieldtype": "Column Break", "insert_after": "balance_to_date"},
			{"fieldname": "balance", "fieldtype": "Currency", "label": "Balance", "read_only": 1, "options": "account_currency", "insert_after": "balance_column_break_1"},
			{"fieldname": "balance_column_break_2", "fieldtype": "Column Break", "insert_after": "balance"},
			{"fieldname": "statement_balance", "fieldtype": "Currency", "label": "Statement Balance", "options": "account_currency", "insert_after": "balance_column_break_2"},
			{"fieldname": "balance_column_break_3", "fieldtype": "Column Break", "insert_after": "statement_balance"},
			{"fieldname": "difference", "fieldtype": "Currency", "label": "Difference", "read_only": 1, "options": "account_currency", "insert_after": "balance_column_break_3"},
			{"fieldname": "balance_column_break_4", "fieldtype": "Column Break", "insert_after": "difference"},
			{"fieldname": "dr", "fieldtype": "Currency", "label": "Dr", "read_only": 1, "options": "account_currency", "insert_after": "balance_column_break_4"},
			{"fieldname": "balance_column_break_5", "fieldtype": "Column Break", "insert_after": "dr"},
			{"fieldname": "cr", "fieldtype": "Currency", "label": "Cr", "read_only": 1, "options": "account_currency", "insert_after": "balance_column_break_5"},
			{"fieldname": "balance_column_break_6", "fieldtype": "Column Break", "insert_after": "cr"},
			{"fieldname": "amt", "fieldtype": "Currency", "label": "Amt", "options": "account_currency", "insert_after": "balance_column_break_6"},
		]
	}
	create_custom_fields(fields, update=True)
	frappe.clear_cache(doctype="Bank Clearance")
	frappe.db.commit()
	print("Bank Clearance custom fields installed.")


def uninstall():
	for fname in [
		"balance_section", "balance_to_date", "balance_column_break_1",
		"balance", "balance_column_break_2", "statement_balance",
		"balance_column_break_3", "difference",
		"balance_column_break_4", "dr",
		"balance_column_break_5", "cr",
		"balance_column_break_6", "amt",
	]:
		name = f"Bank Clearance-{fname}"
		if frappe.db.exists("Custom Field", name):
			frappe.delete_doc("Custom Field", name, ignore_permissions=True)
	frappe.clear_cache(doctype="Bank Clearance")
	frappe.db.commit()
	print("Bank Clearance custom fields removed.")
