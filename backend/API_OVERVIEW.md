# Petty Cash API Overview

Base URL:

- `http://127.0.0.1:8000/api/`

Authentication:

- JWT bearer token in `Authorization: Bearer <access_token>`

## Auth Endpoints

### `POST /api/auth/login/`

- Role access: `MAKER`, `CHECKER`
- Purpose: login and return `access` and `refresh` tokens

### `POST /api/auth/refresh/`

- Role access: `MAKER`, `CHECKER`
- Purpose: refresh an expired access token

### `GET /api/auth/me/`

- Role access: `MAKER`, `CHECKER`
- Purpose: return the current logged-in user profile and role

## Advance Endpoints

### `GET /api/advances/`

- Maker: own advances only
- Checker: all advances

### `POST /api/advances/`

- Role access: `CHECKER` only
- Purpose: allocate a new advance to a maker

Request body:

```json
{
  "maker": 2,
  "total_amount": "10000.00",
  "remarks": "Branch petty cash allocation"
}
```

### `GET /api/advances/<id>/`

- Maker: own advance only
- Checker: any advance

### `GET /api/advances/<id>/ledger/`

- Maker: own advance only
- Checker: any advance
- Purpose: view the advance ledger entries

### `GET /api/advances/maker-balances/`

- Role access: `CHECKER` only
- Purpose: summary by maker of total allocated, spent, remaining, and active advances

## Expense Endpoints

### `GET /api/expenses/`

- Maker: own expenses only
- Checker: all expenses

Supported filters:

- `status`
- `advance`
- `maker`
- `reviewed_by`
- `approved_by`

### `POST /api/expenses/`

- Role access: `MAKER` only
- Purpose: create an expense draft against the maker's own advance

Request body:

```json
{
  "advance": 1,
  "payable_to": "Office Store",
  "amount": "1250.00",
  "category": "Stationery",
  "purpose": "Printer paper and files",
  "payment_mode": "Cash",
  "remarks": "Urgent purchase",
  "reviewed_by": 3,
  "approved_by": 4
}
```

### `GET /api/expenses/<id>/`

- Maker: own expense only
- Checker: any expense

### `PATCH /api/expenses/<id>/`

- Role access: `MAKER` only
- Rule: draft expenses only

### `GET /api/expenses/<id>/history/`

- Maker: own expense only
- Checker: any expense
- Purpose: view audit trail entries for expense lifecycle actions

## Workflow Action Endpoints

### `POST /api/expenses/<id>/submit/`

- Role access: `MAKER` only
- Rule: current status must be `DRAFT`
- Result: `DRAFT -> SUBMITTED`

### `POST /api/expenses/<id>/review/`

- Role access: assigned `CHECKER` reviewer
- Rule: current status must be `SUBMITTED`
- Result: `SUBMITTED -> REVIEWED`

### `POST /api/expenses/<id>/approve/`

- Role access: assigned `CHECKER` approver
- Rule: current status must be `REVIEWED`
- Result: `REVIEWED -> APPROVED`
- Side effect: advance spent and remaining balance update, `SPEND` ledger entry created

### `POST /api/expenses/<id>/reject/`

- Role access: `CHECKER`
- Rule: current status must be `SUBMITTED` or `REVIEWED`
- Result: `SUBMITTED|REVIEWED -> REJECTED`

### `POST /api/expenses/<id>/upload-bill/`

- Role access: expense `MAKER` only
- Rule: current status must be `APPROVED`
- Content type: `multipart/form-data`
- Result: `APPROVED -> BILL_SUBMITTED`

Form field:

- `bill_file`

### `POST /api/expenses/<id>/close/`

- Role access: `CHECKER`
- Rule: current status must be `BILL_SUBMITTED`
- Result: `BILL_SUBMITTED -> CLOSED`

## Dashboard Endpoints

### `GET /api/dashboard/maker/`

- Role access: `MAKER` only
- Response fields:
  - `total_advance`
  - `total_spent`
  - `remaining_balance`
  - `pending_bills`
  - `recent_expenses_count`

### `GET /api/dashboard/checker/`

- Role access: `CHECKER` only
- Response fields:
  - `total_allocated`
  - `total_verified_spend`
  - `pending_reviews`
  - `pending_approvals`
  - `pending_bill_verifications`
  - `active_advances`

### `GET /api/dashboard/reports/`

- Role access: `CHECKER` only
- Response fields:
  - `total_advances_allocated`
  - `total_spent`
  - `remaining_balances`
  - `closed_expenses_count`
  - `expenses_by_status`
  - `balances_by_maker`

## Ledger Endpoint

### `GET /api/ledger/`

- Maker: ledger entries for own advances
- Checker: all ledger entries

## Core Business Rules

1. Checker allocates an advance to a maker.
2. Allocation creates an `ADVANCE` ledger entry.
3. Maker creates an expense draft against their own advance.
4. Expense amount cannot exceed the current advance balance.
5. Maker submits the draft expense.
6. Assigned checker reviews the submitted expense.
7. Assigned checker approves the reviewed expense.
8. Approval creates a `SPEND` ledger entry and updates advance balance.
9. Maker uploads the bill for the approved expense.
10. Checker performs bill verification and closes the expense.

## Status Flow

- `DRAFT -> SUBMITTED -> REVIEWED -> APPROVED -> BILL_SUBMITTED -> CLOSED`
- Rejection path:
  - `SUBMITTED -> REJECTED`
  - `REVIEWED -> REJECTED`
