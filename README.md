# Django + React Starter

A clean, production-ready full-stack boilerplate using **Django 5.2** + **React 18 (Vite)**, pre-loaded with all 59 EMIS employees.

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 5.2, Django REST Framework, djangorestframework-simplejwt |
| Frontend | React 18, Vite, Axios, React Router v6, React Toastify |
| Database | MySQL 8 (`django_app`) |
| Auth | JWT (access + refresh tokens), Django PBKDF2 password hashing |

---

## Features

- **JWT Authentication** — login, register, token refresh, change password
- **Custom User Model** — extends Django's AbstractUser with `role`, `phone`, `avatar` fields
- **Role-based access** — admin, manager, developer, viewer
- **Auto token refresh** — Axios interceptor silently refreshes expired tokens on 401
- **Protected routes** — React Router guards redirect unauthenticated users
- **Collapsible sidebar** — dark-themed layout with user avatar and logout
- **Dashboard** — stat cards, profile view, paginated users table (admin/manager only)
- **API health check** — shows Django version and total user count
- **Django Admin** — full admin panel at `/admin/`
- **59 EMIS employees** pre-seeded with password `password`

---

## Project Structure

```
django-react-app/
├── backend/                        # Django 5.2 API
│   ├── config/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── api/
│   │   ├── models.py               # Custom User model
│   │   ├── serializers.py          # DRF serializers
│   │   ├── views.py                # All API views
│   │   ├── urls.py                 # API routes
│   │   └── admin.py
│   ├── scripts/
│   │   └── seed_emis_users.py      # Seeds all 59 EMIS employees
│   ├── requirements.txt
│   └── .env.example
└── frontend/                       # React 18 + Vite
    ├── src/
    │   ├── components/
    │   │   └── Layout.jsx          # Collapsible sidebar layout
    │   ├── context/
    │   │   └── AuthContext.jsx     # Auth state + login/logout
    │   ├── pages/
    │   │   ├── Login.jsx
    │   │   ├── Register.jsx
    │   │   └── Dashboard.jsx
    │   └── services/
    │       └── api.js              # Axios client with auto token refresh
    └── vite.config.js              # Proxy /api → Django port 8000
```

---

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- MySQL 8

### 1. Create the Database

```sql
CREATE DATABASE django_app CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. Backend Setup

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env        # fill in your DB credentials and SECRET_KEY
python manage.py migrate
python manage.py runserver  # runs on http://localhost:8000
```

### 3. Seed EMIS Employees

```bash
python scripts/seed_emis_users.py
```

All 59 employees are registered with password `password`.

### 4. Frontend Setup

```bash
cd frontend
npm install
npm run dev                 # runs on http://localhost:5173
```

---

## Demo Accounts

All accounts use password: **`password`**

| Name | Username | Role |
|------|----------|------|
| Varun (CTO) | `varun.m` | Admin |
| J. Jones Praveen | `jonespraveen_j` | Manager |
| Vaseekaran | `vaseekaran_r` | Manager |
| Gunaseelan Peter S | `peter_s` | Manager |
| Admin (default) | `admin` | Admin |

---

## API Endpoints

```
# Auth
POST   /api/auth/login/            Login → returns access + refresh tokens
POST   /api/auth/register/         Register a new user
GET    /api/auth/me/               Get current user profile
PATCH  /api/auth/me/               Update profile
POST   /api/auth/change-password/  Change password
POST   /api/auth/refresh/          Refresh access token

# Users (admin/manager only)
GET    /api/users/                 List all users (paginated)
GET    /api/users/:id/             Get user by ID
PATCH  /api/users/:id/             Update user
DELETE /api/users/:id/             Delete user

# Health
GET    /api/health/                Returns status, Django version, user count
```

---

## Environment Variables

```env
SECRET_KEY=your-django-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=django_app
DB_USER=root
DB_PASSWORD=
DB_HOST=localhost
DB_PORT=3306

JWT_ACCESS_TOKEN_LIFETIME_MINUTES=60
JWT_REFRESH_TOKEN_LIFETIME_DAYS=7

CORS_ALLOWED_ORIGINS=http://localhost:5173
```

---

## Extending This Boilerplate

1. Add new models to `backend/api/models.py`
2. Create serializers in `backend/api/serializers.py`
3. Add views in `backend/api/views.py`
4. Register routes in `backend/api/urls.py`
5. Run `python manage.py makemigrations && python manage.py migrate`
6. Add new pages in `frontend/src/pages/` and routes in `App.jsx`

---

## License

MIT
