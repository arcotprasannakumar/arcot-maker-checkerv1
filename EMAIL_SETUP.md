# Email Setup

## Required `.env` keys

Add these keys in `backend/.env`:

```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@example.com
EMAIL_HOST_PASSWORD=your-16-character-app-password
EMAIL_USE_TLS=True
EMAIL_USE_SSL=False
EMAIL_TIMEOUT=30
DEFAULT_FROM_EMAIL=your-email@example.com
EMAIL_RAISE_DELIVERY_ERRORS=False
FRONTEND_BASE_URL=http://127.0.0.1:5173
```

## Workflow covered

The backend now sends synchronous workflow emails for these stages:

1. Maker submits expense -> email to selected `reviewed_by` checker
2. Reviewer approves -> email to selected `approved_by` checker
3. Reviewer rejects -> email to maker
4. Approver rejects -> email to maker
5. Final approver approves -> email to maker

Matching dashboard notifications are also created for the same workflow events already supported by the notification module.

## Manual SMTP test

Run this from the `backend` folder:

```bash
python manage.py test_email --to your-email@example.com
```

Optional custom subject:

```bash
python manage.py test_email --to your-email@example.com --subject "Petty Cash SMTP Test"
```

The command prints the active mail backend, `.env` path/load status, host, port, username, TLS/SSL flags, and sender address without printing the password.

## Switching between console backend and SMTP backend

For real SMTP:

```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
```

For local console testing without sending real emails:

```env
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=
EMAIL_HOST_USER=
EMAIL_HOST_PASSWORD=
```

For Django tests, the suite uses the in-memory backend:

```python
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
```

## Common failure reasons

- `EMAIL_HOST`, `EMAIL_PORT`, or TLS/SSL values do not match the SMTP provider
- `DEFAULT_FROM_EMAIL` does not match the authenticated SMTP account
- Gmail requires a 16-character App Password instead of the normal account password
- Gmail App Passwords are often copied with spaces for readability; remove all spaces before saving `EMAIL_HOST_PASSWORD`
- the backend process must be restarted after changing `backend/.env`
- an older OS/process environment variable can override `.env` if the app is not explicitly loading the correct file
- recipient user record has a blank or invalid email address
- firewall or ISP blocks outbound SMTP
- wrong backend is selected, such as console backend while expecting real email

## Gmail auth note

If you see `SMTPAuthenticationError: (534, b'5.7.9 Application-specific password required')`, Gmail SMTP is reachable but the password being used is not a valid Gmail app password. Verify all of the following:

- `EMAIL_HOST_PASSWORD` in `backend/.env` is the 16-character Gmail App Password
- any spaces from the copied Gmail App Password have been removed
- the backend has been restarted after saving `.env`
- `python manage.py test_email` shows the expected host, port, user, and sender values

## Logging behavior

Every workflow email attempt logs:

- event type
- expense id
- recipient
- sender address
- send result or failure stack trace

Configuration logging is safe and does not print `EMAIL_HOST_PASSWORD`.

## Why the review API was returning 500

If SMTP authentication failed during the reviewer approval step, the email exception could interrupt the API request. The workflow now keeps email sending synchronous and fully logged, but email delivery failures are captured in the server logs instead of breaking the submit/review/approve/reject API flow.
