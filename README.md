# Petty Cash Management System

Advance-based petty cash system with:

- React + Vite + Tailwind frontend
- Django REST Framework backend
- PostgreSQL
- JWT authentication

## Demo Credentials

- `checker1 / password`
- `checker2 / password`
- `maker1 / password`
- `maker2 / password`

## Backend Setup

Windows PowerShell:

```powershell
cd backend

py -3 -m venv .venv
.venv\Scripts\activate

pip install -r requirements.txt

Copy-Item .env.example .env
```

macOS / Linux:

```bash
cd backend

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

cp .env.example .env
```

Create a PostgreSQL database named `petty_cash_db`, or update `backend/.env` with your own database values.

Run migrations and seed demo data:

Windows PowerShell:

```powershell
py -3 manage.py migrate
py -3 manage.py seed_demo_data
py -3 manage.py runserver
```

macOS / Linux:

```bash
python3 manage.py migrate
python3 manage.py seed_demo_data
python3 manage.py runserver
```

Backend demo URL:

- `http://127.0.0.1:8000`
- API root: `http://127.0.0.1:8000/api/`

## Frontend Setup

Windows PowerShell:

```powershell
cd frontend

npm install

Copy-Item .env.example .env
npm run dev
```

macOS / Linux:

```bash
cd frontend

npm install

cp .env.example .env
npm run dev
```

Frontend demo URL:

- `http://127.0.0.1:5173`

## Local Environment Variables

### Backend

File: `backend/.env`

Important values:

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG`
- `DJANGO_ALLOWED_HOSTS`
- `POSTGRES_DB`
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`
- `POSTGRES_HOST`
- `POSTGRES_PORT`
- `CORS_ALLOWED_ORIGINS`

### Frontend

File: `frontend/.env`

Important value:

- `VITE_API_BASE_URL=http://127.0.0.1:8000/api/`

## Authentication Behavior

- This frontend stores JWT access and refresh tokens in `sessionStorage`.
- `sessionStorage` is isolated per browser tab, so logging in as `MAKER` in one tab and `CHECKER` in another tab does not overwrite the first tab's auth state.
- `localStorage` is shared across tabs. If tokens were stored there, a second login in another tab would replace the first user's tokens for all tabs.
- For local testing, separate tabs now work correctly. Using Chrome normal mode for one user and Incognito for another user is still a simple testing approach if you want even stronger isolation.

## Local UAT Flow

1. Login as `checker1`
2. Allocate a new advance to `maker1`
3. Logout and login as `maker1`
4. Create a new expense against the available advance
5. Open expense details and submit it
6. Logout and login as `checker1`
7. Review the submitted expense
8. Logout and login as `checker2`
9. Approve the reviewed expense
10. Logout and login as `maker1`
11. Upload the bill
12. Logout and login as `checker2`
13. Verify and close the bill

Detailed manual validation steps are in `UAT_CHECKLIST.md`.

## Helpful Commands

Backend:

Windows PowerShell:

```powershell
cd backend
.venv\Scripts\activate
py -3 manage.py migrate
py -3 manage.py seed_demo_data
py -3 manage.py test
py -3 manage.py runserver
```

macOS / Linux:

```bash
cd backend
source .venv/bin/activate
python3 manage.py migrate
python3 manage.py seed_demo_data
python3 manage.py test
python3 manage.py runserver
```

Frontend:

```powershell
cd frontend
npm install
npm run dev
npm run build
```
## Cross-Platform Notes

- The backend reads database settings from `backend/.env`. Do not hardcode local database credentials in `backend/config/settings.py`.
- `pywin32` is installed only on Windows, so `pip install -r requirements.txt` now works on macOS too.
- If your manager already cloned the repo, they should pull the latest changes, recreate `backend/.env` from `backend/.env.example`, and confirm PostgreSQL is running with the values in that file.
