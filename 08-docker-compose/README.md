# Docker Compose

> [!NOTE]
>
> **Section:** Docker - Docker Compose
>
> **Purpose:** Define an application and its database together in one YAML file, then start and stop the services with a few Compose commands.

[← Back to Docker Repository](../README.md)

## 1. What is Docker Compose?

Docker Compose is a tool for defining and running a multi-container application using a YAML file, usually named `compose.yaml`.

Instead of manually running a long command for every container, you describe the services, ports, environment variables, networks and volumes in one file.

A simple stack might contain an `api` service for FastAPI and a `db` service for PostgreSQL.

### What is a Compose project or stack?

When you run a Compose file, Compose groups the resources for that application into a **Compose project**. A project can include:

- Services, which run as containers.
- A default project network, allowing services to discover one another by service name.
- Named volumes declared in the YAML file.

Docker Desktop groups containers from the same Compose project in its Containers/Apps view. Beginner tutorials sometimes call this group the Compose stack.

> [!NOTE]
>
> In this repository, **Compose project** means an application described by `docker compose`. The separate command `docker stack deploy` belongs to Docker Swarm and is not needed here.

<figure><img src="./compose-stack-workflow.svg" alt="One Compose project with API and database services, an internal network and a persistent volume" width="100%"></figure>

## 2. A simple Compose file

```yaml
services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      DB_HOST: db
      DB_PORT: "5432"
    depends_on:
      - db

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: app_db
      POSTGRES_USER: app_user
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - postgres-data:/var/lib/postgresql/data

volumes:
  postgres-data:
```

### Understand the main keys

| Key | What it means |
|---|---|
| `services` | Lists the containers that make up the application. |
| `build: .` | Builds the API image using the Dockerfile in the current folder. |
| `image` | Selects an existing image, here PostgreSQL. |
| `ports` | Publishes a host port to a container port. |
| `environment` | Sets environment variables inside that service. |
| `depends_on` | Declares that one service should start before another. |
| `volumes` | Mounts persistent storage into a service. |

Compose creates a project network by default. The API can connect to the database using `db:5432` because `db` is the service name.

The database does not need a published host port for the API to reach it. Containers on the project network communicate using service names and container ports.

<figure><img src="../assets/diagrams/08-fastapi-postgres-compose.svg" alt="FastAPI and PostgreSQL in a Docker Compose project with internal networking and a named volume" width="100%"></figure>

## 3. Understand the network and volume

- The browser connects to the API at `localhost:8000` because the API port is published.
- The API connects to PostgreSQL at `db:5432` inside the Compose network.
- The database does not need a published host port for the API to reach it.
- The named volume `postgres-data` keeps PostgreSQL files when the database container is replaced.

For storage details, see [Chapter 06 - Docker Storage](../06-docker-storage/README.md). For the complete FastAPI project, see [Chapter 09](../09-dockerizing-python-fastapi_project/README.md).

## 4. A note about depends_on

`depends_on` controls the order in which Compose starts services. By itself, it does **not** guarantee that the database is ready to accept queries.

A database healthcheck can let Compose wait until the database reports healthy. The practical project in Chapter 09 demonstrates this. Even then, an application should handle a database that temporarily becomes unavailable.

## 5. Environment variables and .env

A local `.env` file can provide values used by Compose:

```dotenv
POSTGRES_PASSWORD=change_this_local_password
```

- Compose can read the file for variable substitution such as `${POSTGRES_PASSWORD}` in `compose.yaml`.
- A variable is passed into a container only when the Compose file references it under `environment` or uses `env_file`.
- Keep your real `.env` file out of Git. Do not commit real passwords or API keys.

## 6. Common Compose commands

Run these commands from the folder containing `compose.yaml`.

| Command | Explanation |
|---|---|
| `docker compose config` | Checks and displays the combined Compose configuration. |
| `docker compose up` | Creates and starts the services in the foreground. |
| `docker compose up -d` | Starts the services in the background. |
| `docker compose up -d --build` | Builds the services that have a `build` configuration, then starts the project in the background. |
| `docker compose up --build -d` | Builds images if needed, then starts services in the background. |
| `docker compose ps` | Shows the services and their current status. |
| `docker compose logs -f` | Follows logs from all services. |
| `docker compose logs -f api` | Follows logs only from the API service. |
| `docker compose exec api sh` | Opens a shell inside the running API service container. |
| `docker compose down` | Stops and removes the project's containers and network. Named volumes are kept by default. |
| `docker compose down -v` | Also removes the project's named volumes. This deletes stored database data. |

## Quick self-check

1. What problem does Compose solve?
2. What is a service in Compose?
3. Why does the API use `db` rather than `localhost`?
4. What does a named volume do?
5. What is the difference between `docker compose up` and `docker compose up -d`?
6. What does `docker compose down -v` delete?

## References

- [Docker Compose overview](https://docs.docker.com/compose/)
- [Compose getting started](https://docs.docker.com/compose/gettingstarted/)
- [Compose networking](https://docs.docker.com/compose/how-tos/networking/)
- [Compose environment variables](https://docs.docker.com/compose/how-tos/environment-variables/set-environment-variables/)
- Apna College - [Docker Tutorial for Beginners - Complete One Shot](https://youtu.be/exmSJpJvIPs)
- Ansh Lamba - [Docker Tutorial (Data Domain Edition)](https://youtu.be/nAHx_uSBfTg)

---

**← Previous** [Docker Networking](../07-docker-networking/README.md) | **Next →** [Dockerizing Python and FastAPI with PostgreSQL](../09-dockerizing-python-fastapi_project/README.md)
