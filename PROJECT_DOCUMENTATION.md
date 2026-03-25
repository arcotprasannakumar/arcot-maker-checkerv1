# Petty Cash Management System Documentation

## 1. Project Overview

The Petty Cash Management System is a maker-checker workflow application built to control petty cash advances, expense creation, review, approval, bill submission, and final closure. It separates operational responsibility between makers, who spend from allocated advances, and checkers, who allocate funds, verify expenses, approve spending, and close the bill-verification cycle.

The solution uses:

- Frontend: React 19, Vite, Tailwind CSS, Axios, React Router
- Backend: Django 6, Django REST Framework, Simple JWT
- Database: PostgreSQL
- Authentication: JWT bearer tokens
- Supporting controls: audit logs, ledger entries, notifications, email alerts

## 2. Problem Statement

Manual petty cash handling often creates gaps in accountability, approval discipline, spending visibility, and bill verification. Without a structured maker-checker flow, organizations face delayed approvals, duplicate spending, unclear advance balances, weak auditability, and poor document tracking.

This project addresses those gaps by enforcing role-based actions, controlled workflow transitions, running advance balances, and traceable expense history from allocation to closure.

## 3. Objectives

- Digitize petty cash advance allocation and usage.
- Enforce maker-checker segregation of duties.
- Prevent expense creation beyond available balance.
- Maintain a real-time ledger for advance allocation and spend deduction.
- Track the full lifecycle of each expense.
- Capture bill upload and final verification steps.
- Provide dashboards, reports, notifications, and audit history.

## 4. Scope

### In Scope

- User registration and login
- Role-based access for maker and checker users
- Advance allocation by checker
- Expense draft creation by maker
- Submit, review, approve, reject, upload-bill, and close actions
- Advance ledger and audit log maintenance
- Notification and email alerts for workflow events
- Dashboard summaries and reports

### Out of Scope

- Multi-level approval chains beyond the current reviewer and approver model
- Budget center or branch hierarchy management
- ERP/accounting system integration
- OCR or automated bill data extraction
- Mobile app packaging

## 5. Requirements

### 5.1 Functional Requirements

- The system shall allow users to register and log in.
- The system shall assign one role per user: `MAKER` or `CHECKER`.
- A checker shall allocate an advance to a maker.
- Allocation shall create a ledger entry of type `ADVANCE`.
- A maker shall create expenses only against their own advance.
- Expense amount shall not exceed the current advance balance.
- A maker shall save expenses as `DRAFT` before submission.
- A maker shall submit only `DRAFT` expenses.
- Only the assigned reviewer shall review `SUBMITTED` expenses.
- Only the assigned approver shall approve `REVIEWED` expenses.
- Approval shall deduct the amount from the linked advance and create a `SPEND` ledger entry.
- Assigned checker shall be able to reject at review or approval stage with a reason.
- A maker shall upload a bill only after approval.
- A checker shall close only `BILL_SUBMITTED` expenses.
- The system shall maintain audit logs for major lifecycle events.
- The system shall show role-specific dashboards and notifications.

### 5.2 Non-Functional Requirements

- Role-based security through JWT authentication
- Data consistency through transactional service methods
- Pagination, filtering, ordering, and search for list APIs
- Readable and responsive web UI for desktop and standard laptop use
- Auditability through logs and ledger trails
- Extensibility through modular frontend and backend structure

## 6. Software Requirements Specification (SRS)

### 6.1 Product Perspective

This is a web-based internal control application with a React SPA frontend and Django REST backend. The frontend consumes REST APIs exposed under `/api/` and stores JWT tokens in `sessionStorage`, which keeps sessions isolated per browser tab.

### 6.2 Product Functions

- Authenticate users
- Allocate advances
- Create and edit draft expenses
- Submit, review, approve, reject, upload bills, and close expenses
- Show ledger entries and audit history
- Display maker/checker dashboards
- Show notifications and unread counts
- Generate summary reporting

### 6.3 User Classes

- Maker: Creates and submits expenses against allocated advances; uploads bills after approval
- Checker: Allocates advances, reviews submitted expenses, approves reviewed expenses, monitors balances, verifies final bills, and views reports

### 6.4 Constraints

