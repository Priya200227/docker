# Docker Troubleshooting Basics

> [!NOTE]
>
> **Section:** Docker - Troubleshooting Basics
>
> **Purpose:** Find the likely cause of a failed build, stopped container, unreachable API or missing database connection using a small set of inspection commands.

[← Back to Docker Repository](../README.md)

Do not start by deleting images, containers or volumes. First identify what failed and inspect the relevant logs or status.

<figure><img src="../assets/diagrams/10-docker-troubleshooting-flow.svg" alt="Beginner Docker troubleshooting flow for build, container startup, networking and storage problems" width="100%"></figure>

## 1. Start with these commands

| Command | What it tells you |
|---|---|
| `docker ps -a` | Shows running and stopped containers. |
| `docker logs NAME` | Shows the output from a container's main process. |
| `docker inspect NAME` | Shows the container's configuration and state. |
| `docker exec -it NAME sh` | Opens a shell inside a running container so you can inspect it. |
| `docker compose ps` | Shows the status of services in a Compose project. |
| `docker compose logs -f` | Follows the output from Compose services. |

Replace `NAME` with the actual container name or ID.

## 2. Common problems

| Problem | First thing to check |
|---|---|
| Image build says file not found | Check the build context, the `COPY` path and `.dockerignore`. |
| Container exits immediately | Run `docker ps -a` and `docker logs NAME`. Check the Dockerfile `CMD`. |
| Browser cannot reach the API | Check the published port and confirm the app listens on `0.0.0.0`. |
| API cannot connect to PostgreSQL | Use the database service name and container port, for example `db:5432`, not `localhost`. |
| Database data appears missing | Check that a named volume is mounted and that it was not deleted. |
| Port is already in use | Choose a different host port, such as `8001:8000`. |

## 3. A simple debugging sequence

1. Check container status with `docker ps -a` or `docker compose ps`.
2. Read the relevant output with `docker logs` or `docker compose logs`.
3. Check the container configuration with `docker inspect`.
4. If the container is running, use `docker exec -it NAME sh` to inspect it.
5. Check the port, service name and volume configuration.

The goal is to identify the failing layer, not to repeatedly rebuild or delete everything.

## 4. Be careful with cleanup

Do not use broad cleanup commands while learning. Removing a container is different from removing its volume. A volume may contain database files that you still need.

In particular, `docker compose down -v` removes the project's named volumes as well as its containers and network. Only use it when you intentionally want to delete the stored data.

For lifecycle commands, see [Chapter 05](../05-docker-cli-and-container-lifecycle_commands/README.md). For storage, see [Chapter 06](../06-docker-storage/README.md).

## Quick self-check

1. Which command shows stopped containers?
2. Which command shows the container's output?
3. What should you check when a browser cannot reach the API?
4. Why should you avoid deleting volumes during initial troubleshooting?

## References

- [Docker CLI reference](https://docs.docker.com/reference/cli/docker/)
- [Docker Compose documentation](https://docs.docker.com/compose/)
- [Docker build context](https://docs.docker.com/build/concepts/context/)
- Cloud X Berry - [Docker tutorial and troubleshooting](https://youtu.be/Xo6EKx78swI)
- Apna College - [Docker Tutorial for Beginners - Complete One Shot](https://youtu.be/exmSJpJvIPs)

---

**← Previous** [Docker Security Basics](../10-security-and-best-practices/README.md)
