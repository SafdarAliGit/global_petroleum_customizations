import frappe
from frappe.utils import flt, get_balance_on, getdate, nowdate


@frappe.whitelist()
def get_account_balance(account, to_date=None):
	if not account:
		return 0.0
	return flt(get_balance_on(account=account, date=getdate(to_date or nowdate())))
