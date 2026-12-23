# CivicDesk – Civic Complaint Management Platform

CivicDesk is a role-based platform for reporting, assigning, resolving, and tracking civic complaints such as potholes, garbage issues, broken streetlights, and water leakages. It was developed as an academic project for the IIT Madras BS Degree Programme, Software Engineering Project (MAY2026-Team-101).

## Live Website

- **Hosted website:** [https://civicdeskindia.vercel.app/](https://civicdeskindia.vercel.app/)
- **Register:** [https://civicdeskindia.vercel.app/register](https://civicdeskindia.vercel.app/register)
- **Login:** [https://civicdeskindia.vercel.app/login](https://civicdeskindia.vercel.app/login)

## User Roles and Permissions

CivicDesk has four roles: `Citizen`, `Officer`, `Worker`, and `Admin`.

### Citizen
- Register and log in immediately after creating an account.
- Submit complaints with category, priority, description, location, and optional photographs.
- View and track their own complaints, status history, and notifications.
- Submit feedback after a complaint is resolved.
- Manage their profile and password.

### Officer
- Register and wait for administrator approval before logging in.
- View and manage complaints assigned to them.
- Update complaint progress and priority.
- Manage active workers in their department and assign field tasks.
- View department-level analytics and notifications.

### Worker
- Register and wait for administrator approval before logging in.
- View tasks assigned to them and update task progress.
- Upload evidence photographs and add a resolution note when resolving a task.
- Apply for a department transfer and track its status.

### Administrator

The administrator manages the overall platform, including complaints, staff accounts, departments, transfer applications, announcements, contact messages, analytics, and activity logs. Admin accounts cannot be created through public registration; they are provisioned through the backend environment configuration.

**Hosted demo admin credentials**

- **Email:** `admin@gmail.com`
- **Password:** `Admin@123`

## Complaint Workflow

1. **Pending:** A citizen submits a complaint.
2. **Assigned:** An administrator assigns it to an officer.
3. **In Progress:** The officer manages the case and may assign field work to a worker.
4. **Resolved:** The worker completes the task and adds a resolution note.
5. **Closed:** The administrator closes the complaint.

An officer can also return a complaint to the administrator for review. Status changes are recorded in the complaint history.

## Main Features

- Role-based dashboards and access control.
- Complaint submission, assignment, tracking, and status history.
- Department and staff management.
- Worker task assignment and evidence uploads.
- Notifications and email updates (when mail is configured).
- Citizen feedback and platform analytics.
- Announcements, public contact form, and activity logs.

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | Vue 3, Vue Router, Vite, Tailwind CSS, Axios, Chart.js |
| Backend | Python, Flask, Flask-RESTful, Flask-SQLAlchemy, Flask-JWT-Extended |
| Database | PostgreSQL (Neon deployment) / SQLite (local default) |
| Deployment | Vercel (frontend), Render (backend) |

## Project Structure

```text
CivicDesk/
├── frontend/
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
    ├── app.py
    ├── api.py
    ├── api_admin.py
    ├── api_auth.py
    ├── api_citizen.py
    ├── api_officer.py
    ├── api_worker.py
    ├── models.py
    ├── seed_data.py
    └── requirements.txt
```

## Run Locally

### 1. Backend

```bash
cd backend
python -m venv venv
```

Activate the environment:

```bash
# Windows PowerShell
.\venv\Scripts\Activate.ps1

# macOS / Linux
source venv/bin/activate
```

Install dependencies, configure `backend/.env` using `.env.example`, and start the API:

```bash
pip install -r requirements.txt
python app.py
```

The backend runs at `http://127.0.0.1:5000` by default.

### 2. Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

The local frontend runs at `http://localhost:5173`.

## Environment Variables

Configure these values in `backend/.env` (do not commit this file):

```env
DATABASE_URL=your_database_connection_string
JWT_SECRET_KEY=your_long_random_secret
ADMIN_NAME=Administrator
ADMIN_EMAIL=your_admin_email
ADMIN_PASSWORD=your_strong_admin_password
SEED_DEFAULT_PASSWORD=your_demo_account_password
ALLOWED_ORIGINS=http://localhost:5173
```

Configure SMTP variables only when email notifications are required. The administrator account is created or updated from `ADMIN_NAME`, `ADMIN_EMAIL`, and `ADMIN_PASSWORD` when the backend initializes the database.

## Deployment

The live frontend is hosted on Vercel, with the Flask backend deployed separately. The project supports a Neon PostgreSQL database. See [`README_DEPLOYMENT.md`](./README_DEPLOYMENT.md) for deployment steps and environment configuration.

## Testing

Run backend tests:

```bash
cd backend
python -m pytest tests/ -v
```

Run frontend unit tests and create a production build:

```bash
cd frontend
npm run test:unit
npm run build
```

## Important Notes

- Public registration is available only for citizens, officers, and workers. Officer and worker accounts require administrator approval.
- Citizens can access only their own complaints; officers can access complaints assigned to them; workers can access their assigned tasks.
- Uploaded images support PNG, JPG, and JPEG formats, with a 5 MB limit.
- Seed demo records with `python seed_data.py` from the `backend/` directory. Use `--reset` only when you intend to wipe and recreate the seeded data.
- Keep production credentials and secret keys private. Change demo credentials before using the platform in a real deployment.
