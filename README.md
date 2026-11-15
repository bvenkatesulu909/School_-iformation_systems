# School Information System

A full-stack school management system with JWT login and modules for students, academics, attendance, fees, leave, timetables and notifications.

**Stack:** Python · Flask · SQLAlchemy · Flask-Migrate (Alembic) · JWT · bcrypt · React · Vite · Tailwind CSS · Axios · Render

## Modules (REST API)

| Module | Endpoint file | Purpose |
|---|---|---|
| Auth | `api/auth.py` | Login, JWT tokens, bcrypt password hashing |
| Students | `api/students.py` | Student records and profiles |
| Academics | `api/academics.py` | Classes, subjects and grades |
| Attendance | `api/attendance.py` | Daily attendance |
| Fees | `api/fees.py` | Fee structure, payments and dues |
| Leaves | `api/leaves.py` | Leave applications and approvals |
| Schedule | `api/schedule.py` | Timetables |
| Notifications | `api/notifications.py` | Announcements and alerts |

The frontend is a React single-page app with protected routes (`PrivateRoute`), an auth context, and a dashboard layout.

## Run locally

```bash
# Backend
cd backend
pip install -r requirements.txt
flask db upgrade
python run.py

# Frontend
cd frontend
npm install
npm run dev
```
