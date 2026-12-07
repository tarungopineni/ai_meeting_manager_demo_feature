<p align="center">
  <h1 align="center">AI Meeting Manager</h1>
  <p align="center">
    An AI-powered employee meeting and task management platform with role-based access control, automated meeting intelligence, and workflow automation.
  </p>
</p>

---

## Table of Contents
- [Try the Live Demo](#try-the-live-demo)
- [Introduction](#introduction)
- [Abstract](#abstract)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [Installation and Usage](#installation-and-usage)
- [How It Works](#how-it-works)
- [Architecture](#architecture)
- [Demo Mode](#demo-mode)
- [Preview](#preview)
- [Future Improvements](#future-improvements)

---

# Try the Live Demo

> **Recruiters and evaluators can explore the complete application without creating an account.**

### Live Application

**[Open the AI Meeting Manager](https://ai-meeting-manager-demo-feature.vercel.app/login)**

### How to use the Demo

1. Open the deployed application.
2. On the login page, click **Try Demo**.
3. A temporary authenticated demo session will be created automatically.
4. The demo initially opens with the **Manager** role.
5. Use the role-switching functionality to explore:
   - **Manager** — management-level functionality
   - **Coordinator** — coordination and task-management functionality
   - **Employee** — employee-level functionality and assigned tasks
6. Explore meetings, employees, tasks, dashboards, task assignment, verification workflows, and other available features.

No registration or real account is required.

The demo runs through the actual backend and authentication flow rather than using a frontend-only mock.

The live deployment currently has a temporary limitation on the AI-powered meeting summary generation feature due to exhausted AI service usage limits.

For the best evaluation experience, please do not upload or submit audio recordings to the AI summary generator during the live demo. While the application remains fully functional, summary generation may fall back to a predefined set of tasks instead of producing a new AI-generated analysis.

The remaining functionality—including authentication, role switching, RBAC, task management, employee workflows, dashboards, and demo-session isolation—can be explored normally.

---

## Introduction

<p align="left">
<b>AI Meeting Manager</b> is a full-stack employee management and meeting intelligence platform designed to convert meeting discussions into actionable work.

The platform combines <b>AI-powered meeting processing</b>, <b>automated task creation</b>, <b>role-based access control (RBAC)</b>, and <b>employee workflow management</b> into a single system. The primary focus of the implementation is the <b>backend architecture</b>, including REST APIs, authentication, authorization, database design, migrations, AI integrations, and secure data access.
</p>

---

## Abstract

<p align="left">
Traditional meeting management often leaves important decisions and action items scattered across conversations, notes, and messages. This makes it difficult to track responsibilities, deadlines, and task completion.

<b>AI Meeting Manager</b> addresses this problem by processing meeting recordings, generating transcripts, analyzing meeting content using AI, and converting identified action items into structured tasks assigned to appropriate employees.

The platform provides separate experiences for Managers, Coordinators, and Employees through a centralized <b>RBAC-based authorization system</b>. Managers can oversee teams and verify work, Coordinators can manage operational workflows, and Employees can access and complete their assigned tasks.

The system is built as a real full-stack application with a FastAPI backend, PostgreSQL database, JWT authentication, SQLAlchemy ORM, Alembic migrations, and AI integrations.
</p>

---

## Key Features

### AI-Powered Meeting Intelligence
- Meeting audio transcription using **Whisper**
- AI-assisted analysis of meeting discussions
- Extraction of actionable tasks from meeting content
- Automated conversion of meeting outcomes into structured tasks

### Task Management
- Create and assign tasks to employees
- Track task status and deadlines
- Task priority management
- Employee task completion workflow
- Manager task verification workflow

### Role-Based Access Control
The application provides different functionality based on user roles:

| Role | Main Responsibilities |
|---|---|
| **Manager** | Team oversight, task verification, employee management, dashboards |
| **Coordinator** | Meeting/task coordination and operational workflows |
| **Employee** | View assigned tasks, update task status, complete assigned work |

### Authentication & Authorization
- JWT-based authentication
- Secure password hashing
- Protected API endpoints
- Role-based authorization
- User account management

### Database & Backend
- PostgreSQL database
- SQLAlchemy ORM
- Alembic database migrations
- Structured REST API architecture
- Backend validation and error handling

### Demo Mode
- Recruiter-friendly **Try Demo** workflow
- No registration required
- Temporary authenticated demo sessions
- Manager, Coordinator, and Employee role exploration
- Session-level demo data isolation
- Real backend authorization and database interaction

---

## Technology Stack

| Technology | Purpose |
|---|---|
| **Python** | Backend development |
| **FastAPI** | REST API framework |
| **PostgreSQL** | Relational database |
| **SQLAlchemy** | ORM and database interaction |
| **Alembic** | Database migrations |
| **JWT** | Authentication |
| **RBAC** | Authorization and access control |
| **Whisper** | Meeting transcription |
| **OpenAI / LLM APIs** | Meeting analysis and task intelligence |
| **React** | Frontend application |
| **TypeScript** | Frontend development |
| **Vite** | Frontend build tooling |
| **Vercel** | Frontend deployment |
| **Render** | Backend deployment |
| **Neon** | Managed PostgreSQL hosting |
| **Git / GitHub** | Version control and source management |

---

## Installation and Usage

### Step 1: Clone the repository

```bash
git clone https://github.com/tarungopineni/ai-meeting-manager.git
cd ai-meeting-manager
```

### Step 2: Create and activate a virtual environment

For Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

For Linux/Mac:

```bash
python -m venv venv
source venv/bin/activate
```

### Step 3: Install backend dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create a `.env` file and configure the required backend variables, including the database connection, authentication secret, and AI service credentials.

Do not commit `.env` files or API keys to GitHub.

### Step 5: Run database migrations

```bash
alembic upgrade head
```

### Step 6: Start the backend

```bash
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8001
```

The backend API will be available at:

```text
http://127.0.0.1:8001
```

FastAPI's interactive Swagger documentation is available at:

```text
http://127.0.0.1:8001/docs
```

### Step 7: Run the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend will normally be available at:

```text
http://localhost:5173
```

---

## How It Works

1. **User Authentication** — Users authenticate through the FastAPI backend using JWT-based authentication.
2. **Role Identification** — The backend identifies the authenticated user's role and applies the appropriate authorization rules.
3. **Meeting Processing** — Meeting recordings can be processed to generate transcripts using Whisper.
4. **AI Analysis** — Meeting content is analyzed to identify important discussions, action items, and potential tasks.
5. **Task Generation** — Extracted action items can be converted into structured tasks.
6. **Task Assignment** — Tasks are assigned to the appropriate employees.
7. **Employee Workflow** — Employees can view and update their assigned tasks.
8. **Manager Verification** — Managers can review and verify completed tasks.
9. **Database Persistence** — Users, meetings, tasks, and related information are persisted in PostgreSQL.
10. **Access Control** — Backend authorization ensures users can only perform operations permitted by their role.

---

## Architecture

```text
                         React + TypeScript
                                |
                                v
                             Vercel
                                |
                           HTTPS / REST
                                |
                                v
                        FastAPI Backend
                                |
              +-----------------+------------------+
              |                 |                  |
              v                 v                  v
        JWT Authentication     RBAC          AI Integrations
              |                 |                  |
              |                 |          +-------+-------+
              |                 |          |               |
              |                 |       Whisper          LLM APIs
              |                 |          |               |
              +-----------------+----------+---------------+
                                |
                                v
                           SQLAlchemy
                                |
                                v
                           PostgreSQL
                                |
                                v
                              Neon
```

---

## Demo Mode

The application includes a dedicated **Demo Mode** designed for recruiters and evaluators.

### Demo Authentication

The demo can be started through:

```text
POST /auth/demo
```

The backend creates an authenticated temporary demo session so protected application functionality can be explored without registering a real account.

### Demo Role Switching

The initial demo experience starts with the Manager role:

```text
                    Demo Manager
                         |
             +-----------+-----------+
             |                       |
       Demo Coordinator        Demo Employee
```

The recruiter can switch between the three roles to understand how RBAC changes the application's available functionality.

### Demo Data Isolation

Demo records are associated with a specific demo session.

Backend data access follows an isolation rule equivalent to:

```text
is_demo == True
AND
demo_session_id == current_demo_session_id
```

This prevents one demo session from accessing another session's demo records.

The demo implementation was specifically tested against:

- Direct ID-based attacks
- Cross-session data leakage
- Unauthorized access to another demo session's records
- Access through manipulated record IDs
- Active demo-session deletion vulnerabilities

This means Demo Mode is not a frontend mock. It uses the application's real authentication, authorization, API, and database-access mechanisms while keeping demo data isolated.

---

## Preview

Screenshots and additional visuals of the application can be added here.

```text
Add project screenshots here:
- Login / Try Demo
- Manager Dashboard
- Coordinator Dashboard
- Employee Dashboard
- Meetings
- Task Management
- Verification Queue
- Employee Management
```

---

## Future Improvements

The current release is the first version of the platform. Future development is planned around expanding its meeting intelligence and workflow capabilities.

Potential improvements include:

1. More advanced meeting intelligence and contextual analysis.
2. Improved task-management workflows and automation.
3. More sophisticated task prioritization and dependency handling.
4. Enhanced meeting summaries and action-item extraction.
5. Improved analytics and employee performance insights.
6. A richer and more polished user experience.
7. Additional AI-powered productivity features.
8. More advanced notification and collaboration workflows.

---

## Project Focus

A major focus of this project was building a reliable **backend architecture** rather than only creating a visual frontend.

The backend implementation covers:

- REST API development with FastAPI
- PostgreSQL database design
- SQLAlchemy ORM
- Alembic migrations
- JWT authentication
- RBAC authorization
- Secure API access
- AI/LLM integration
- Whisper integration
- Automated meeting-to-task workflows
- Demo-session isolation
- Production deployment

The project demonstrates the complete flow from **AI-powered meeting processing to structured employee task management** in a deployable full-stack application.

### Startup and database provisioning

#### Dependency modes

The default API deployment installs only core dependencies:

```bash
python -m pip install -r requirements.txt
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

Meeting uploads that omit the multipart field `use_ai` keep using the existing
fixture. Demo uploads also retain their fixture flow. A real coordinator can
request live transcription and summarization by including `use_ai=true`.
Live requests return an error if dependencies or configuration are missing.
They never fall back to fixture data. Demo sessions cannot request live AI.

For live processing on Linux, use CPython 3.11 on x86-64 with glibc 2.28 or
newer. Install Linux FFmpeg and ensure `ffmpeg -version` works on PATH. Then
install the complete dependency set in an isolated environment:

```bash
python -m pip install -r requirements-ai.txt
python -m pip check
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

Configure `OPENROUTER_API_KEY` for summaries. The first transcription needs
access to download the Whisper checkpoint unless it is already cached. The
existing medium and small models require more memory than Render Free offers.
Use the live mode on a machine sized for those models.

The default Docker build and the optional AI build are:

```bash
docker build -t meeting-manager-core .
docker build --platform linux/amd64 --target ai -t meeting-manager-ai .
```

The AI target installs Linux FFmpeg. Render Native Python should use
`python -m pip install -r requirements.txt` as its build command and
`uvicorn backend.main:app --host 0.0.0.0 --port $PORT` as its start command.
For Render Docker use the root Dockerfile, root build context, and default
target and command. The default Dockerfile binds port 8000. Keep the existing
database and JWT environment settings and Vercel API URL.

To roll back, redeploy the preceding revision and restore the prior build or
start command if changed in the dashboard. The split has no database migration
and does not require rolling back database data.

For tests, install `requirements-test.txt` into a separate environment and
run `python -m pytest backend/tests` with a disposable SQLite POSTGRES_URL
and test SECRET_KEY. The demo tests use a relative test_demo.db; launch tests
from a temporary directory with the repository on PYTHONPATH and pass the
absolute test path to pytest if preserving a local test_demo.db.

The API exposes public GET /health for process liveness and GET /ready for a
database round trip. With the default AUTO_CREATE_SCHEMA=true, the startup
lifespan creates missing tables and logs how long that check takes. API import
does not connect to the database or load the transcription and summary SDKs.

For an existing, verified deployment, set AUTO_CREATE_SCHEMA=false to avoid
checking the schema on every process start. Verify the tables and columns
against backend/models.py, including both task verification flags and the
demo isolation columns, before changing this setting. Re-enable the default
if you still rely on automatic table creation.

To bootstrap an empty database explicitly, configure POSTGRES_URL for that
database and run:

```bash
python -c "from backend.models import Base; from backend.database import engine; Base.metadata.create_all(bind=engine)"
```

The committed Alembic history assumes pre-existing tables. It cannot provision
an empty database. Run it only from a verified revision on an existing schema.
Do not stamp or upgrade an unversioned database without comparing its schema
against the revisions first.

For psycopg2, each process retains up to three pooled connections with up to
two additional concurrent connections, a ten-second checkout timeout, a
five-second connection timeout, and a pre-ping for reused connections. Keep
the total connection budget in mind when choosing a worker count.

Start the backend from the repository root with:

```bash
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

Keep the existing VITE_BACKEND_URL build setting on Vercel. The login page
requests /health in the background when opened. There is no periodic traffic.
