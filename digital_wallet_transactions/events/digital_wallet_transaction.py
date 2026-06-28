import frappe
import erpnext
from frappe import _
from frappe.utils import flt, getdate, now_datetime


VALID_TRANSACTION_TYPES = {"Cash In", "Cash Out"}


def before_insert(doc, method=None):
	"""Set the posting timestamp and clear copied accounting links for amended transactions."""
	if not doc.posting_date_time:
		doc.posting_date_time = now_datetime()

	if doc.amended_from:
		doc.journal_entry = None


def validate(doc, method=None):
	"""Validate transaction input and copy configured accounts onto the transaction."""
	_clear_amended_journal_entry(doc)
	_validate_required_values(doc)
	_copy_configured_accounts(doc)
	_validate_configured_accounts(doc)


def on_submit(doc, method=None):
	"""Create and submit the Journal Entry for a submitted Digital Wallet Transaction."""
	if doc.journal_entry:
		return

	journal_entry = _create_journal_entry(doc)
	doc.db_set("journal_entry", journal_entry.name, update_modified=False)


def on_cancel(doc, method=None):
	"""Cancel the linked Journal Entry when the Digital Wallet Transaction is cancelled."""
	if not doc.journal_entry:
		return

	journal_entry = frappe.get_doc("Journal Entry", doc.journal_entry)
	if journal_entry.docstatus == 1:
		journal_entry.cancel()


def _clear_amended_journal_entry(doc):
	if doc.amended_from and doc.docstatus == 0:
		doc.journal_entry = None


def _validate_required_values(doc):
	if not doc.wallet_provider:
		frappe.throw(_("Wallet Provider is required."))

	if flt(doc.amount) <= 0:
		frappe.throw(_("Amount must be greater than zero."))

	if flt(doc.service_fee) < 0:
		frappe.throw(_("Service Fee cannot be negative."))

	if doc.transaction_type not in VALID_TRANSACTION_TYPES:
		frappe.throw(_("Transaction Type must be Cash In or Cash Out."))


def _copy_configured_accounts(doc):
	provider = frappe.get_doc("Digital Wallet Provider", doc.wallet_provider)
	settings = frappe.get_single("Digital Wallet Settings")

	doc.wallet_account = provider.wallet_account
	doc.fee_income_account = provider.fee_income_account
	doc.cash_account = settings.default_cash_account


def _validate_configured_accounts(doc):
	if not doc.cash_account:
		frappe.throw(_("Default Cash Account is required in Digital Wallet Settings."))

	if not doc.wallet_account:
		frappe.throw(_("Wallet Account is required for provider {0}.").format(doc.wallet_provider))

	if flt(doc.service_fee) > 0 and not doc.fee_income_account:
		frappe.throw(_("Fee Income Account is required when Service Fee is greater than zero."))

	company = _get_account_company(doc.cash_account)
	for account in _get_required_accounts(doc):
		account_company = _get_account_company(account)
		if account_company != company:
			frappe.throw(
				_("Account {0} belongs to company {1}, but Cash Account belongs to company {2}.").format(
					account, account_company, company
				)
			)


def _get_account_company(account):
	company = frappe.db.get_value("Account", account, "company")
	if not company:
		frappe.throw(_("Account {0} could not be found.").format(account))

	return company


def _get_required_accounts(doc):
	accounts = [doc.cash_account, doc.wallet_account]
	if flt(doc.service_fee) > 0:
		accounts.append(doc.fee_income_account)

	return accounts


def _create_journal_entry(doc):
	journal_entry = frappe.get_doc(
		{
			"doctype": "Journal Entry",
			"voucher_type": "Journal Entry",
			"posting_date": getdate(doc.posting_date_time),
			"company": _get_account_company(doc.cash_account),
			"user_remark": _get_journal_entry_remark(doc),
			"accounts": _get_journal_entry_accounts(doc),
		}
	)
	journal_entry.insert()
	journal_entry.submit()

	return journal_entry


def _get_journal_entry_remark(doc):
	parts = [
		doc.transaction_type,
		_("Provider: {0}").format(doc.wallet_provider) if doc.wallet_provider else None,
		_("Customer: {0}").format(doc.customer_name) if doc.customer_name else None,
		_("Ref: {0}").format(doc.reference_no) if doc.reference_no else None,
		_("Txn: {0}").format(doc.name),
	]

	return " | ".join(part for part in parts if part)


def _get_journal_entry_accounts(doc):
	company = _get_account_company(doc.cash_account)

	if doc.transaction_type == "Cash In":
		return _get_cash_in_accounts(doc, company)

	if doc.transaction_type == "Cash Out":
		return _get_cash_out_accounts(doc, company)

	return []


def _get_cash_in_accounts(doc, company):
	accounts = [
		_debit(doc.cash_account, doc.amount, company),
		_credit(doc.wallet_account, doc.amount, company),
	]

	if flt(doc.service_fee) > 0:
		accounts.extend(
			[
				_debit(doc.cash_account, doc.service_fee, company),
				_credit(doc.fee_income_account, doc.service_fee, company),
			]
		)

	return accounts


def _get_cash_out_accounts(doc, company):
	service_fee = flt(doc.service_fee)
	accounts = [
		_debit(doc.wallet_account, flt(doc.amount) + service_fee, company),
		_credit(doc.cash_account, doc.amount, company),
	]

	if service_fee > 0:
		accounts.append(_credit(doc.fee_income_account, service_fee, company))

	return accounts


def _debit(account, amount, company):
	row = {
		"account": account,
		"debit_in_account_currency": flt(amount),
	}
	_set_cost_center_if_required(row, company)

	return row


def _credit(account, amount, company):
	row = {
		"account": account,
		"credit_in_account_currency": flt(amount),
	}
	_set_cost_center_if_required(row, company)

	return row


def _set_cost_center_if_required(row, company):
	if frappe.db.get_value("Account", row["account"], "root_type") not in ("Income", "Expense"):
		return

	cost_center = erpnext.get_default_cost_center(company)
	if not cost_center:
		frappe.throw(_("Default Cost Center is required for company {0}.").format(company))

	row["cost_center"] = cost_center
