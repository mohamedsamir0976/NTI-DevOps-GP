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
## 9. Database Failure and Recovery Test

The following test was performed successfully:

1. Stopped the PostgreSQL container using `docker compose stop db`.
2. Accessed `/db-check` and confirmed that the application returned a database connection failure.
3. Started PostgreSQL again using `docker compose start db`.
4. Accessed `/db-check` again and confirmed that the database connection was restored successfully.
5. The Flask application was not restarted during this test.

Result: The application successfully recovered its database connection after PostgreSQL became available again.