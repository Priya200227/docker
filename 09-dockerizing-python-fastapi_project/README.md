# Dockerizing Python and FastAPI with PostgreSQL

> [!NOTE]
>
> **Section:** Docker - Python and FastAPI Project
>
> **Purpose:** Apply Dockerfiles, Compose, internal service networking, PostgreSQL healthchecks, environment configuration and persistent database volumes in a practical API stack.

[← Back to Docker Repository](../README.md)

This chapter combines the fundamentals: Dockerfile, image building, non-root runtime, Compose services, internal networking, environment variables, healthchecks and a named database volume.

## 1. Target architecture

<figure>
  <img src="../assets/diagrams/08-fastapi-postgres-compose.svg" alt="FastAPI and PostgreSQL containers connected through Docker Compose" width="100%">
  <figcaption>The browser reaches FastAPI through a published port. FastAPI reaches PostgreSQL over the private Compose network. PostgreSQL data lives in a named volume.</figcaption>
</figure>

The important addresses are different:

- Browser → `http://localhost:8000`.
- FastAPI container → `db:5432`.
- `db` is the Compose service name.
- PostgreSQL's port is not published to the host in this example.

## 2. Project structure

```text
09-dockerizing-python-fastapi_project/
├── app/
│   └── main.py
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .dockerignore
├── .env.example
└── README.md
```

## 3. Application: app/main.py

The minimal API has one process-health endpoint and one database-connectivity endpoint.

```python
import os

import psycopg
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Dockerized FastAPI Demo")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/db-health")
def database_health():
    try:
        with psycopg.connect(
            host=os.environ.get("DB_HOST", "db"),
            port=int(os.environ.get("DB_PORT", "5432")),
            dbname=os.environ["DB_NAME"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            connect_timeout=3,
        ) as connection:
            connection.execute("SELECT 1")

        return {"database": "connected"}
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="Database is unavailable",
        ) from exc
```

For a real project, avoid exposing detailed internal database errors to clients. Log diagnostic information server-side without logging passwords.

## 4. Dependencies: requirements.txt

```text
fastapi
uvicorn[standard]
psycopg[binary]
```

For a reproducible application, pin and lock dependency versions using your chosen Python dependency workflow.

## 5. Dockerfile

```dockerfile
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

RUN groupadd --system app \
    && useradd --system --gid app --home-dir /app --create-home app

COPY --chown=app:app app ./app

USER app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Why these instructions matter:

- Dependencies are copied/installed before application code to improve build-cache reuse.
- The app runs as a non-root user.
- Exec-form `CMD` starts Uvicorn directly.
- Uvicorn binds to `0.0.0.0` so the published port can reach it.
- `EXPOSE` documents the application port; Compose `ports` publishes it.

## 6. Compose file: compose.yaml

```yaml
services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      DB_HOST: db
      DB_PORT: "5432"
      DB_NAME: ${POSTGRES_DB:?Set POSTGRES_DB in .env}
      DB_USER: ${POSTGRES_USER:?Set POSTGRES_USER in .env}
      DB_PASSWORD: ${POSTGRES_PASSWORD:?Set POSTGRES_PASSWORD in .env}
    depends_on:
      db:
        condition: service_healthy
    healthcheck:
      test:
        - CMD
        - python
        - -c
        - "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/db-health', timeout=2)"
      interval: 15s
      timeout: 3s
      retries: 3
      start_period: 10s

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: ${POSTGRES_DB:?Set POSTGRES_DB in .env}
      POSTGRES_USER: ${POSTGRES_USER:?Set POSTGRES_USER in .env}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?Set POSTGRES_PASSWORD in .env}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test:
        - CMD-SHELL
        - pg_isready -U "$$POSTGRES_USER" -d "$$POSTGRES_DB"
      interval: 5s
      timeout: 3s
      retries: 10
      start_period: 10s

volumes:
  postgres_data:
```

## **Why does the API use `db` instead of `localhost`?** 
Compose registers services in its project network using their service names. `localhost` inside the API container refers to the API container itself.

## **Why does the database have a healthcheck?** 
`depends_on` with `service_healthy` lets Compose wait for PostgreSQL to pass its readiness check before creating the API service. The API healthcheck calls `/db-health`, so it tests both the API process and its PostgreSQL connectivity. `/health` is a lightweight process-only endpoint. The API should still tolerate connection loss and retry as appropriate.

## 7. Local environment template: .env.example

```dotenv
POSTGRES_DB=app_db
POSTGRES_USER=app_user
POSTGRES_PASSWORD=change_this_local_password
```

Create a local `.env` file:

```bash
cp .env.example .env
```

This copies the example environment file to your local `.env` file. Put your local development values there. Keep the real `.env` file out of Git.

Do not commit the real `.env` file. The password above is a local learning placeholder, not a production credential. For production, use a proper secret-management mechanism.

## 8. .dockerignore

```text
.git
.venv
venv
__pycache__
.pytest_cache
.mypy_cache
.env
.env.*
!.env.example
*.pyc
dist
build
```

The `.dockerignore` file controls the build context. It is different from `.gitignore`.

## 9. Run the application

From this chapter folder:

```bash
cp .env.example .env
docker compose config
docker compose up --build -d
docker compose ps
```

What each command does:

- `cp .env.example .env` creates your local environment file from the example.
- `docker compose config` checks the Compose YAML and displays the resolved configuration.
- `docker compose up --build -d` builds the API image if needed, creates the services and starts them in the background.
- `docker compose ps` shows the status of the API and database services.

Test from the host:

```bash
curl http://localhost:8000/health
curl http://localhost:8000/db-health
```

`curl` sends an HTTP request to the given URL. The first request checks the API process. The second checks whether the API can connect to PostgreSQL.

Follow logs:

```bash
docker compose logs -f api
docker compose logs -f db
```

`docker compose logs -f api` follows new output from the API service. `docker compose logs -f db` follows output from the database service. Press Ctrl+C to stop following the logs; this does not stop the containers.

Stop the application:

```bash
docker compose down
```

This stops and removes the project's containers and network. The named database volume remains, so the database files are kept.

The named volume remains. To delete the database data as well:

```bash
docker compose down -v
```

The `-v` flag also removes the project's named volume. This deletes the local PostgreSQL data; use it only when you intentionally want to reset the database.

**Warning:** `down -v` deletes the named database volume. Use it only when you intentionally want to discard the local database contents.

## 10. What you should be able to explain

- How Dockerfile becomes an API image.
- Why FastAPI runs in one container and PostgreSQL in another.
- Why the browser needs a published API port but the database does not.
- How Compose DNS lets the API connect to `db:5432`.
- Why PostgreSQL stores data in a named volume.
- Why the API listens on `0.0.0.0`.
- Why container startup and database readiness are different.
- Why `.env` must not be committed or copied into the image.

## References

- [Docker Compose](https://docs.docker.com/compose/)
- [Compose networking](https://docs.docker.com/compose/how-tos/networking/)
- [PostgreSQL official image](https://hub.docker.com/_/postgres)
- [FastAPI in Containers](https://fastapi.tiangolo.com/deployment/docker/)
- [Dockerfile best practices](https://docs.docker.com/build/building/best-practices/)
- Codebasics - [Dockerizing a Python/RAG application](../assets/docker-cheatsheet-codebasics.pdf)
- Ansh Lamba - [Dockerizing Python apps and Compose project](https://youtu.be/nAHx_uSBfTg?si=XXBfZ2xVt3oazKHa)

---

**← Previous** [Docker Compose](../08-docker-compose/README.md) | **Next →** [Docker Security and Best Practices](../10-security-and-best-practices/README.md)
