# Docker CLI and Container Lifecycle

> [!NOTE]
>
> **Section:** Docker - CLI and Container Lifecycle
>
> **Purpose:** Practise everyday Docker commands to build, pull, run, inspect, debug, stop and remove images and containers safely.

[← Back to Docker Repository](../README.md)

This chapter is the practical command reference. Run each command with a small disposable image before using it on an application or database.

## 1. Check Docker

```bash
docker version
docker info
docker context ls
```

If the client cannot reach the Engine, start Docker Desktop/Engine and confirm the active context.

## 2. Images

```bash
docker pull nginx:alpine             # Download an image
docker images                        # List local images
docker image inspect nginx:alpine    # Inspect image metadata
docker history nginx:alpine          # View image history/layers
docker build -t my-api:1.0 .         # Build an image
docker tag my-api:1.0 user/my-api:1.0
docker login
docker push user/my-api:1.0
docker rmi my-api:1.0                # Remove local image reference
```

## 3. Create and run containers

```bash
docker run --name web nginx:alpine
docker run -d --name web -p 8080:80 nginx:alpine
docker run --rm hello-world
docker run -it python:3.12-slim python
```

| Flag | Meaning |
|---|---|
| `-d` | Detached/background mode |
| `-it` | Interactive terminal |
| `--name` | Set a readable container name |
| `-p HOST:CONTAINER` | Publish a container port on the host |
| `-e KEY=value` | Set an environment variable |
| `--env-file .env` | Load runtime environment variables |
| `-v volume:/path` | Mount a volume or bind path |
| `--rm` | Remove the container automatically after it exits |
| `--network name` | Attach to a network |
| `--memory 512m` | Set a memory limit |
| `--cpus 1.5` | Limit CPU use |

## 4. List and manage containers

```bash
docker ps                    # Running containers
docker ps -a                 # Running and stopped containers
docker start web
docker stop web
docker restart web
docker pause web
docker unpause web
docker rm web                # Remove a stopped container
docker rm -f web             # Force-remove a running/stopped container
```

A container that exits is not automatically deleted unless it was started with `--rm`.

<figure>
  <img src="./container-lifecycle.svg" alt="Docker container lifecycle showing image to created, running, paused, stopped and removed states" width="100%">
  <figcaption>Stopping a container does not delete it. Removing a container deletes its writable layer; named volumes are managed separately.</figcaption>
</figure>

### Lifecycle states to remember

- `docker create`: creates the container but does not start its main process.
- `docker start`: starts a created or stopped container.
- `docker pause` / `docker unpause`: freeze and resume the container's processes.
- `docker stop`: asks the main process to stop (with a grace period, then a kill if needed).
- `docker rm`: removes a stopped container. `docker rm -f` can force-remove a running container.

**Shortcut:** `docker run IMAGE` creates a new container and starts it in one command. Use `docker start CONTAINER` when the container already exists (for example, after it was stopped).

## 5. Debug and inspect

```bash
docker logs web
docker logs -f --tail 100 web
docker exec -it web sh
docker inspect web
docker stats
docker top web
docker cp web:/etc/nginx/nginx.conf ./nginx.conf
```

- `logs`: stdout/stderr emitted by the container process.
- `exec`: run a command inside a running container.
- `inspect`: detailed configuration and state in JSON.
- `stats`: live CPU, memory, network and block I/O information.
- `cp`: copy files to/from a container.

## 6. Networks and volumes

```bash
docker network ls
docker network create app-net
docker network inspect app-net
docker network rm app-net

docker volume ls
docker volume create pg-data
docker volume inspect pg-data
docker volume rm pg-data
```

Do not remove an important volume just because you are cleaning up containers.

## 7. Disk cleanup (destructive commands)

```bash
docker system df
docker container prune
docker image prune
docker image prune -a
docker builder prune
docker volume prune
docker system prune
```

- `prune` removes unused resources.
- `docker image prune -a` can remove images not used by containers.
- `docker volume prune` can delete persistent application/database data from unused volumes.
- `docker system prune` removes several categories of unused resources.

Inspect what you are deleting before confirming. Never run broad prune commands against data you need.

## Quick self-check

1. Why does `docker ps` not show an exited container?
2. What is the difference between `docker stop` and `docker rm`?
3. When does `docker exec` work?
4. Which command shows container logs?
5. Which prune command can destroy persisted database data?

## References

- [Docker CLI reference](https://docs.docker.com/reference/cli/docker/)
- Codebasics - [Docker Cheat Sheet, page 1](../assets/docker-cheatsheet-codebasics.pdf)
- Apna College - [Docker Commands Cheat Sheet, pages 1-4](../assets/Docker-CheatSheet-ApnaCollege.pdf)
- Cloud X Berry - [Docker troubleshooting video](https://youtu.be/Xo6EKx78swI?si=2TpnLPFn6h4ViyNh)

---

**← Previous** [Dockerfile and Image Building](../04-dockerfile-and-image-building/README.md) | **Next →** [Volumes and Storage](../06-volumes-and-storage/README.md)
