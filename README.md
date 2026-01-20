# Job Service API

FastAPI service for managing job postings with PostgreSQL database support.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Local Setup](#local-setup)
- [Environment Variables](#environment-variables)
- [Running Locally](#running-locally)
- [Docker Setup](#docker-setup)
- [API Endpoints](#api-endpoints)

##  Prerequisites

- Python 3.10+
- PostgreSQL (for production) or SQLite (for development)
- pip
- Docker (optional, for containerized deployment)

##  Local Setup

### 1. Clone the repository

```bash
cd job-service
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

##  Environment Variables

Create a `.env` file in the root directory with the following variables:

### For PostgreSQL:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/database_name
```

**Example:**
```env
DATABASE_URL=postgresql://job_user:job_pass@localhost:5432/jobdb
```

### For SQLite (Development):

```env
DATABASE_URL=sqlite:///./jobs.db
```

### Database URL Format:

- **PostgreSQL:** `postgresql://[user]:[password]@[host]:[port]/[database]`
- **SQLite:** `sqlite:///./[filename].db`

##  Running Locally

### 1. Set up your database

**For PostgreSQL:**
- Make sure PostgreSQL is running
- Create the database:
  ```bash
  createdb jobdb
  ```
- Or use psql:
  ```sql
  CREATE DATABASE jobdb;
  CREATE USER job_user WITH PASSWORD 'job_pass';
  GRANT ALL PRIVILEGES ON DATABASE jobdb TO job_user;
  ```

**For SQLite:**
- No setup needed, the database file will be created automatically

### 2. Create `.env` file

Create a `.env` file in the root directory:

```bash
echo "DATABASE_URL=postgresql://job_user:job_pass@localhost:5432/jobdb" > .env
```

Or for SQLite:
```bash
echo "DATABASE_URL=sqlite:///./jobs.db" > .env
```

### 3. Run the application

```bash
uvicorn app.main:app --reload --port 8001
```

The API will be available at: `http://127.0.0.1:8001`

### 4. Access API Documentation

- Swagger UI: `http://127.0.0.1:8001/docs`
- ReDoc: `http://127.0.0.1:8001/redoc`

##  Docker Setup

### 1. Build the Docker image

```bash
docker build -t job-service .
```

### 2. Run with environment variables from `.env` file

```bash
docker run --env-file .env -p 8001:8001 job-service
```

### 3. Or run with inline environment variables

```bash
docker run -e DATABASE_URL="postgresql://job_user:job_pass@host.docker.internal:5432/jobdb" -p 8001:8001 job-service
```

**Note:** If your PostgreSQL is running on the host machine, use `host.docker.internal` instead of `localhost` to connect from inside the container.



##  API Endpoints

### Create a Job

```bash
POST /jobs
Content-Type: application/json

{
  "title": "Software Engineer",
  "description": "We are looking for a skilled software engineer...",
  "requiredSkills": ["Python", "FastAPI", "PostgreSQL"]
}
```

### Get All Jobs

```bash
GET /jobs
```

### Get Job by ID

```bash
GET /jobs/{job_id}
```

##  Database Schema

The `jobs` table has the following structure:

- `id` (Integer, Primary Key)
- `title` (String, Required)
- `description` (String)
- `required_skills` (String, comma-separated)

##  Troubleshooting

### Connection Error to PostgreSQL

- Verify PostgreSQL is running: `sudo systemctl status postgresql`
- Check credentials in `.env` file
- Ensure database exists: `psql -l`
- For Docker, use `host.docker.internal` instead of `localhost`

### Module Not Found Errors

- Make sure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

### Port Already in Use

- Change the port: `uvicorn app.main:app --reload --port 8002`
- Or stop the process using port 8001

##  License

This project is part of a SOA (Service-Oriented Architecture) assignment.
