# Docker CLI and Container Lifecycle

> [!NOTE]
>
> **Section:** Docker - CLI and Container Lifecycle
>
> **Purpose:** Learn the everyday Docker commands for checking Docker, running containers, viewing logs, opening a shell, stopping containers and removing them safely.

[← Back to Docker Repository](../README.md)

This is the main command reference. Other chapters explain commands related to their own topic.

## 1. Check Docker

```bash
docker version
docker info
```

- `docker version` shows the client and server versions.
- `docker info` shows details about the Docker Engine.

If the CLI cannot reach the daemon, make sure Docker Desktop or the Docker Engine service is running.

## 2. The most-used commands

| Command | What it does |
|---|---|
| `docker images` | Lists images stored locally. |
| `docker ps` | Lists containers that are currently running. |
| `docker ps -a` | Lists all containers, including stopped ones. |
| `docker logs NAME` | Shows output produced by a container. |
| `docker logs -f NAME` | Follows new log output as it appears. |
| `docker inspect NAME` | Shows detailed container configuration and state. |
| `docker exec -it NAME sh` | Opens a shell inside a running container. Use `sh` unless you know `bash` is installed. |
| `docker stop NAME` | Stops a running container gracefully. |
| `docker start NAME` | Starts an existing stopped container. |
| `docker restart NAME` | Stops and starts an existing container. |
| `docker rm NAME` | Removes a stopped container. |

Replace `NAME` with the actual container name or ID.

## 3. Run a container

```bash
docker run --name web nginx:alpine
docker run -d --name web -p 8080:80 nginx:alpine
docker run --rm hello-world
docker run -it python:3.12-slim python
```

| Example | Explanation |
|---|---|
| `docker run --name web nginx:alpine` | Creates and starts a container named `web` using the Nginx Alpine image. |
| `docker run -d --name web -p 8080:80 nginx:alpine` | Starts it in detached mode and maps host port `8080` to container port `80`. |
| `docker run --rm hello-world` | Runs the test image and automatically removes the container after it exits. |
| `docker run -it python:3.12-slim python` | Starts an interactive Python prompt. `-i` keeps input open and `-t` allocates a terminal. |

### Common flags

| Flag | Meaning |
|---|---|
| `-d` | Detached mode: run in the background. |
| `-dp` | Combined shorthand for `-d -p`: run in the background and publish a port. It is not a separate Docker feature. |
| `-it` | Interactive input plus a terminal. |
| `--name` | Assigns a readable container name. |
| `-p HOST:CONTAINER` | Publishes a container port on the host. |
| `--rm` | Automatically removes the container after it exits. |
| `-e KEY=value` | Sets an environment variable inside the container. |
| `--env-file .env` | Loads environment variables from a file. |

## 4. Container lifecycle

```bash
docker create --name demo nginx:alpine
docker start demo
docker stop demo
docker rm demo
```

| Command | Explanation |
|---|---|
| `docker create` | Creates a container but does not start its process. |
| `docker start` | Starts a container that already exists. |
| `docker stop` | Stops the running process; the container still exists. |
| `docker rm` | Deletes the stopped container and its writable layer. |

`docker run` is the shortcut that creates a new container and starts it in one command.

<figure><img src="./container-lifecycle.svg" alt="Simple container lifecycle: image, created, running, stopped and removed" width="100%"><figcaption>A stopped container still exists. Removing it deletes its writable layer. Images and named volumes are separate resources.</figcaption></figure>

## 5. Open a shell in a running container

```bash
docker exec -it web sh
```

`docker exec` runs another command inside an already running container. In this example, `sh` opens a shell. The container must be running for `exec` to work.

If the image includes Bash, you can use `bash` instead:

```bash
docker exec -it CONTAINER_NAME bash
```

Many small Alpine-based images do not include Bash, so start with `sh`. To leave the shell, type `exit` or press Ctrl+D. This exits the shell session; it does not normally stop the container.

To open a database client directly (when that client is installed in the container):

```bash
# MySQL
docker exec -it mysql-db mysql -u root -p

# PostgreSQL
docker exec -it postgres-db psql -U postgres
```

For a Compose service, use `docker compose exec SERVICE_NAME sh` from the folder containing `compose.yaml`.


## 6. Cleaning up unused resources: prune

Prune commands remove Docker objects that are not currently being used. They can free disk space, but they can also remove resources you may still want.

| Command | What it removes |
|---|---|
| `docker container prune` | All stopped containers. |
| `docker image prune` | Dangling images by default. |
| `docker image prune -a` | All images not referenced by any container, not just dangling images. |
| `docker network prune` | Custom networks not used by any container. |
| `docker volume prune` | Unused anonymous local volumes by default. |
| `docker volume prune -a` | All unused local volumes, including named volumes. |
| `docker system prune` | Stopped containers, unused networks, dangling images and unused build cache. |
| `docker system prune -a` | Also removes all unused images, not only dangling images. |

**Important volume warning:**

- `docker system prune` does not remove volumes by default.
- `docker system prune --volumes` also removes unused anonymous volumes; it does not remove named volumes.
- `docker volume prune -a` removes unused named as well as anonymous volumes.
- An unused volume may still contain data you care about.

Inspect first:

```bash
docker ps -a
docker images
docker network ls
docker volume ls
```

Prune commands normally ask for confirmation. Avoid adding `-f` / `--force` while learning because it skips the confirmation prompt.

## Quick self-check

1. What is the difference between `docker ps` and `docker ps -a`?
2. What does `-d` do?
3. Why does `docker exec` require a running container?
4. What is the difference between `docker stop` and `docker rm`?
5. What does `-p 8080:80` mean?

## References

- [Docker CLI reference](https://docs.docker.com/reference/cli/docker/)
- Apna College - [Docker Tutorial for Beginners - Complete One Shot](https://youtu.be/exmSJpJvIPs)
- Ansh Lamba - [Docker Tutorial (Data Domain Edition)](https://youtu.be/nAHx_uSBfTg)

---

**← Previous** [Dockerfile and Image Building](../04-dockerfile-and-image-building/README.md) | **Next →** [Docker Storage](../06-docker-storage/README.md)
