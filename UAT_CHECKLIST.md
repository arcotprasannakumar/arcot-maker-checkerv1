# UAT Checklist

## Pre-Check

1. Start PostgreSQL and ensure the configured database exists.
2. Run backend migrations.
3. Run `py -3 manage.py seed_demo_data`.
4. Start backend on `http://127.0.0.1:8000`.
5. Start frontend on `http://127.0.0.1:5173`.

## Demo Credentials

- `checker1 / password`
- `checker2 / password`
- `maker1 / password`
- `maker2 / password`

## Checker Flow

### 1. Login

1. Open the frontend login page.
2. Login as `checker1`.

Expected:

- Dashboard loads.
- Checker sidebar is visible.
- Maker-only pages are not shown in the sidebar.

### 2. Allocate Advance

1. Open `Allocate Advance`.
2. Select `maker1`.
3. Enter an amount such as `10000`.
4. Submit the form.

Expected:

- Success message is shown.
- Advance appears in `Active Advances`.
- New advance starts with:
  - `spent_amount = 0`
  - `balance_amount = total_amount`
- Audit log entry exists in admin.
- Ledger contains an `ADVANCE` entry.

### 3. Review Submitted Expense

1. Login as `checker1`.
2. Open `Pending Verification`.
3. Open a submitted expense.
4. Click `Review`.

Expected:

- Expense status changes from `SUBMITTED` to `REVIEWED`.
- Expense detail page shows updated status.
- Audit log entry exists for review.

### 4. Approve Reviewed Expense

1. Login as `checker2` if approval is assigned there.
2. Open `Pending Approval`.
3. Open the reviewed expense.
4. Click `Approve`.

Expected:

- Expense status changes from `REVIEWED` to `APPROVED`.
- Advance `spent_amount` increases by expense amount.
- Advance `balance_amount` decreases by the same amount.
- Ledger gets a `SPEND` entry.
- Audit log entry exists for approval.

### 5. Verify and Close Bill

1. Open `Final Bill Verification`.
2. Open a `BILL_SUBMITTED` expense or close it from the queue.

Expected:

- Expense status changes from `BILL_SUBMITTED` to `CLOSED`.
- Audit log entry exists for close.
- If advance balance is `0`, advance can move to `CLOSED`.

## Maker Flow

### 1. Login

1. Open the frontend login page.
2. Login as `maker1`.

Expected:

- Maker dashboard loads.
- Checker pages are not accessible from the sidebar.
- Active advances show only maker-owned advances.

### 2. View Balance

1. Open `Active Advances`.

Expected:

- Maker sees own advances only.
- Remaining balance matches `total_amount - spent_amount`.

### 3. Create Expense

1. Open `New Expense`.
2. Select a linked advance with remaining balance.
3. Enter amount, category, purpose, and checker assignments.
4. Submit the form.

Expected:

- Expense is created as `DRAFT`.
- Expense details page opens.
- Audit log entry exists for creation.
- No spend is deducted yet.

### 4. Submit Expense

1. Open the draft expense details page.
2. Click `Submit`.

Expected:

- Status changes from `DRAFT` to `SUBMITTED`.
- Audit log entry exists for submit.

### 5. Upload Bill

1. After checker approval, open `Upload Bill`.
2. Select the approved expense.
3. Upload a file and submit.

Expected:

- Status changes from `APPROVED` to `BILL_SUBMITTED`.
- Success message is shown.
- Audit log entry exists for bill upload.

## Expected Status Progression

- `DRAFT -> SUBMITTED -> REVIEWED -> APPROVED -> BILL_SUBMITTED -> CLOSED`

Rejected path:

- `SUBMITTED -> REJECTED`
- `REVIEWED -> REJECTED`

## Expected Balance Rules

- Advance allocation creates the initial full balance.
- Expense creation does not reduce balance.
- Expense approval reduces balance.
- Closing the expense does not reduce balance again.
- Ledger `balance_after` must always match the current advance balance after allocation or approval.

## Quick Failure Checks

Verify these invalid actions are blocked cleanly:

- Maker cannot allocate an advance.
- Maker cannot create an expense on another maker's advance.
- Expense amount cannot exceed remaining balance.
- Draft-only submit rule is enforced.
- Submitted-only review rule is enforced.
- Reviewed-only approve rule is enforced.
- Approved-only bill upload rule is enforced.
- Bill-submitted-only close rule is enforced.
