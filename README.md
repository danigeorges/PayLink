# PayLink

PayLink is a FastAPI backend scaffold following a hexagonal modular-monolith structure. Its Python source, Alembic files, boundary check and tests are packaged in [backend-src.tar.xz](backend-src.tar.xz) so the Docker build and CI use the same source snapshot.

## Run with your existing PostgreSQL database

This Compose configuration starts **only the API container**. It does not create a second PostgreSQL server or a Docker database volume. The API connects to PostgreSQL already running on your host through `host.docker.internal`.

1. Install and start Docker Desktop.
2. Copy `.env.example` to `.env`.
3. Edit `DATABASE_URL` in `.env` with your existing PostgreSQL username, password and database name. URL-encode special characters in the password (for example, `@` becomes `%40`). Do not commit `.env`.
4. Make sure PostgreSQL accepts TCP connections from Docker Desktop. Depending on your PostgreSQL configuration, you may need to adjust `listen_addresses`, add a narrowly scoped rule in `pg_hba.conf` for the Docker Desktop network, and allow the connection through Windows Firewall. Do not expose PostgreSQL broadly to the public internet.
5. Start the backend:

   ```powershell
   docker compose up --build
   ```

6. Open the API docs at http://localhost:8000/docs. The readiness endpoint is http://localhost:8000/health/ready.

Useful commands:

```powershell
docker compose ps
docker compose logs -f api
docker compose down
```

`docker compose down` stops and removes the API container. There is no database container or Docker database volume in this configuration, so your existing PostgreSQL data is not removed.

## Existing database safety

`AUTO_CREATE_DATABASE_OBJECTS=false` is set in the example configuration and enforced by Compose. The app will not create schemas or tables automatically. The existing database must already contain the schemas and tables expected by this backend (`accounts`, `wallet`, `catalog`, `fees`, `payments`, `notifications`, `reconciliation`, and `shared`). Check compatibility before using payment endpoints. Do not run migrations against a database containing valuable data until you have reviewed and backed up the database and verified the migration plan.

## Local development without Docker

The backend source can be extracted and run directly with Python 3.12+:

```powershell
tar -xJf backend-src.tar.xz
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
```

Set `DATABASE_URL` in `.env` to your local PostgreSQL endpoint (typically `localhost` when running Python directly on Windows), then run:

```powershell
uvicorn paylink.main:app --reload
```

## CI checks

GitHub Actions extracts the same source bundle, installs the project and test extras, compiles the Python modules, checks module import boundaries, runs the automated tests and builds the Docker image.

## Important implementation scope

The local biller adapter is a mock, not a real ElectroCo, AquaCo or TopUpNet integration. Real provider contracts, fee formulas, durable RabbitMQ/outbox delivery, notification provider configuration, reconciliation file formats, authentication/authorization and load-test evidence still require specifications and implementation. This is a development backend, not a production-ready payment platform.
