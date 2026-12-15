
# Deployment Guide

## 1. Prerequisites

Make sure the following tools are installed:

- Docker Desktop
- Git

## 2. Environment Configuration

Create a `.env` file in the project root directory:

```env
PORT=3000
DB_HOST=db
DB_PORT=5432
DB_USER=appuser
DB_PASSWORD=MySecurePassword123
DB_NAME=appdb
```

Replace the sample password with a secure password for your local environment.

Do not commit the `.env` file to GitHub because it contains sensitive information.

## 3. Run the Application

Build and start the application and PostgreSQL database:

```bash
docker compose up --build -d
```

Check the running containers:

```bash
docker compose ps
```

## 4. Access the Application

- Application: http://localhost:3000
- Application Health Check: http://localhost:3000/healthz
- Database Connection Check: http://localhost:3000/db-check
- Retrieve Messages: http://localhost:3000/messages

## 5. Stop the Application

Stop and remove containers:

```bash
docker compose down
```

The PostgreSQL data volume is preserved when using this command.

**Warning:** Avoid `docker compose down -v` unless you intentionally want to delete the database volume and its data.

## 6. Database Persistence

The persistence test was successfully verified through the Flask application:

1. Created two messages using the POST /messages endpoint.
2. Executed `docker compose down` to remove the containers.
3. Restarted the application using `docker compose up -d`.
4. Retrieved the messages using the GET /messages endpoint.
5. Confirmed that both records were preserved with their original IDs and timestamps.

Result: Database records remained available after container recreation, confirming that the PostgreSQL named volume works correctly.

## 7. Health Checks

- `/healthz` checks whether the Flask application is responding.
- `/db-check` checks whether the application can connect to PostgreSQL.

The Docker health check uses `/healthz` to monitor application availability independently of temporary database connectivity problems.

## 8. Application Server

The application runs using Gunicorn with two workers:

```bash
gunicorn --bind 0.0.0.0:3000 --workers 2 app:app
```

Two workers provide a simple starting configuration for handling multiple requests.

## 9. Database Failure and Recovery Test

The following test was performed successfully:

1. Stopped the PostgreSQL container using `docker compose stop db`.
2. Accessed `/db-check` and confirmed that the application returned a database connection failure.
3. Started PostgreSQL again using `docker compose start db`.
4. Accessed `/db-check` again and confirmed that the database connection was restored successfully.
5. The Flask application was not restarted during this test.

Result: The application successfully recovered its database connection after PostgreSQL became available again.
