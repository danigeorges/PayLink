
# PayLink

PayLink is a FastAPI backend scaffold following a hexagonal modular-monolith structure. Its Python source, Alembic files, boundary checks and tests are packaged in `backend-src.tar.xz`. Docker and GitHub Actions use the same source snapshot.

## Run with Docker Compose

The Compose configuration starts:
- **API:** FastAPI, available at `http://localhost:8000`.
- **Database:** PostgreSQL 17, available on port `5432`.

The PostgreSQL data is stored in the persistent Docker volume `paylink_postgres_data`.

1. Install and start Docker Desktop.
2. Copy `.env.example` to `.env`.
3. Set a secure local `POSTGRES_PASSWORD` in `.env`.
4. Start the services:

   ```powershell
   docker compose up --build -d
   ```

5. Check service status:

   ```powershell
   docker compose ps
   ```

6. Open the API documentation at `http://localhost:8000/docs`.
7. Check readiness at `http://localhost:8000/health/ready`.

Useful commands:

```powershell
docker compose logs -f api
docker compose logs -f db
docker compose down
```

`docker compose down` stops and removes containers but preserves the database volume. **Do not use `docker compose down -v` unless you intentionally want to delete the database data.**

## Database configuration

The API connects to PostgreSQL using the Compose service hostname `db`.

`AUTO_CREATE_DATABASE_OBJECTS=false` prevents automatic schema creation on application startup. The database must have the schemas and tables expected by the backend before using endpoints that depend on them.

Review and back up important data before running migrations. Do not run migrations against a database containing valuable data without reviewing the migration plan.

## Local development without Docker

The backend source can be extracted and run directly with Python 3.12+:

```powershell
tar -xJf backend-src.tar.xz
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
```

When running Python directly on Windows, set `DATABASE_URL` to your local PostgreSQL endpoint (typically `localhost` rather than `db`), then run:

```powershell
uvicorn paylink.main:app --reload
```

## CI checks

GitHub Actions extracts the source bundle, installs the project and test extras, compiles Python modules, checks module import boundaries, runs automated tests and builds the Docker image.

## Implementation scope

The local biller adapter is a mock, not a real ElectroCo, AquaCo or TopUpNet integration. Real provider contracts, durable RabbitMQ/outbox delivery, notification provider configuration, reconciliation file formats, authentication/authorization and load-test evidence still require specifications and implementation.

This is a development backend, not a production-ready payment platform.
