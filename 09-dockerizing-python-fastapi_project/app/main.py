import os

import psycopg
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Dockerized FastAPI Demo")


@app.get("/health")
def health() -> dict[str, str]:
    """Application process health only."""
    return {"status": "ok"}


@app.get("/db-health")
def database_health() -> dict[str, str]:
    """Check whether the API container can query PostgreSQL."""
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
        # Keep internal connection details out of the client response.
        raise HTTPException(
            status_code=503,
            detail="Database is unavailable",
        ) from exc
