// Copyright (c) 2026, Venture Up Technology and contributors
// For license information, please see license.txt

frappe.ui.form.on("Bank Clearance", {
	refresh(frm) {
		if (!frm.doc.balance_to_date) {
			frm.set_value("balance_to_date", frappe.datetime.get_today());
		}
	},

	account(frm) {
		refresh_balance(frm);
	},

	bank_account(frm) {
		refresh_balance(frm);
	},

	balance_to_date(frm) {
		refresh_balance(frm);
	},

	statement_balance(frm) {
		recalc_difference(frm);
	},

	balance(frm) {
		recalc_difference(frm);
	},
});

function refresh_balance(frm) {
	if (!frm.doc.account || !frm.doc.balance_to_date) {
		frm.set_value("balance", 0);
		return;
	}

	frappe.call({
		method: "global_petroleum_customizations.overrides.bank_clearance.get_account_balance",
		args: {
			account: frm.doc.account,
			to_date: frm.doc.balance_to_date,
		},
		callback(r) {
			frm.set_value("balance", flt(r.message));
		},
	});
}

function recalc_difference(frm) {
	const diff = Math.abs(flt(frm.doc.balance) - flt(frm.doc.statement_balance));
	frm.set_value("difference", diff);
}
