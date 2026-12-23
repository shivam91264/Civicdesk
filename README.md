# CivicDesk - Civic Complaint Management Platform

CivicDesk is a role-based civic issue management platform for reporting, routing, assigning, resolving, and tracking municipal complaints. Citizens submit issues, officers manage cases and field workers, workers complete assigned tasks, and administrators control the platform.

The application is an academic project developed for the IIT Madras BS Degree Programme, Software Engineering Project (MAY2026-Team-101).

## Table of Contents

- [Platform Overview](#platform-overview)
- [Roles and Permissions](#roles-and-permissions)
- [Complaint Lifecycle](#complaint-lifecycle)
- [Registration and Login](#registration-and-login)
- [Dashboard Access](#dashboard-access)
- [Feature Guide](#feature-guide)
- [Public Pages](#public-pages)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Backend Architecture](#backend-architecture)
- [Database Models](#database-models)
- [API Overview](#api-overview)
- [Authentication and Security](#authentication-and-security)
- [Environment Configuration](#environment-configuration)
- [Installation and Setup](#installation-and-setup)
- [Running the Application](#running-the-application)
- [Seed Data and Test Accounts](#seed-data-and-test-accounts)
- [Testing](#testing)
- [Development Notes](#development-notes)

## Platform Overview

CivicDesk centralizes the complete complaint workflow:

- Citizens submit location-specific civic complaints with categories, priorities, descriptions, and optional photographs.
- The category is automatically mapped to a municipal department.
- Administrators assign complaints to active officers.
- Officers review complaints, update progress and priority, manage department workers, and assign field work.
- Workers accept work in their assigned department and upload progress evidence or resolution photos.
- Citizens track status history and submit feedback after resolution.
- Notifications, email messages, activity logs, analytics, and announcements keep users informed.

## Roles and Permissions

The backend recognizes exactly four roles: `Citizen`, `Officer`, `Worker`, and `Admin`. Frontend routing also accepts `Administrator` as an alias, but normal backend accounts use `Admin`.

### Citizen

Citizens are public users who report and follow their own complaints.

Citizens can:

- Register and obtain an active account immediately.
- Submit a complaint with title, category, priority, description, incident date, preferred visit time, location, ward, area, street, landmark, urgency note, and one optional image.
- View only their own complaint list and complaint details.
- Search and filter their complaints.
- View complaint status summaries and category statistics.
- Follow status history and resolution progress.
- Submit feedback once a complaint is `Resolved`.
- Provide an overall 1-5 rating, detailed service ratings, feedback categories, comments, recommendations, improvement suggestions, and optional anonymity.
- Read and mark notifications.
- View personal account activity and login-related actions.
- Manage profile details, profile photo, password, and recovery information.

Citizens cannot approve staff accounts, manage departments, view other citizens' complaints, assign officers or workers, or change complaint status directly.

### Officer

Officers operate within an assigned department and manage complaints allocated to them.

Officers can:

- Register only; approval by an administrator is required before login.
- View complaints assigned specifically to them.
- Search and filter complaints by status, priority, and category.
- View citizen details, complaint evidence, status history, related complaints, and an estimated seven-day SLA date.
- Change an assigned complaint from `Assigned` to `In Progress`.
- Change complaint priority among `Low`, `Medium`, `High`, and `Emergency`.
- Browse workers across the platform, but manage and assign only active workers in the officer's own department.
- View worker availability, workload, completion counts, ratings, and recent activity.
- Edit name, phone, and designation for workers in their own department.
- Suspend or reactivate a worker in their own department.
- Assign or reassign a complaint to a worker in their own department.
- Set assignment notes, priority, and an expected completion date.
- Return an assigned complaint to the administrator for re-review with a required remark.
- Mark work as in progress through the worker assignment workflow.
- View officer analytics and department-level task statistics.
- Read notifications and mark them as read.
- Manage their profile and profile photo.

Officers cannot assign themselves complaints, close or resolve complaints through the officer status API, edit workers outside their department, transfer a worker department, create departments, approve account registrations, or publish announcements.

### Worker

Workers perform field work for cases assigned by an officer.

Workers can:

- Register only; approval by an administrator is required before login.
- View only tasks assigned to them through the latest assignment.
- View assigned, in-progress, completed, and resolved tasks.
- Search assigned tasks.
- View task details, evidence photos, history, location, and assigned officer.
- Change a task from `Assigned` or `In Progress` to `In Progress` or `Resolved`.
- Require a resolution note when marking a task `Resolved`.
- Upload work/evidence photos; images are limited to PNG, JPG, or JPEG and 5 MB.
- Submit feedback to administrators only by department application; workers do not submit complaint feedback.
- Browse active departments and apply to transfer departments.
- Withdraw a pending department application.
- View department application status and administrator remarks.
- Read notifications and mark them as read.
- Manage profile details, profile photo, password, and notification preferences.

Workers cannot assign complaints to themselves, change complaint priority, close a complaint, edit another worker's account, or approve their own department transfer.

Workers cannot apply for a department transfer while they have an ongoing `Assigned` or `In Progress` task.

### Administrator

The administrator is the platform owner and does not self-register. It is created automatically from environment variables or with built-in development defaults.

Administrators can:

- View platform-wide dashboards and analytics.
- View, search, filter, and review every complaint.
- Assign complaints to active officers in the complaint's department.
- Escalate or close complaints directly.
- Return a complaint from Under Review to a selected officer.
- Approve or reject pending officer and worker registrations.
- Create, edit, and delete departments that have no members and no active complaints.
- Set department status as `Active`, `Inactive`, or `Under Maintenance`.
- Assign an active officer as department head.
- View department workloads, resolution performance, and worker/officer counts.
- Review, approve, or reject worker department-transfer applications.
- Suspend or reactivate officers.
- Transfer officers between departments.
- View officer details and officer performance.
- Review system activity logs and login activity.
- Create, edit, schedule, publish, archive, pin, and delete announcements.
- Target announcements to citizens, officers, workers, or all users.
- Receive and review public contact messages.
- Mark contact messages read/unread and delete them.
- Manage personal profile, photo, notification preferences, login sessions, and password.

Administrators cannot register through `/api/register`; public registration explicitly rejects the `Admin` role.

## Complaint Lifecycle

The implemented status workflow is:

1. `Pending` - citizen submits a complaint.
2. `Under Review` - an officer can return the case to the administrator for re-review.
3. `Assigned` - an administrator assigns the case to an officer, or an officer accepts it for field management.
4. `In Progress` - an officer advances an assigned case, or an officer assigns it to a field worker.
5. `Resolved` - the worker marks the task resolved with a resolution note.
6. `Closed` - an administrator closes the complaint directly.

Workers can set only `In Progress` or `Resolved`. Officers can set only `Assigned` to `In Progress`. Administrators can close a complaint directly. Once a complaint is `Resolved` or `Closed`, normal worker updates are blocked.

Every status change creates a `StatusLog` entry. Citizens receive notifications and email updates where mail is enabled.

## Registration and Login

### Citizen Registration

1. Open `http://localhost:5173/register`.
2. Select `Citizen`.
3. Enter a name, valid email, 10-digit mobile number, residential address, city, pincode, and matching password.
4. The password must contain at least eight characters, including uppercase, lowercase, and a number.
5. Accept the terms and submit.
6. Citizen accounts are created with `active` status and can log in immediately.

### Officer or Worker Registration

1. Open `http://localhost:5173/register`.
2. Select `Civic Officer` or `Field Worker`.
3. Complete the same required registration fields.
4. Submit the registration.
5. The account is created with `pending` status.
6. The account cannot log in until an administrator approves it.
7. Administrators can approve or reject the account from the officer management or approval interface.
8. A rejected account is assigned `rejected` status and cannot log in.

### Administrator Account

There is no public administrator registration page or API. The administrator is provisioned automatically by `backend/models.py` when the database starts:

Set `ADMIN_NAME`, `ADMIN_EMAIL`, and `ADMIN_PASSWORD` in `backend/.env` (or your deployment environment). The backend provisions or updates the administrator matching `ADMIN_EMAIL`; it does not use a built-in default account or password.

### Login

1. Open `http://localhost:5173/login`.
2. Enter the registered email and password.
3. Pending accounts receive a pending-approval message.
4. Suspended or rejected accounts receive an inactive-account error.
5. Active users receive a JWT access token and refresh token.
6. CivicDesk redirects the user to the dashboard matching the account role.

Role prefixes are enforced by the Vue router: `/citizen/*`, `/officer/*`, `/worker/*`, or `/admin/*`. Attempting to open another role's section redirects to the authenticated role's dashboard.

### Password Reset

1. Open `/forgot-password`.
2. Enter a registered email.
3. The backend creates a six-digit OTP valid for ten minutes.
4. The OTP is stored as a hash and can be used for a maximum of five incorrect attempts.
5. Enter the email, OTP, and a new password of at least eight characters.
6. The OTP is single-use and removed after a successful reset.

When Flask debug mode is enabled, the forgot-password response includes `dev_otp`; production mail should deliver the OTP instead.

## Dashboard Access

| Role | Dashboard route | Primary purpose |
|---|---|---|
| Citizen | `/citizen/dashboard` | Complaint summary, recent complaints, and category statistics |
| Officer | `/officer/dashboard` | Assigned complaint queue, emergency cases, and worker snapshot |
| Worker | `/worker/dashboard` | Active task counts, current task, assignments, and emergencies |
| Administrator | `/admin/dashboard` | Platform-wide complaint and staff overview |

## Feature Guide

### Citizen Features

- **Submit Complaint:** `/citizen/submit`
- **My Complaints:** `/citizen/complaints`
- **Complaint Details:** `/citizen/complaintdetails/:id`
- **Tracking:** `/citizen/track/:id`
- **Resolved Complaint Feedback:** `/citizen/feedback/:id`
- **Notifications:** `/citizen/notifications`
- **Activity:** `/citizen/activity`
- **Profile:** `/citizen/profile`

Complaint submission validates title, category, priority, description length, ward, area, and street. Valid categories are Garbage Collection, Overflowing Dustbin, Illegal Waste Dumping, Potholes, Road Damage, Public Property Damage, Broken Streetlight, Water Leakage, Blocked Drainage, and Other. Each category is routed to its mapped department.

### Officer Features

- **Complaint Queue:** `/officer/complaints`
- **Complaint Details:** `/officer/complaintdetails/:id`
- **Worker Management:** `/officer/workers`
- **Assign Worker:** `/officer/assign/:id`
- **Analytics:** `/officer/analytics`
- **Notifications:** `/officer/notifications`
- **Profile:** `/officer/profile`

Officers see only complaints assigned to their user account. Worker management can display organization-wide worker cards, but editing, suspending, or assigning remains restricted to the officer's own department.

### Worker Features

- **Assigned Tasks:** `/worker/tasks`
- **Task Details:** `/worker/task/:id`
- **Update Task:** `/worker/update/:id`
- **Completed Tasks:** `/worker/completed`
- **Department Applications:** `/worker/departmentapplications`
- **Notifications:** `/worker/notifications`
- **Profile:** `/worker/profile`

The worker's task set is derived from assignment records. A reassignment supersedes the previous worker for the latest task assignment.

### Administrator Features

- **Department Management:** `/admin/departmentmanagement`
- **Department Applications:** `/admin/departmentapplications`
- **Officer Details:** `/admin/officerdetails/:id`
- **Officer Management:** `/admin/officermanagement`
- **Complaint Management:** `/admin/complaints`
- **System Analytics:** `/admin/systemanalytics`
- **Activity Logs:** `/admin/activitylogs`
- **Announcements:** `/admin/announcements`
- **Contact Messages:** `/admin/contactmessages`
- **Notifications:** `/admin/notifications`
- **Profile:** `/admin/profile`

## Public Pages

| Route | Purpose |
|---|---|
| `/` | Landing page and public platform statistics |
| `/about` | Project and platform information |
| `/services` | Civic service overview |
| `/how-it-works` | Complaint workflow explanation |
| `/contact` | Public contact form |
| `/faq` | Frequently asked questions |
| `/login` | Authentication |
| `/register` | Citizen, officer, or worker registration |
| `/forgot-password` | OTP password reset |

The public contact form requires a name of at least three characters, a valid email, subject, and message of at least twenty characters.

## Technology Stack

### Frontend

- Vue 3
- Vue Router 4
- Vite
- Tailwind CSS
- Axios
- Chart.js
- Lucide Vue Next
- jsPDF
- Vitest and Vue Test Utils

### Backend

- Python 3.10 or newer
- Flask
- Flask-SQLAlchemy
- Flask-JWT-Extended
- Flask-CORS
- Flask-Limiter
- Flask-RESTful
- Flask-Mail-related SMTP implementation
- Werkzeug password hashing
- python-dotenv
- pytest and pytest-html

### Database

- SQLite with SQLAlchemy by default
- `DATABASE_URL` may be changed to another SQLAlchemy-compatible database URI

## Project Structure

```text
CivicDesk/
├── frontend/
│   ├── public/
│   └── src/
│       ├── components/
│       ├── router/
│       └── views/
│           ├── admin/
│           ├── auth/
│           ├── citizen/
│           ├── officer/
│           ├── public/
│           └── worker/
└── backend/
    ├── api.py
    ├── api_admin.py
    ├── api_auth.py
    ├── api_auth_utils.py
    ├── api_citizen.py
    ├── api_officer.py
    ├── api_worker.py
    ├── app.py
    ├── mail.py
    ├── models.py
    ├── seed_data.py
    ├── tests/
    ├── Uploads/
    └── requirements.txt
```

## Backend Architecture

- `app.py` creates the Flask application, configures CORS, JWT, rate limiting, database, upload folder, and routes.
- `api.py` registers general, auth, citizen, officer, admin, and worker blueprints.
- `api_auth.py` implements registration, login, refresh, logout, profile lookup, password reset, and password change.
- `api_auth_utils.py` implements role guards, JWT blocklisting, activity logging, validation, and rate limiting.
- `api_citizen.py` implements citizen complaints, feedback, notifications, tracking, activity, and profile operations.
- `api_officer.py` implements assigned complaint and department worker workflows.
- `api_worker.py` implements task updates, evidence uploads, and department applications.
- `api_admin.py` implements platform administration, analytics, departments, staff, complaints, announcements, contact messages, and profiles.
- `mail.py` sends best-effort SMTP notifications and never raises mail failures into the API.
- `models.py` defines SQLAlchemy models and initializes the database and default administrator.

## Database Models

| Model | Responsibility |
|---|---|
| `User` | User identity, role, status, department, profile, and contact details |
| `Department` | Municipal department, code, status, description, and department head |
| `Complaint` | Civic complaint, category, priority, location, assignment, and status |
| `StatusLog` | Immutable status transition history |
| `OfficerNote` | Internal officer-only complaint notes |
| `DepartmentApplication` | Worker request to join another department |
| `ComplaintImages` | Complaint or field-evidence image URLs |
| `Feedback` | Citizen feedback for a resolved complaint |
| `Notification` | User-facing in-app notification |
| `Assignment` | Complaint-to-worker assignment and expected completion details |
| `ActivityLog` | Audited user and administrative actions |
| `TokenBlocklist` | Revoked JWT identifiers |
| `LoginSession` | Login device, browser, IP, and refresh-session metadata |
| `NotificationPreference` | Per-user notification preferences |
| `PasswordResetOTP` | Hashed, expiring password reset OTP |
| `ContactMessage` | Public contact submissions |
| `Announcement` | System announcement content and lifecycle |

The default database file is `backend/instance/civicdesk.db`.

## API Overview

All API routes use `/api` as their prefix. Protected routes require `Authorization: Bearer <access_token>`.

### General

| Method | Endpoint | Access |
|---|---|---|
| POST | `/api/contact` | Public |
| GET | `/api/public-stats` | Public |
| GET | `/api/uploads/<filename>` | Public |

### Authentication

| Method | Endpoint | Access |
|---|---|---|
| POST | `/api/register` | Public |
| POST | `/api/login` | Public |
| POST | `/api/logout` | Authenticated |
| POST | `/api/refresh` | Refresh token |
| GET | `/api/me` | Authenticated |
| POST | `/api/forgot-password` | Public |
| POST | `/api/reset-password` | Public |
| POST | `/api/change-password` | Authenticated |

### Citizen

Citizen routes are under `/api/citizen/`, including complaints, complaint summary, tracking, feedback, notifications, activity, dashboard, and profile.

### Officer

Officer routes are under `/api/officer/`, including assigned complaints, status and priority changes, complaint return, department workers, worker assignment and status controls, analytics, notifications, activity, dashboard, and profile.

### Worker

Worker routes are under `/api/worker/`, including dashboard, task list and details, status updates, evidence photos, notifications, profile, departments, and department applications.

### Administrator

Admin routes are under `/api/admin/`, including dashboard, system analytics, officer approval and management, department management and applications, all complaint management, announcements, contact messages, activity logs, notifications, sessions, and profile.

For exact request and response fields, use `backend/YAML/openapi.yaml`.

## Authentication and Security

- Passwords are hashed with Werkzeug password hashing.
- Login returns JWT access and refresh tokens.
- Protected endpoints verify the role and active account status.
- JWT identifiers are blocklisted after logout or session revocation.
- Refresh tokens can issue a new access token until revoked or expired.
- Vue stores `token`, `refresh_token`, and `user` in browser local storage.
- Automatic Axios refresh retries one request after an access-token 401 response.
- Failed logins are recorded in login sessions.
- OTP values are hashed and expire after ten minutes.
- Citizens can access only complaints they created.
- Officers can access only complaints assigned to them.
- Workers can access only their assigned tasks.
- Admin routes are restricted to active administrator accounts.
- Registration and login endpoints are rate limited.
- Uploaded complaint and profile images are restricted to PNG, JPG, and JPEG with a 5 MB limit.
- CORS allows localhost frontend origins by default.

## Environment Configuration

Copy `backend/.env.example` to `backend/.env` and set the values for your environment. The `.env` file is ignored by Git; do not commit it.

```dotenv
# Application
FLASK_DEBUG=false
ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173

# PostgreSQL database (Neon connection string)
DATABASE_URL=postgresql+psycopg://USER:PASSWORD@HOST/DBNAME?sslmode=require

# JWT
JWT_SECRET_KEY=generate-a-long-random-secret

# Upload location
UPLOAD_FOLDER=D:\absolute\path\to\backend\Uploads

# Initial administrator
ADMIN_NAME=Administrator
ADMIN_EMAIL=your-admin-email@example.com
ADMIN_PHONE=
ADMIN_PASSWORD=use-a-unique-strong-password

# Seeded demo accounts (all use this password)
SEED_DEFAULT_PASSWORD=use-a-separate-strong-password

# SMTP
MAIL_ENABLED=false
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USE_TLS=true
SMTP_USERNAME=
SMTP_PASSWORD=
MAIL_FROM_NAME=CivicDesk
MAIL_FROM_ADDRESS=
FRONTEND_URL=http://localhost:5173

# Optional rate-limit storage
RATELIMIT_STORAGE_URI=memory://
```

Set `MAIL_ENABLED=true` and provide `SMTP_USERNAME`, `SMTP_PASSWORD`, and `MAIL_FROM_ADDRESS` to enable email. SMTP credentials are independent from administrator login credentials.

Do not use a real account password for the SMTP password unless the provider explicitly requires it; use the provider's app-password or API credential mechanism.

## Installation and Setup

### Prerequisites

- Node.js 22.18.0 or newer, or 24.12.0 or newer
- npm
- Python 3.10 or newer
- pip
- Git

### Backend Setup

Windows PowerShell:

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Ubuntu or macOS:

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
python3 -m pip install --upgrade pip
pip install -r requirements.txt
```

Create `backend/.env`, then start the API:

```bash
python app.py
```

The API listens on `http://127.0.0.1:5000` by default.

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend listens on `http://localhost:5173` by default.

## Running the Application

Start two terminals:

Terminal 1:

```bash
cd backend
python app.py
```

Terminal 2:

```bash
cd frontend
npm run dev
```

Open `http://localhost:5173`.

The frontend API origin defaults to `http://127.0.0.1:5000`. To override it locally, create `frontend/.env.local` from `frontend/.env.example` and set `VITE_API_BASE_URL`. In Vercel, set this variable to the Render backend origin (without `/api`).

## Deployment

The repository includes a Render Blueprint in `render.yaml` for the Flask API and a Vercel SPA rewrite in `frontend/vercel.json`.
See the step-by-step [deployment guide](./README_DEPLOYMENT.md) for Neon, Render, Vercel, environment variables, and upload storage.

1. Create a Neon PostgreSQL database and copy its connection string.
2. Deploy the repository to Render using the Blueprint. Enter the Neon connection string for `DATABASE_URL`; set `ADMIN_EMAIL`, `ADMIN_PASSWORD`, `SEED_DEFAULT_PASSWORD`, and `ALLOWED_ORIGINS` when prompted. `ALLOWED_ORIGINS` must contain the exact Vercel site origin, such as `https://civicdesk.example`.
3. In Vercel, import the repository, set the project root to `frontend`, and set `VITE_API_BASE_URL` to the Render service origin, such as `https://civicdesk-api.onrender.com`. Set it for each environment you deploy, then redeploy.
4. Seed the database only if you want demo records: run `python seed_data.py` from `backend/` with the production environment variables configured. Do not use `--reset` on a database containing data you need.

Uploads currently use the backend filesystem. Configure persistent storage for `UPLOAD_FOLDER` on Render before relying on uploaded images surviving service restarts or redeploys.

## Seed Data and Test Accounts

The seed script creates reproducible, India-based demonstration data across the database models. Set `SEED_DEFAULT_PASSWORD` and the administrator variables in `backend/.env`, then run it from `backend/`:

```bash
python seed_data.py
```

The random seed defaults to `42`; pass `--seed <integer>` to choose another repeatable dataset.

To wipe and reseed the database:

```bash
python seed_data.py --reset
```

The script leaves an existing complaint dataset unchanged unless `--reset` is used. Seeded demo accounts use the password configured by `SEED_DEFAULT_PASSWORD`; no demo password is embedded in the code or printed by the script.

- Citizen accounts use `example.com` addresses; officer and worker accounts use the reserved `civicdesk.example` domain.

## Testing

Backend tests use pytest.

```bash
cd backend
python -m pytest tests/ -v
```

Run a test file:

```bash
python -m pytest tests/test_auth.py -v
python -m pytest tests/test_citizen.py -v
python -m pytest tests/test_officer.py -v
python -m pytest tests/test_worker.py -v
python -m pytest tests/test_admin.py -v
```

Generate an HTML report:

```bash
python -m pytest tests/ --html=tests/test_report.html --self-contained-html
```

Frontend unit tests:

```bash
cd frontend
npm run test:unit
```

Build the frontend:

```bash
cd frontend
npm run build
```

## Development Notes

- Complaint IDs are presented as `CMP-00001`, `CMP-00002`, and so on.
- Category-to-department routing is implemented in `api_citizen.py`.
- Valid complaint priorities are `Low`, `Medium`, `High`, and `Emergency`.
- Department statuses are `Active`, `Inactive`, and `Under Maintenance`.
- User statuses are `active`, `pending`, `suspended`, and `rejected`.
- Rejection is not a regular login status; login accepts only `active`.
- The officer dashboard uses a placeholder seven-day SLA window.
- Skills, experience, and worker area fields visible in some UI mockups are not persisted database fields.
- Optional uploaded media is stored on disk in `backend/Uploads/`.
- Mail delivery is best-effort and does not prevent successful complaint or account operations.
