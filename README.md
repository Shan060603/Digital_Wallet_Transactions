# Digital Wallet Transactions

An ERPNext application for recording Digital Wallet **Cash In** and **Cash Out** transactions with automatic Journal Entry creation.

The app is designed for businesses such as:

- Sari-sari stores
- Convenience stores
- Payment centers
- Remittance centers
- Small retail stores

It supports multiple Digital Wallet providers including:

- GCash
- Maya
- Other wallet providers (customizable)

---

# Features

- Digital Wallet Cash In
- Digital Wallet Cash Out
- Multiple Wallet Providers
- Automatic Journal Entry creation
- Automatic Journal Entry cancellation when transaction is cancelled
- Amendment support
- Configurable default Cash Account
- Configurable Wallet Account per Provider
- Configurable Fee Income Account per Provider
- Customer information tracking
- Reference Number tracking
- Proper double-entry accounting

---

# Supported Accounting Entries

## Cash In

Customer gives cash and receives Digital Wallet balance.

Example

Amount: ₱1,000

Service Fee: ₱10

Journal Entry

| Account | Debit | Credit |
|---------|------:|-------:|
| Cash | 1,000 | |
| Wallet Account | | 1,000 |
| Cash | 10 | |
| Fee Income | | 10 |

---

## Cash Out

Customer transfers Digital Wallet balance and receives cash.

Example

Amount: ₱1,000

Service Fee: ₱10

Journal Entry

| Account | Debit | Credit |
|---------|------:|-------:|
| Wallet Account | 1,010 | |
| Cash | | 1,000 |
| Fee Income | | 10 |

---

# Installation

Navigate to your Frappe Bench.

```bash
cd ~/frappe-bench
```

Clone the application.

```bash
bench get-app https://github.com/Shan060603/Digital_Wallet_Transactions.git
```

Install the application.

```bash
bench --site your-site-name install-app digital_wallet_transactions
```

Run migrations.

```bash
bench --site your-site-name migrate
```

Build assets.

```bash
bench build --app digital_wallet_transactions
```

Restart Bench.

```bash
bench restart
```

---

# Initial Setup

## 1. Create Wallet Providers

Open:

Digital Wallet Provider

Example

| Provider | Wallet Account | Fee Income Account |
|-----------|---------------|--------------------|
| GCash | GCash | GCash Fee |
| Maya | Maya | Maya Fee |

---

## 2. Configure Digital Wallet Settings

Open

Digital Wallet Settings

Configure:

- Default Cash Account

Example

```
1110 - Cash
```

---

## 3. Create Transactions

Open

Digital Wallet Transaction

Choose:

- Wallet Provider
- Transaction Type
- Customer
- Amount
- Service Fee

Submitting the document automatically creates the corresponding Journal Entry.

Cancelling the document automatically cancels the Journal Entry.

---

# Requirements

- ERPNext v15
- Frappe Framework v15

---

# License

MIT
