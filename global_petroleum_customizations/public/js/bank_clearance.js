// Copyright (c) 2026, Venture Up Technology and contributors
// For license information, please see license.txt

frappe.ui.form.on("Bank Clearance", {
	refresh(frm) {
		if (!frm.doc.balance_to_date) {
			frm.set_value("balance_to_date", frappe.datetime.get_today());
		}
		setup_payment_entries_events(frm);
		update_dr_cr_totals(frm);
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
	const diff = flt(frm.doc.balance) - flt(frm.doc.statement_balance);
	frm.set_value("difference", diff);
}

function parse_dr_cr_amount(amount_str) {
	if (!amount_str) return { dr: 0, cr: 0 };
	const raw = String(amount_str).trim();
	const tokens = raw.split(/\s+/);
	const direction = tokens.pop();
	const value = flt(tokens.join(" ").replace(/,/g, ""));
	if (direction === "Dr") return { dr: value, cr: 0 };
	if (direction === "Cr") return { dr: 0, cr: value };
	return { dr: 0, cr: 0 };
}

function update_dr_cr_totals(frm) {
	if (!frm.fields_dict.dr || !frm.fields_dict.cr || !frm.fields_dict.amt) return;

	let dr_total = 0;
	let cr_total = 0;

	const selected = frm.fields_dict.payment_entries?.grid?.get_selected_children() || [];
	selected.forEach((row) => {
		const { dr, cr } = parse_dr_cr_amount(row.amount);
		dr_total += dr;
		cr_total += cr;
	});

	frm.set_value("dr", dr_total);
	frm.set_value("cr", cr_total);
	frm.set_value("amt", dr_total - cr_total);
}

function setup_payment_entries_events(frm) {
	const grid = frm.fields_dict.payment_entries?.grid;
	if (!grid) return;

	grid.wrapper.off("change.gp_dr_cr", 'input[type="checkbox"]');
	grid.wrapper.on("change.gp_dr_cr", 'input[type="checkbox"]', () => {
		setTimeout(() => update_dr_cr_totals(frm), 100);
	});
}

frappe.ui.form.on("Bank Clearance Detail", {
	payment_entries_remove(frm) {
		setTimeout(() => update_dr_cr_totals(frm), 100);
	},
});
