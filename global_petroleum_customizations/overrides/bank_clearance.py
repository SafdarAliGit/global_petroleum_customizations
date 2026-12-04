import frappe
from erpnext.accounts.utils import get_balance_on
from frappe.utils import flt, getdate, nowdate


@frappe.whitelist()
def get_account_balance(account, to_date=None):
	if not account:
		return 0.0
	return flt(get_balance_on(account=account, date=getdate(to_date or nowdate())))
