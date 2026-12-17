# VaultSight

**Automated Insider Threat Detection and Behavioral Risk Analytics System**

VaultSight is a full-stack security analytics platform designed to monitor, analyze, and surface potentially suspicious employee activity within simulated financial institution environments.

---

## Table of Contents

1. [Problem Statement](#problem-statement)
2. [Project Objectives](#project-objectives)
3. [Key Features](#key-features)
4. [Technology Stack](#technology-stack)
5. [High-Level System Architecture](#high-level-system-architecture)
6. [Current Project Structure](#current-project-structure)
7. [Prerequisites](#prerequisites)
8. [Local Installation and Setup (Windows PowerShell)](#local-installation-and-setup-windows-powershell)
9. [Running the Application](#running-the-application)
10. [API Endpoints Currently Available](#api-endpoints-currently-available)
11. [Testing Instructions](#testing-instructions)
12. [Project Roadmap](#project-roadmap)
13. [Team Contributions](#team-contributions)
14. [Academic Disclaimer](#academic-disclaimer)

---

## Problem Statement

Financial institutions handle highly sensitive customer records, transaction systems, and internal tooling where authorized insiders already hold legitimate access. Traditional perimeter defenses and static threshold checks often miss subtle behavioral shifts—such as unusual off-hours access, abnormal data export volumes, or privilege misuse—until significant damage has occurred.

VaultSight addresses this gap by combining synthetic activity simulation, behavioral baseline profiling, machine learning anomaly detection, and rule-based risk evaluation into an analyst-ready investigation workflow.

---

## Project Objectives

- Simulate realistic employee activity logs in a financial institution setting without relying on real customer or banking data.
- Build a modular FastAPI and PostgreSQL backend capable of ingesting activity events, running detection pipelines, and serving structured risk telemetry.
- Combine unsupervised anomaly detection (Isolation Forest) with transparent rule-based indicators to compute prioritized risk scores.
- Provide a responsive React and Tailwind CSS analyst dashboard for monitoring system health, reviewing explainable alerts, and managing investigations.
- Maintain reproducible local development and database infrastructure using Docker Compose.

---

## Key Features

### Implemented (Current Baseline)

- **FastAPI Backend Service**: Core API server with configured CORS support for local Vite origins (`http://localhost:5173` and `http://127.0.0.1:5173`).
- **System Health Endpoints**: Service and database readiness checks via `GET /`, `GET /health`, and `GET /health/database`.
- **PostgreSQL 17 Integration**: SQLAlchemy engine and session management connected to a containerized `postgres:17-alpine` instance via `psycopg`.
- **React + Vite Dashboard**: Dark-themed operational status dashboard (`Dashboard.jsx`) styled with Tailwind CSS v4.
- **Resilient Axios Integration**: Dedicated health service (`healthService.js`) using `VITE_API_BASE_URL`, 5-second request timeouts, and independent per-service error handling.

### Planned (Upcoming Milestones)

- **Employee & Activity Management**: Domain models, migrations, and APIs for employees, roles, and activity logs.
- **Behavioral Profiling**: Per-user historical baselines across login times, file/data access, and operational patterns.
- **Isolation Forest Anomaly Detection**: Unsupervised outlier scoring built with Scikit-learn, Pandas, and NumPy.
- **Rule-Based Detection**: Deterministic policy rules for high-risk actions (e.g., off-hours bulk exports, unauthorized access attempts).
- **Risk Scoring & Alert Prioritization**: Hybrid scoring engine producing explainable alerts ranked by severity.
- **Investigation Management**: Analyst triage workflow for reviewing alerts, recording notes, and updating case status.
- **Audit Logging**: Immutable tracking of analyst actions and system state changes.

---

## Technology Stack

| Layer | Technology | Status |
|---|---|---|
| Frontend | React, Vite, Tailwind CSS v4, Axios | Implemented |
| Backend | Python, FastAPI, SQLAlchemy, Pydantic Settings, Uvicorn | Implemented |
| Database | PostgreSQL 17 (`postgres:17-alpine`), `psycopg` | Implemented |
| Infrastructure | Docker, Docker Compose | Implemented |
| Machine Learning | Pandas, NumPy, Scikit-learn (Isolation Forest) | Planned |

---

## High-Level System Architecture

```text
+----------------------------------+
|   React + Vite Frontend          |
|   Tailwind CSS v4 | Axios        |
+----------------+-----------------+
                 | HTTP / JSON (CORS enabled)
                 v
+----------------------------------+
|   FastAPI Backend (Uvicorn)      |
|   - Health Routes (Implemented)  |
|   - API / Services / Security    |
|     (Scaffolded / Planned)       |
+--------+----------------+--------+
         |                |
         | SQLAlchemy     | Planned Integration
         v                v
+----------------+  +---------------------------+
| PostgreSQL 17  |  | ML & Simulation Modules   |
| (Docker)       |  | - ml-engine (Planned)     |
| Implemented    |  | - simulator (Planned)     |
+----------------+  +---------------------------+
```

---

## Current Project Structure

```text
VaultSight/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── __init__.py
│   │   ├── database/
│   │   │   ├── __init__.py
│   │   │   ├── config.py          # Pydantic settings loading DB env vars
│   │   │   └── connection.py      # SQLAlchemy engine, SessionLocal, get_db
│   │   ├── models/
│   │   │   └── __init__.py
│   │   ├── schemas/
│   │   │   └── __init__.py
│   │   ├── security/
│   │   │   └── __init__.py
│   │   ├── services/
│   │   │   └── __init__.py
│   │   ├── __init__.py
│   │   └── main.py                # FastAPI app, CORS, and health routes
│   └── requirements.txt           # Backend Python dependencies
├── database/
│   ├── migrations/                # Planned SQL/Alembic migrations
│   └── seeds/                     # Planned seed scripts
├── docs/                          # Project documentation directory
├── frontend/
│   ├── public/
│   │   ├── favicon.svg
│   │   └── icons.svg
│   ├── src/
│   │   ├── assets/
│   │   ├── components/            # Reusable UI components (planned)
│   │   ├── hooks/                 # Custom React hooks (planned)
│   │   ├── layouts/               # Page layouts (planned)
│   │   ├── pages/
│   │   │   └── Dashboard.jsx      # System health & status dashboard
│   │   ├── services/
│   │   │   └── healthService.js   # Axios client for /health and /health/database
│   │   ├── App.css
│   │   ├── App.jsx
│   │   ├── index.css              # Tailwind CSS v4 entry (@import "tailwindcss")
│   │   └── main.jsx
│   ├── eslint.config.js
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── ml-engine/
│   ├── data/
│   ├── evaluation/
│   ├── features/
│   ├── models/
│   ├── preprocessing/
│   └── train.py                   # Placeholder for model training pipeline
├── simulator/
│   ├── output/
│   └── scenarios/
├── docker-compose.yml             # PostgreSQL 17 container definition
└── README.md
```

> **Note:** Local environment files (`.env` at the project root and `frontend/.env`) are not committed to version control.

---

## Prerequisites

- **Operating System:** Windows 10 or Windows 11 (PowerShell)
- **Python:** 3.11 or higher
- **Node.js & npm:** Node.js 20+ (with npm)
- **Docker:** Docker Desktop for Windows (with Docker Compose v2)

---

## Local Installation and Setup (Windows PowerShell)

### 1. Open the Project Directory

```powershell
cd D:\VaultSight
```

### 2. Create Environment Files

Create a `.env` file in the project root (`D:\VaultSight\.env`) for PostgreSQL and backend configuration:

```env
POSTGRES_DB=<your_database_name>
POSTGRES_USER=<your_database_user>
POSTGRES_PASSWORD=<your_secure_password>
POSTGRES_PORT=5432
```

Create a `frontend/.env` file (`D:\VaultSight\frontend\.env`) for the Vite API base URL:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

### 3. Start the PostgreSQL Container

Make sure Docker Desktop is running, then start PostgreSQL from the project root:

```powershell
docker compose up -d
```

### 4. Set Up the Backend Python Environment

From `D:\VaultSight`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
```

### 5. Install Frontend Dependencies

```powershell
cd D:\VaultSight\frontend
npm install
```

---

## Running the Application

Open separate PowerShell terminals as needed.

### 1. Ensure PostgreSQL is Running

From `D:\VaultSight`:

```powershell
docker compose up -d
docker compose ps
```

Confirm that `vaultsight-postgres` shows a `healthy` status.

### 2. Start the FastAPI Backend

From `D:\VaultSight\backend` with the virtual environment activated:

```powershell
cd D:\VaultSight
.\.venv\Scripts\Activate.ps1
cd D:\VaultSight\backend
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

- API base URL: `http://127.0.0.1:8000`
- Interactive Swagger docs: `http://127.0.0.1:8000/docs`

### 3. Start the React Frontend

In a second PowerShell terminal:

```powershell
cd D:\VaultSight\frontend
npm run dev
```

- Frontend URL: `http://localhost:5173`

When both the backend and PostgreSQL are running, the VaultSight dashboard displays **All systems operational**, **Healthy** for the Backend API, and **Connected** for the PostgreSQL Database.

---

## API Endpoints Currently Available

| Method | Endpoint | Description | Sample Response |
|---|---|---|---|
| `GET` | `/` | Root service status | `{"message": "Welcome to VaultSight API", "status": "running"}` |
| `GET` | `/health` | Backend API liveness check | `{"status": "healthy"}` |
| `GET` | `/health/database` | Executes `SELECT 1` against PostgreSQL | `{"status": "healthy", "database": "connected"}` |

---

## Testing Instructions

### 1. Verify Backend & Database Endpoints (PowerShell)

With PostgreSQL and the FastAPI server running:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/health"
Invoke-RestMethod -Uri "http://127.0.0.1:8000/health/database"
```

### 2. Verify Frontend Linting & Production Build

From `D:\VaultSight\frontend`:

```powershell
npm run lint
npm run build
```

### 3. Manual End-to-End UI Check

1. Open `http://localhost:5173` with both backend and PostgreSQL running and verify both cards show green status (`Healthy` / `Connected`) and the header badge reads `All systems operational`.
2. Stop the backend server (or PostgreSQL container) and refresh the page to confirm failed calls resolve within 5 seconds to `Unavailable` (red indicator) with an error message and `System issue detected` in the header.

> Automated unit and integration test suites (`pytest` for backend/ML and component tests for the frontend) will be added alongside domain modules in upcoming phases.

---

## Project Roadmap

- **Phase 1 — Foundation & Connectivity (Completed):** Dockerized PostgreSQL 17 setup, FastAPI core app with health endpoints, and React + Tailwind CSS v4 health dashboard.
- **Phase 2 — Data Modeling & Simulation (Planned):** Database schema, migrations, employee/activity CRUD endpoints, and synthetic financial institution activity simulator.
- **Phase 3 — Behavioral Profiling & Detection Engine (Planned):** Feature engineering pipeline, Isolation Forest model training (`ml-engine`), and deterministic rule-based checks.
- **Phase 4 — Risk Scoring & Analyst Dashboard (Planned):** Combined risk scoring, explainable alert generation, alert prioritization, and investigation management views.
- **Phase 5 — Security, Auditability & Testing (Planned):** Role-based access, audit logging, and automated backend/frontend test suites.

---

## Team Contributions

| Role | Responsibilities |
|---|---|
| **Backend & Database Lead** | FastAPI architecture, SQLAlchemy integration, database schema design, migrations, and REST API endpoints |
| **Frontend & Visualization Lead** | React + Vite architecture, Tailwind CSS v4 UI, Axios service integration, and analyst investigation views |
| **Machine Learning & Analytics Lead** | Behavioral feature engineering, Isolation Forest anomaly detection, rule-based logic, and risk scoring |
| **Simulation, DevOps & QA Lead** | Synthetic activity scenario generation, Docker Compose environment, integration verification, and documentation |

---

## Academic Disclaimer

VaultSight is developed strictly for academic, research, and demonstration purposes. All employee records, behavioral profiles, and activity events used or generated by this system are entirely synthetic and modeled for simulated financial institution scenarios. The system does not access real banking or personal data, and any anomaly scores or alerts produced by the platform are analytical risk indicators only—they do not constitute proof of malicious intent or misconduct.
