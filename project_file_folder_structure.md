frontend/
├─ public/
│  ├─ favicon.svg
│  └─ icons.svg
├─ src/
│  ├─ api/
│  │  ├─ advanceApi.js
│  │  ├─ authApi.js
│  │  ├─ axios.js
│  │  ├─ dashboardApi.js
│  │  ├─ expenseApi.js
│  │  └─ notificationApi.js
│  ├─ components/
│  │  ├─ ContentCard.jsx
│  │  ├─ ExpenseTable.jsx
│  │  ├─ Layout.jsx
│  │  ├─ NotificationBell.jsx
│  │  ├─ PageHero.jsx
│  │  ├─ SearchToolbar.jsx
│  │  ├─ Sidebar.jsx
│  │  ├─ StatusBadge.jsx
│  │  └─ SummaryCard.jsx
│  ├─ hooks/
│  │  └─ usePolling.js
│  ├─ pages/
│  │  ├─ auth/
│  │  │  └─ RegisterPage.jsx
│  │  ├─ ActiveAdvancesPage.jsx
│  │  ├─ AdvanceDetailsPage.jsx
│  │  ├─ AllocateAdvancePage.jsx
│  │  ├─ DashboardPage.jsx
│  │  ├─ ExpenseDetailsPage.jsx
│  │  ├─ FinalBillVerificationPage.jsx
│  │  ├─ LoginPage.jsx
│  │  ├─ MyExpensesPage.jsx
│  │  ├─ NewExpensePage.jsx
│  │  ├─ PendingApprovalPage.jsx
│  │  ├─ PendingVerificationPage.jsx
│  │  ├─ PortalPage.jsx
│  │  ├─ ReportsPage.jsx
│  │  └─ UploadBillPage.jsx
│  ├─ utils/
│  │  ├─ amountToWords.js
│  │  ├─ constants.js
│  │  ├─ realtime.js
│  │  └─ session.js
│  ├─ App.jsx
│  ├─ index.css
│  └─ main.jsx
├─ .env.example
├─ eslint.config.js
├─ index.html
├─ package.json
├─ package-lock.json
├─ postcss.config.js
├─ README.md
├─ tailwind.config.js
└─ vite.config.js









backend/
├─ accounts/
│  ├─ migrations/
│  │  └─ 0001_initial.py
│  ├─ __init__.py
│  ├─ admin.py
│  ├─ apps.py
│  ├─ models.py
│  ├─ serializers.py
│  ├─ urls.py
│  └─ views.py
├─ common/
│  ├─ __init__.py
│  ├─ choices.py
│  └─ utils.py
├─ config/
│  ├─ __init__.py
│  ├─ asgi.py
│  ├─ settings.py
│  ├─ urls.py
│  └─ wsgi.py
├─ finance/
│  ├─ management/
│  │  └─ commands/
│  │     └─ seed_demo_data.py
│  ├─ migrations/
│  │  ├─ 0001_initial.py
│  │  ├─ 0002_auditlog.py
│  │  ├─ 0003_expense_fields.py
│  │  ├─ 0004_expense_rejection_reason.py
│  │  └─ 0005_notification.py
│  ├─ __init__.py
│  ├─ admin.py
│  ├─ apps.py
│  ├─ models.py
│  ├─ permissions.py
│  ├─ serializers.py
│  ├─ services.py
│  ├─ tests.py
│  ├─ urls.py
│  └─ views.py
├─ media/
│  └─ expense_bills/
├─ .env.example
├─ API_OVERVIEW.md
├─ manage.py
└─ requirements.txt





backend email-related files/
├─ backend/config/settings.py
│  ├─ EMAIL_BACKEND
│  ├─ EMAIL_HOST
│  ├─ EMAIL_PORT
│  ├─ EMAIL_HOST_USER
│  ├─ EMAIL_HOST_PASSWORD
│  └─ EMAIL_USE_TLS
├─ backend/finance/services.py
│  ├─ send_expense_notification_email()
│  ├─ _submitted_for_review_email()
│  ├─ _forwarded_for_approval_email()
│  ├─ _review_completed_for_maker_email()
│  ├─ _rejected_email()
│  └─ _approved_email()
├─ backend/finance/tests.py
│  └─ email sending tests using locmem backend
└─ backend/accounts/models.py
   └─ user email field used as recipient
