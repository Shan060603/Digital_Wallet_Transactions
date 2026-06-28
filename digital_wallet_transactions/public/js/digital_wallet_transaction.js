frappe.ui.form.on("Digital Wallet Transaction", {
	refresh(frm) {
		if (!frm.doc.journal_entry) {
			return;
		}

		frm.add_custom_button(__("View Journal Entry"), () => {
			frappe.set_route("Form", "Journal Entry", frm.doc.journal_entry);
		});
	},

	before_save(frm) {
		if (frm.doc.amended_from && frm.doc.docstatus === 0 && frm.doc.journal_entry) {
			frm.set_value("journal_entry", null);
		}
	},
});