- Only two roles are currently supported
- One expense has one reviewer and one approver
- Current workflow is strictly sequential
- PostgreSQL is the configured database
- Frontend and backend run as separate local services in the current setup

### 6.5 Assumptions

- Users have valid maker or checker accounts
- Checkers exist before makers create expenses
- Expenses are created only within the allowed expense date range
- Supporting bills are manually uploaded by makers

## 7. Workflow Diagram

```mermaid
flowchart TD
    A[Checker Allocates Advance] --> B[Advance Created]
    B --> C[Ledger Entry: ADVANCE]
    C --> D[Maker Creates Expense Draft]
    D --> E[Maker Submits Expense]
    E --> F[Assigned Checker Reviews]
    F --> G[Assigned Checker Approves]
    F --> R1[Reject with Reason]
    G --> H[Advance Spent Updated]
    H --> I[Ledger Entry: SPEND]
    I --> J[Maker Uploads Bill]
    J --> K[Checker Verifies Bill]
    K --> L[Expense Closed]
    G --> R2[Reject with Reason]
```

### Status Flow

```text
DRAFT -> SUBMITTED -> REVIEWED -> APPROVED -> BILL_SUBMITTED -> CLOSED

Rejection paths:
SUBMITTED -> REJECTED
REVIEWED -> REJECTED
```

## 8. Role Permission Matrix

| Module / Action | Maker | Checker |
|---|---|---|
| Register/Login | Yes | Yes |
| View own profile | Yes | Yes |
| View users list | Limited | Yes |
| View checker options | Yes | Yes |
| Allocate advance | No | Yes |
| View own advances | Yes | Yes |
| View all advances | No | Yes |
| View maker balances | No | Yes |
| Create expense | Yes | No |
| Edit draft expense | Yes, own only | No |
| Submit expense | Yes, own only | No |
| Review submitted expense | No | Yes, assigned reviewer only |
| Approve reviewed expense | No | Yes, assigned approver only |
| Reject expense | No | Yes, stage-assigned checker only |
| Upload bill | Yes, own only | No |
| Close expense | No | Yes |
| View expense history | Yes, own only | Yes |
| View ledger | Yes, own advances | Yes |
| View reports | No | Yes |
| View notifications | Yes | Yes |
| Mark notifications read | Yes | Yes |

## 9. UI Screens

### Public Screens

- `Portal Page`: Entry screen for the application
- `Login Page`: Username/password sign-in
- `Register Page`: New user account registration

### Common Protected Screens

- `Dashboard`: Role-based summary and next actions
- `Expense Details`: Expense fields, status timeline, ledger, and action buttons
- `Advance Details`: Advance-specific detail view
- `Active Advances`: Advance list with balances and status

### Maker Screens

- `New Expense`: Voucher-style expense creation form with live balance preview
- `My Expenses`: Maker-owned expense list
- `Upload Bill`: Upload supporting bill for approved expenses

### Checker Screens

- `Allocate Advance`: Create new advance for a maker
- `Pending Verification`: Submitted expenses assigned for review
- `Pending Approval`: Reviewed expenses assigned for final approval
- `Final Bill Verification`: Bill-submitted expenses ready for closure
- `Reports`: Summary cards, maker balances, status totals, recent expenses

### Dashboard Highlights

- Maker dashboard shows total advance, total spent, remaining balance, pending bills, recent expenses, and notifications.
- Checker dashboard shows total allocated, verified spend, pending reviews, pending approvals, final bill verification queue, maker balances, and notifications.

## 10. Database Schema

### 10.1 `accounts_user`

| Field | Type | Notes |
|---|---|---|
| `id` | BigAutoField | Primary key |
| `username` | varchar | Login ID |
| `email` | email | Unique |
| `full_name` | varchar | Display name |
| `role` | varchar | `MAKER` or `CHECKER` |

### 10.2 `finance_advance`

