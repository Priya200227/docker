# Docker Compose

> [!NOTE]
>
> **Section:** Docker - Docker Compose
>
> **Purpose:** Define and run multi-container applications using Compose services, networks, volumes, environment variables, healthchecks and dependency conditions.

[← Back to Docker Repository](../README.md)

## 1. What is Docker Compose?

Docker Compose is a tool for defining and running a multi-container application from a YAML file, commonly named `compose.yaml` (yet another markup language)

Instead of running several long `docker run` commands manually, define the application services, networks, volumes, environment and startup relationships once.

Typical stack:

- `api`: FastAPI application.
- `db`: PostgreSQL database.
- `cache`: Redis cache.

<figure>
  <img src="../assets/diagrams/07-docker-compose-architecture.svg" alt="Docker Compose services with shared network, service name DNS and volumes" width="100%">
</figure>

## 2. Core Compose vocabulary

| Key | Meaning |
|---|---|
| `services` | Containers that make up the application |
| `image` | Image to run |
| `build` | Build an image from a Dockerfile/context |
| `ports` | Publish host-to-container ports |
| `environment` | Set environment variables in the container |
| `env_file` | Load variables from a file into a container |
| `volumes` | Mount named volumes or host paths |
| `networks` | Define networks for service communication |
| `depends_on` | Declare startup/shutdown dependency ordering |
| `healthcheck` | Define a health probe for a service |
| `restart` | Configure restart policy |

## 3. Example: API + Redis

```yaml
services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      REDIS_HOST: redis
      REDIS_PORT: "6379"
    depends_on:
      redis:
        condition: service_healthy

  redis:
    image: redis:7-alpine
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 10
    volumes:
      - redis-data:/data

volumes:
  redis-data:
```

Key observations:

- Compose creates a default project network automatically.
- The API connects to Redis using `redis:6379`, not `localhost:6379`.
- Redis data is mounted to a named volume.
- No host port is published for Redis because the browser does not need direct access to it.
- The healthcheck tests that Redis responds to a ping.

<figure>
  <img src="./docker-compose-app-db-cache-architecture.svg" alt="Docker Compose architecture with application, MySQL database and Redis cache services on a shared network, with a named database volume" width="100%">
  <figcaption>Compose defines the services together. The application reaches the database and cache by service name; the database stores files in a named volume.</figcaption>
</figure>

#### **Read the architecture:**

- The host publishes only the application port for browser/client access.
- The application container connects to the database at `db:3306` and Redis at `redis:6379`.
- The named volume is mounted into the database service, not into the application.
- The application should declare `depends_on` for the services it actually needs. Use healthchecks when it must wait for readiness.

## 4. depends_on does not always mean ready

A simple dependency:

```yaml
depends_on:
  - db
```

controls start order, but it does not wait until the database is ready to accept queries.

Use a healthcheck and a readiness condition when the dependent service requires the dependency to be healthy:

```yaml
depends_on:
  db:
    condition: service_healthy
```

This works only when the database service defines a meaningful `healthcheck`.

Even with healthchecks, applications should handle transient failures and reconnect/retry safely. Healthchecks are not a replacement for resilient application logic.

## 5. Environment variables and .env

Use a local `.env` file for development values and keep it out of Git:

```text
REDIS_HOST=redis
POSTGRES_USER=app_user
POSTGRES_PASSWORD=local_dev_password
POSTGRES_DB=app_db
```

Copy the committed template:

```bash
cp .env.example .env
```

Compose can use `.env` values for variable interpolation:

```yaml
environment:
  POSTGRES_USER: ${POSTGRES_USER}
  POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
  POSTGRES_DB: ${POSTGRES_DB}
```

To load a file directly into a container, use `env_file:`. These are related but distinct mechanisms: Compose interpolation values are not automatically injected into a container unless they are referenced or configured.

Do not commit real secrets. For sensitive production values, use a secret-management mechanism rather than treating a plaintext local `.env` file as a production secret store.

## 6. Common Compose commands

```bash
docker compose config             # Validate/render merged config
docker compose up                 # Start services in foreground
docker compose up -d              # Start in background
docker compose up --build -d      # Build images and start
docker compose ps                 # Service status
docker compose logs -f            # Follow logs for all services
docker compose logs -f api        # Follow one service
docker compose exec api sh        # Shell in running service
docker compose restart api        # Restart one service
docker compose down               # Remove containers and networks
docker compose down -v            # Also delete named volumes (destructive)
```

## 7. Compose networking

Services on the default Compose network can reach each other by service name. Use the destination service's **container port**, not its published host port.

Example:

- Browser → `localhost:8000` (host port published for API).
- API container → `db:5432` (internal service-to-service address).
- API container → `redis:6379` (internal service-to-service address).

## 8. When to use multiple Compose files

For a learning project, one `compose.yaml` is enough. Later, you may use an override file for development-only configuration or a separate file for optional services.

Avoid adding file complexity before you understand the single-file service/network/volume model.

## Quick self-check

1. What problem does Compose solve?
2. What does Compose create by default for a project?
3. Why should the API use `db` rather than `localhost`?
4. What is the difference between `environment` and `env_file`?
5. Why does `depends_on` need a healthcheck for readiness?
6. What data does `docker compose down -v` remove?

## References

- [Docker Compose overview](https://docs.docker.com/compose/)
- [Compose getting started](https://docs.docker.com/compose/gettingstarted/)
- [Compose networking](https://docs.docker.com/compose/how-tos/networking/)
- [Control startup order](https://docs.docker.com/compose/how-tos/startup-order/)
- [Set environment variables](https://docs.docker.com/compose/how-tos/environment-variables/set-environment-variables/)
- Codebasics - [Docker Tutorial, Compose chapter and cheatsheet page 3](docker-cheatsheet-codebasics.pdf)
- Ansh Lamba - [Docker Tutorial, Compose project](https://youtu.be/nAHx_uSBfTg?si=XXBfZ2xVt3oazKHa)

---

**← Previous** [Docker Networking](../07-docker-networking/README.md) | **Next →** [Dockerizing Python and FastAPI with PostgreSQL](../09-dockerizing-python-fastapi_project/README.md)
