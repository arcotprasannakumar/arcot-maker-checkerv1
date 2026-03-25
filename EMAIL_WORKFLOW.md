# Email Workflow

## Overview

This project uses Django + DRF services to send workflow emails only when an expense moves through a business transition. Emails are not sent on normal draft edits or unrelated model saves.

The active mail helper lives in `backend/finance/email_service.py` and the workflow transitions live in `backend/finance/services.py`.

## Workflow states

The expense workflow uses these backend statuses:

- `DRAFT`
- `SUBMITTED`
- `REVIEWED`
- `APPROVED`
- `BILL_SUBMITTED`
- `CLOSED`
- `REJECTED`

Business interpretation:

- `DRAFT`: maker created the expense but has not submitted it
- `SUBMITTED`: maker submitted the expense to the selected `reviewed_by` checker
- `REVIEWED`: reviewer approved the expense and forwarded it to the selected `approved_by` checker
- `REJECTED` from `SUBMITTED`: reviewer rejected the expense
- `REJECTED` from `REVIEWED`: approver rejected the expense
- `APPROVED`: approver approved the expense and maker can upload the bill
- `BILL_SUBMITTED`: maker uploaded the bill and sent it back to the selected `reviewed_by` checker
- `CLOSED`: reviewer verified the bill and completed the workflow

## Trigger points

Email is attached only to these service-layer transitions:

1. Maker submits expense
   - Service: `submit_expense(...)`
   - Transition: `DRAFT -> SUBMITTED`
   - Email helper: `send_expense_submitted_to_reviewer(expense)`
   - Recipient: `expense.reviewed_by.email`

2. Reviewer approves and forwards to approver
   - Service: `review_expense(...)`
   - Transition: `SUBMITTED -> REVIEWED`
   - Email helper: `send_expense_forwarded_to_approver(expense)`
   - Recipient: `expense.approved_by.email`

3. Reviewer rejects expense
   - Service: `reject_expense(...)`
   - Transition: `SUBMITTED -> REJECTED`
   - Email helper: `send_reviewer_rejection_email(expense, rejection_message)`
   - Recipient: `expense.maker.email`
   - Required input: non-empty `rejection_reason`

4. Approver rejects expense
   - Service: `reject_expense(...)`
   - Transition: `REVIEWED -> REJECTED`
   - Email helper: `send_approver_rejection_email(expense, rejection_message)`
   - Recipient: `expense.maker.email`
   - Required input: non-empty `rejection_reason`

5. Approver approves expense
   - Service: `approve_expense(...)`
   - Transition: `REVIEWED -> APPROVED`
   - Email helper: `send_final_approval_email_to_maker(expense)`
   - Recipient: `expense.maker.email`

6. Maker uploads bill and submits it
   - Service: `upload_bill(...)`
   - Transition: `APPROVED -> BILL_SUBMITTED`
   - Email helper: `send_bill_submitted_email_to_reviewer(expense)`
   - Recipient: `expense.reviewed_by.email`

7. Reviewer closes the bill process
   - Service: `close_expense(...)`
   - Transition: `BILL_SUBMITTED -> CLOSED`
   - Email helper: `send_closed_email_to_maker(expense)`
   - Recipient: `expense.maker.email`

## Recipient rules

- Reviewer-stage emails always go to `reviewed_by`
- Approver-stage emails always go to `approved_by`
- Rejection, approval confirmation, and closure emails to the requester always go to `maker`
- Bill submission returns to `reviewed_by`, not `approved_by`
- Bill close is allowed only for the assigned `reviewed_by` checker

## Rejection message rules

Backend:

- `backend/finance/serializers.py` requires `rejection_reason`
- blank or whitespace-only rejection messages are rejected
- the reason is saved into `Expense.rejection_reason`
- the reason is included in the rejection email body
- the reason is shown in the expense details response and UI

Frontend:

- rejection is triggered from `frontend/src/pages/ExpenseDetailsPage.jsx`
- the reject modal shows a textarea
- the Confirm Reject button stays disabled until a non-empty message is entered
- the frontend trims the message before sending it to the backend
- if the message is empty, the UI shows `Rejection message is required.`

## Logging

Every email attempt is logged by `backend/finance/email_service.py` with:

- `expense_id`
- `event`
- `old_status`
- `new_status`
- `recipient`
- `result=success` or failure stack trace

If a recipient email is missing:

- the send is skipped
- a warning is logged
- the API flow does not crash unless the caller explicitly requests raised errors

## Email content

Workflow emails use plain text and include:

- expense reference / voucher number
- internal expense id
- maker name
- amount
- expense date
- category
- purpose
- current action
- current status
- rejection reason when applicable
- frontend action URL

## Frontend flow

Reviewer queue:

- page: `frontend/src/pages/PendingVerificationPage.jsx`
- backend list filter: `status=SUBMITTED`
- backend queryset further restricts to `reviewed_by=request.user`

Approver queue:

- page: `frontend/src/pages/PendingApprovalPage.jsx`
- backend list filter: `status=REVIEWED`
- backend queryset further restricts to `approved_by=request.user`

Bill verification queue:

- page: `frontend/src/pages/FinalBillVerificationPage.jsx`
- backend list filter: `status=BILL_SUBMITTED`
- backend queryset further restricts to `reviewed_by=request.user`

## Manual test steps

Run from `backend`:

```bash
python manage.py test_email --to your-email@example.com
```

Then verify the workflow manually:

1. Maker creates a draft expense
2. Maker submits the expense
   - expected email: to `reviewed_by`
3. Reviewer opens the expense and clicks Review
   - expected email: to `approved_by`
4. Reviewer opens another submitted expense and clicks Reject
   - enter a rejection reason
   - expected email: to maker with the entered reason
5. Approver opens a reviewed expense and clicks Reject
   - enter a rejection reason
   - expected email: to maker with the entered reason
6. Approver opens a reviewed expense and clicks Approve
   - expected email: to maker confirming final approval
7. Maker opens Upload Bill and submits the bill
   - expected email: to `reviewed_by`
8. Reviewer opens Final Bill Verification and closes the expense
   - expected email: to maker confirming completion

## Automated coverage

Focused Django tests cover:

- maker submit -> reviewer email
- reviewer approve -> approver email
- reviewer reject -> maker email includes message
- approver reject -> maker email includes message
- approver approve -> maker email
- maker bill submit -> reviewer email
- reviewer close -> maker email
- duplicate/blocking checks for invalid repeat actions
- reviewer-only access for bill verification queue and close action