| Field | Type | Notes |
|---|---|---|
| `id` | BigAutoField | Primary key |
| `reference` | varchar(30) | Unique advance reference |
| `maker_id` | FK -> user | Must be maker |
| `allocated_by_id` | FK -> user | Must be checker |
| `total_amount` | decimal(12,2) | Allocated amount |
| `spent_amount` | decimal(12,2) | Deducted on approval |
| `balance_amount` | decimal(12,2) | Derived current balance |
| `status` | varchar(20) | `ACTIVE`, `PARTIALLY_USED`, `EXHAUSTED`, `CLOSED` |
| `remarks` | text | Optional note |
| `created_at` | datetime | Audit timestamp |
| `updated_at` | datetime | Audit timestamp |

### 10.3 `finance_expense`

| Field | Type | Notes |
|---|---|---|
| `id` | BigAutoField | Primary key |
| `reference` | varchar(30) | Unique expense reference |
| `advance_id` | FK -> advance | Linked advance |
| `maker_id` | FK -> user | Must match advance maker |
| `payable_to` | varchar(255) | Vendor or beneficiary |
| `expense_date` | date | Restricted date range |
| `amount` | decimal(12,2) | Expense amount |
| `amount_in_words` | varchar(255) | Auto-generated if absent |
| `category` | varchar(255) | Expense category |
| `purpose` | text | Business reason |
| `payment_mode` | varchar(50) | Cash, UPI, etc. |
| `transaction_reference` | varchar(100) | Required for UPI |
| `remarks` | text | Optional remarks |
| `rejection_reason` | text | Set on rejection |
| `reviewed_by_id` | FK -> user | Checker reviewer |
| `approved_by_id` | FK -> user | Checker approver |
| `status` | varchar(20) | Workflow state |
| `bill_file` | file | Uploaded bill |
| `created_at` | datetime | Created timestamp |
| `updated_at` | datetime | Updated timestamp |
| `submitted_at` | datetime | Submit timestamp |
| `reviewed_at` | datetime | Review timestamp |
| `approved_at` | datetime | Approval timestamp |
| `bill_submitted_at` | datetime | Bill upload timestamp |
| `closed_at` | datetime | Closure timestamp |

### 10.4 `finance_ledgerentry`

| Field | Type | Notes |
|---|---|---|
| `id` | BigAutoField | Primary key |
| `advance_id` | FK -> advance | Required |
| `expense_id` | FK -> expense | Optional for advance entry |
| `entry_type` | varchar(20) | `ADVANCE`, `SPEND`, `ADJUSTMENT` |
| `amount` | decimal(12,2) | Transaction amount |
| `balance_after` | decimal(12,2) | Balance after entry |
| `note` | text | Description |
| `created_at` | datetime | Timestamp |

### 10.5 `finance_auditlog`

| Field | Type | Notes |
|---|---|---|
| `id` | BigAutoField | Primary key |
| `actor_id` | FK -> user | Who performed the action |
| `advance_id` | FK -> advance | Optional |
| `expense_id` | FK -> expense | Optional |
| `action` | varchar(50) | Action code |
| `description` | varchar(255) | Human-readable event |
| `metadata` | JSON | Extra details |
| `created_at` | datetime | Timestamp |

### 10.6 `finance_notification`

| Field | Type | Notes |
|---|---|---|
| `id` | BigAutoField | Primary key |
| `user_id` | FK -> user | Recipient |
| `title` | varchar(255) | Notification title |
| `message` | text | Notification body |
| `notification_type` | varchar(50) | Event type |
| `related_expense_id` | FK -> expense | Optional |
| `action_url` | varchar(255) | Frontend target path |
| `is_read` | boolean | Read state |
| `created_at` | datetime | Timestamp |

### 10.7 Entity Relationships

- One maker can have many advances.
- One advance can have many expenses.
- One advance can have many ledger entries.
- One expense can have many audit logs and notifications.
- Each expense belongs to one maker, one reviewer, and one approver.

## 11. API Documentation

Base URL:

```text
http://127.0.0.1:8000/api/
```

Authentication:

```http
Authorization: Bearer <access_token>
```

### 11.1 Auth APIs

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/auth/login/` | Login and receive access/refresh tokens |
| `POST` | `/auth/refresh/` | Refresh access token |
| `GET` | `/auth/me/` | Current user profile |
| `POST` | `/auth/register/` | Register user |
| `GET` | `/auth/users/` | List users, supports `role` filter |
| `GET` | `/auth/checker-options/` | List active checkers |

### 11.2 Advance APIs

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/advances/` | List advances |
| `POST` | `/advances/` | Allocate new advance |
| `GET` | `/advances/{id}/` | Advance detail |
| `GET` | `/advances/{id}/ledger/` | Advance ledger |
| `GET` | `/advances/maker-balances/` | Checker summary by maker |

