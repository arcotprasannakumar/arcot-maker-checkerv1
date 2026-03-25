# Email Issues and Fixes

## Scope reviewed

I reviewed and verified the backend email configuration and email sending flow in:

- `backend/config/settings.py`
- `backend/common/utils.py`
- `backend/finance/email_service.py`
- `backend/finance/services.py`
- `backend/finance/management/commands/test_email.py`
- `backend/finance/management/commands/send_test_email.py`
- `backend/finance/tests.py`
- `backend/.env`
- `EMAIL_SETUP.md`

## Issues found

### 1. The real root cause was stale environment values overriding `backend/.env`

`backend/config/settings.py` used a custom `.env` loader:

```python
os.environ.setdefault(key, value)
```

That meant if Windows, the terminal session, or the IDE had older exported environment variables, Django would keep those values instead of using the latest values from `backend/.env`.

This exactly explains the observed behavior:

- SMTP was reachable
- Django was still authenticating with the wrong password
- the error changed from `535` to `534 5.7.9 Application-specific password required`

### 2. Gmail app passwords can be copied with spaces

Gmail app passwords are shown in grouped format for readability. If copied with spaces into `.env`, authentication fails even though the password looks visually correct.

### 3. Email parsing needed stronger normalization

Quoted or blank string values in `.env` could lead to misleading type behavior for:

- `EMAIL_PORT`
- `EMAIL_USE_TLS`
- `EMAIL_USE_SSL`
- `DEFAULT_FROM_EMAIL`
- `EMAIL_HOST_USER`

### 4. There was no single command to prove the effective Django mail settings

There was already a `send_test_email` command, but the troubleshooting flow needed a clearer command name and a stronger configuration report that showed:

- which `.env` file Django loaded
- whether that file was found
- the effective host/port/TLS/user/from values
- the exact success or exact failure message

## Fixes applied

### `backend/config/settings.py`

Updated the settings layer so that:

- `backend/.env` is loaded from an explicit path: `E:\Arcot-maker-checker\backend\.env`
- `.env` values now override stale inherited environment values instead of losing to them
- `ENV_FILE_PATH` and `ENV_FILE_LOADED` are exposed for verification
- `EMAIL_HOST`, `EMAIL_HOST_USER`, `DEFAULT_FROM_EMAIL`, and `FRONTEND_BASE_URL` are normalized through a string helper
- `EMAIL_HOST_PASSWORD` is normalized and all whitespace is removed before use
- `EMAIL_BACKEND` still supports override by environment variable
- SMTP is used only when `EMAIL_HOST` is configured
- console backend remains the fallback when SMTP is not configured
- `EMAIL_USE_TLS`, `EMAIL_USE_SSL`, and `EMAIL_TIMEOUT` are parsed through helpers
- `SERVER_EMAIL` matches `DEFAULT_FROM_EMAIL`
- startup logging now prints safe email settings without printing `EMAIL_HOST_PASSWORD`

### `backend/common/utils.py`

Hardened environment parsing so that:

- boolean values tolerate quoted strings and blank values
- integer values tolerate quoted strings and blank values
- `.env` parsing is less likely to fail because of formatting inconsistencies

### `backend/finance/email_service.py`

Added a centralized plain-text email helper that:

- validates recipient email addresses before sending
- logs the active mail configuration once per process without printing the password
- logs every email attempt with event type, expense id, recipient, and result
- uses synchronous `send_mail(..., fail_silently=False)` so failures are visible
- provides dedicated workflow functions for submitted, reviewer-approved, rejected, and final-approved events
- exposes a reusable safe configuration snapshot used by management commands

### `backend/finance/services.py`

Updated workflow trigger points so that:

- maker submit sends an email to the selected reviewer
- reviewer approval sends an email to the selected approver
- reviewer rejection sends an email to the maker
- approver rejection sends an email to the maker
- final approver approval still sends an email to the maker
- dashboard notifications remain in sync with the workflow events

### `backend/finance/management/commands/test_email.py`

Added a new verification command:

- `python manage.py test_email --to you@example.com`

This command:

- prints the effective email configuration except the password
- shows the resolved `.env` path and whether it was loaded
- sends a real test email through the configured backend
- reports either success or the exact exception class and message

### `backend/finance/management/commands/send_test_email.py`

Converted the existing command into an alias for `test_email` so older usage still works:

- `python manage.py send_test_email --to you@example.com`

### `backend/finance/tests.py`

Updated/added tests to cover:

- maker submit -> reviewer email
- reviewer approval -> approver email
- reviewer rejection -> maker email
- approver rejection -> maker email

### `backend/.env`

Confirmed the active SMTP settings are now aligned correctly for Gmail:

- `EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend`
- `EMAIL_HOST=smtp.gmail.com`
- `EMAIL_PORT=587`
- `EMAIL_HOST_USER=tirumala.m01@gmail.com`
- `DEFAULT_FROM_EMAIL=tirumala.m01@gmail.com`
- `EMAIL_USE_TLS=True`
- `EMAIL_USE_SSL=False`
- `EMAIL_TIMEOUT=30`
- `EMAIL_HOST_PASSWORD` resolves to a 16-character app password at runtime

## Important note for Gmail

If you are using Gmail SMTP:

- host should be `smtp.gmail.com`
- port should usually be `587`
- `EMAIL_USE_TLS=True`
- the password must be a 16-character Google App Password, not your normal Gmail login password
- any spaces from the copied app password must be removed
- the backend must be restarted after changing `backend/.env`

If you see `SMTPAuthenticationError: (534, b'5.7.9 Application-specific password required')`, Gmail SMTP is reachable, but Django is not authenticating with a valid Gmail app password.

## Files changed

- `backend/config/settings.py`
- `backend/common/utils.py`
- `backend/finance/email_service.py`
- `backend/finance/services.py`
- `backend/finance/management/commands/test_email.py`
- `backend/finance/management/commands/send_test_email.py`
- `backend/finance/tests.py`
- `backend/.env`
- `EMAIL_SETUP.md`
- `EMAIL_ISSUES_AND_FIXES.md`

## Verification status

The fix was verified live from the backend project:

- `python manage.py test_email --help` confirmed the new command is registered
- `python manage.py shell` confirmed:
  - `ENV_FILE_PATH = E:\Arcot-maker-checker\backend\.env`
  - `ENV_FILE_LOADED = True`
  - `EMAIL_BACKEND = django.core.mail.backends.smtp.EmailBackend`
  - `EMAIL_HOST = smtp.gmail.com`
  - `EMAIL_PORT = 587`
  - `EMAIL_USE_TLS = True`
  - `EMAIL_HOST_USER = tirumala.m01@gmail.com`
  - `DEFAULT_FROM_EMAIL = tirumala.m01@gmail.com`
  - runtime password length = `16`
- `python manage.py test_email --to tirumala.m01@gmail.com` sent successfully with `sent_count=1`

## Final conclusion

Django is now definitely using the Gmail app password from `backend/.env`.

The confirmed root cause was not Gmail connectivity. The confirmed root cause was configuration loading: older environment values could override `backend/.env`, so Django could authenticate with an outdated password even after `.env` was corrected.