Sample request:

```json
{
  "maker": 2,
  "total_amount": "10000.00",
  "remarks": "Branch petty cash allocation"
}
```

### 11.3 Expense APIs

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/expenses/` | List expenses |
| `POST` | `/expenses/` | Create draft expense |
| `GET` | `/expenses/{id}/` | Expense detail |
| `PATCH` | `/expenses/{id}/` | Edit draft expense |
| `GET` | `/expenses/{id}/history/` | Audit history |
| `POST` | `/expenses/{id}/submit/` | Submit draft |
| `POST` | `/expenses/{id}/review/` | Review submitted expense |
| `POST` | `/expenses/{id}/approve/` | Approve reviewed expense |
| `POST` | `/expenses/{id}/reject/` | Reject with reason |
| `POST` | `/expenses/{id}/upload-bill/` | Upload bill |
| `POST` | `/expenses/{id}/close/` | Close after bill verification |

Sample create expense request:

```json
{
  "advance": 1,
  "payable_to": "Office Store",
  "expense_date": "2026-03-23",
  "amount": "1250.00",
  "category": "Stationery",
  "purpose": "Printer paper and files",
  "payment_mode": "Cash",
  "remarks": "Urgent purchase",
  "reviewed_by": 3,
  "approved_by": 4
}
```

Reject request:

```json
{
  "rejection_reason": "Please attach correct supporting details."
}
```

Upload bill request:

- Content type: `multipart/form-data`
- Field: `bill_file`

### 11.4 Dashboard APIs

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/dashboard/maker/` | Maker summary |
| `GET` | `/dashboard/checker/` | Checker summary |
| `GET` | `/dashboard/reports/` | Reports summary |

### 11.5 Ledger and Notification APIs

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/ledger/` | Ledger list |
| `GET` | `/notifications/` | Current user notifications |
| `PATCH` | `/notifications/{id}/read/` | Mark one as read |
| `PATCH` | `/notifications/mark-all-read/` | Mark all as read |
| `GET` | `/notifications/unread-count/` | Get unread count |

### 11.6 Key Validation Rules

- Only checker users can allocate advances.
- Only maker users can create expenses.
- Makers can only use their own advances.
- Expense amount cannot exceed advance balance.
- Expense date must stay within the allowed date window.
- UPI payments require `transaction_reference`.
- Only draft expenses are editable/submittable.
- Only assigned checker can review, approve, or reject at the current stage.
- Bill upload is allowed only from `APPROVED`.
- Close is allowed only from `BILL_SUBMITTED`.

## 12. Test Cases

### 12.1 Functional Test Cases

| TC ID | Scenario | Expected Result |
|---|---|---|
| TC-01 | Login with valid checker credentials | Access and refresh tokens returned |
| TC-02 | Checker allocates advance | Advance created, balance initialized, ledger entry created |
| TC-03 | Maker tries to allocate advance | Access denied |
| TC-04 | Maker creates expense on own advance | Draft expense created successfully |
| TC-05 | Maker creates expense on another maker advance | Validation error |
| TC-06 | Maker submits draft expense | Status becomes `SUBMITTED` |
| TC-07 | Non-draft expense resubmitted | Validation error |
| TC-08 | Assigned reviewer reviews submitted expense | Status becomes `REVIEWED` |
| TC-09 | Wrong checker reviews expense | Validation error |
| TC-10 | Assigned approver approves reviewed expense | Status becomes `APPROVED`, advance balance updates |
| TC-11 | Expense amount exceeds balance | Validation error |
| TC-12 | Maker uploads bill for approved expense | Status becomes `BILL_SUBMITTED` |
| TC-13 | Upload bill before approval | Validation error |
| TC-14 | Checker closes bill-submitted expense | Status becomes `CLOSED` |
| TC-15 | Close before bill submission | Validation error |
| TC-16 | Reject without reason | Validation error |
| TC-17 | Reject with reason | Status becomes `REJECTED`, reason stored |
| TC-18 | Notification endpoints scoped by user | Only current user notifications returned |
| TC-19 | Maker dashboard unread count | Correct unread total returned |
| TC-20 | Checker dashboard queues | Counts only assigned review and approval work |

### 12.2 Manual UAT Flow

1. Login as `checker1`
2. Allocate advance to `maker1`
3. Login as `maker1`
4. Create draft expense
5. Submit expense
6. Login as `checker1`
7. Review expense
8. Login as `checker2`
9. Approve expense
10. Login as `maker1`
11. Upload bill
12. Login as checker
13. Close expense

### 12.3 Test Coverage Sources

- Automated backend tests: `backend/finance/tests.py`
- Manual checklist: `UAT_CHECKLIST.md`

## 13. Deployment Guide

### 13.1 Prerequisites

- Python 3.x
- Node.js and npm
- PostgreSQL

### 13.2 Backend Setup

```powershell
cd backend
py -3 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
py -3 manage.py migrate
py -3 manage.py seed_demo_data
py -3 manage.py runserver
```

Backend default URL:

```text
http://127.0.0.1:8000
```

### 13.3 Frontend Setup

```powershell
cd frontend
npm install
npm run dev
```

Frontend default URL:

```text
http://127.0.0.1:5173
```

### 13.4 Environment Variables

Backend commonly expected values:

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG`
- `DJANGO_ALLOWED_HOSTS`
- `POSTGRES_DB`
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`
- `POSTGRES_HOST`
- `POSTGRES_PORT`
- `CORS_ALLOWED_ORIGINS`
- `FRONTEND_BASE_URL`
- `EMAIL_HOST`
- `EMAIL_PORT`
- `EMAIL_HOST_USER`
- `EMAIL_HOST_PASSWORD`
- `DEFAULT_FROM_EMAIL`

Frontend:

- `VITE_API_BASE_URL=http://127.0.0.1:8000/api/`

### 13.5 Deployment Notes

- The backend is configured for PostgreSQL.
- Static and media configuration are present in Django settings.
- JWT is used for stateless API authentication.
- CORS is enabled for local frontend origins.
- The current `settings.py` includes hardcoded PostgreSQL connection values; for production deployment, these should be moved fully to environment variables.

## 14. User Manual

### 14.1 Maker User Steps

1. Login with maker credentials.
2. Open `New Expense` and select an active advance.
3. Enter expense details, amount, category, payment mode, and checker assignments.
4. Save the expense as draft.
5. Open the expense detail page and click `Submit`.
6. Wait for checker review and approval notifications.
7. After approval, open `Upload Bill`.
8. Upload the bill file.
9. Track the final closure from `My Expenses` or the expense details screen.

### 14.2 Checker User Steps

1. Login with checker credentials.
2. Open `Allocate Advance`.
3. Select a maker and allocate the amount.
4. Monitor submitted expenses in `Pending Verification`.
5. Review or reject the submitted expense.
6. Open `Pending Approval` for reviewed items assigned to you.
7. Approve or reject the expense.
8. Open `Final Bill Verification` for bill-submitted expenses.
9. Verify the bill and close the expense.
10. Use `Reports` and `Active Advances` to monitor balances and history.

### 14.3 Notifications

- Notifications are generated for submission, review completion, approval, and rejection.
- Users can open notifications from the dashboard and mark them as read.
- The dashboard also polls for updated notifications and queue changes.

## 15. Future Enhancements

- Multi-level approval workflows
- Branch or department-wise segregation
- Budget limits and policy rules by category
- Expense editing and resubmission after rejection
- OCR-based bill extraction and metadata capture
- Downloadable PDF vouchers and reports
- Email templates with HTML formatting
- SLA tracking and reminder escalation
- Analytics dashboards with charts
- Role administration and user management UI
- Attachment support for multiple bill files per expense
- Production deployment hardening with externalized secrets and CI/CD

## 16. Conclusion

This project delivers a complete petty cash maker-checker workflow with role-based controls, financial traceability, lifecycle enforcement, and operational visibility. It is well suited for demonstrating internal control design, REST API implementation, React dashboarding, and end-to-end business workflow management.
