# Docker Troubleshooting and Command Cheatsheet

> [!NOTE]
>
> **Section:** Docker — Troubleshooting and Revision
>
> **Purpose:** Diagnose Docker build, container startup, application, network and storage failures using logs, inspection tools and a concise command reference.

[← Back to Docker Repository](../README.md)

## 1. Debug in stages

A Dockerized application has a sequence of stages:

1. Build context and Dockerfile.
2. Image build.
3. Container creation and startup.
4. Application process.
5. Container networking.
6. Persistent storage.
7. External dependencies.

Start by identifying the stage that failed. Do not randomly rebuild or delete resources before checking logs and state.

<figure>
  <img src="../assets/diagrams/10-docker-troubleshooting-flow.svg" alt="Docker troubleshooting decision flow from build to runtime, network and storage" width="100%">
</figure>

## 2. The five commands to reach for first

```bash
docker compose ps -a          # Are services running or exited?
docker compose logs -f        # What did the processes print?
docker inspect <container>    # How was the container configured?
docker stats                  # Is CPU or memory under pressure?
docker exec -it <container> sh # Inspect a running container
```

For Compose, use `docker compose logs -f api` to focus on one service.

## 3. Common problems and fixes

| Symptom | Likely area | First checks |
|---|---|---|
| Build says file not found | Build context / COPY path | Check build context, exact filename case, .dockerignore |
| Pull access denied | Image name or registry auth | Check namespace/tag; use `docker login` for private images |
| Container exits immediately | Main process/command | `docker ps -a`, `docker logs`, check CMD/ENTRYPOINT |
| Browser cannot reach API | Port publishing/listening | Check `-p`, Compose ports and bind to `0.0.0.0` |
| API cannot reach database | Container networking | Use service name and internal port, not localhost |
| API starts before DB is ready | Startup readiness | Add DB healthcheck and `depends_on: condition: service_healthy`; keep retry logic |
| Data disappeared | Storage mount/lifecycle | Check whether data was written to container layer or a named volume; inspect whether `down -v` ran |
| Address already in use | Host port conflict | Publish another host port, e.g. `8001:8000` |
| Build unexpectedly slow | Cache invalidation | Copy dependency files and install before copying frequently changed source |
| Process killed / exit 137 | Memory pressure | Check `docker stats`, host memory and configured limits |

## 4. Build errors

Show detailed build progress:

```bash
docker build --progress=plain -t my-api:debug .
```

Build up to a named multi-stage target:

```bash
docker build --target builder -t my-api:builder .
```

Check that every `COPY` source exists inside the build context and is not excluded by `.dockerignore`.

## 5. Container exited

```bash
docker ps -a
docker logs <container>
docker inspect <container>
```

A container runs while its main process is running. If the main process exits, the container stops. A Dockerfile command that starts a background daemon and immediately exits may cause the container to stop. Keep the intended application process in the foreground.

## 6. Compose problems

Validate the Compose model without starting containers:

```bash
docker compose config
```

Then inspect:

```bash
docker compose ps -a
docker compose logs --tail 100
docker compose config --services
docker compose exec api sh
```

YAML indentation and variable interpolation errors are common. Review the reported line and nearby lines.

## 7. Clean up carefully

```bash
docker container prune
docker image prune
docker builder prune
docker volume prune
docker system prune
```

Understand what each command removes before confirming. In particular, volume cleanup can destroy persistent database state. For a Compose project:

- `docker compose down`: removes project containers and network; named volumes are kept by default.
- `docker compose down -v`: also removes declared named and attached anonymous volumes for the project.

## 8. Daily command quick reference

| Task | Command |
|---|---|
| Build image | `docker build -t api:1.0 .` |
| Run container | `docker run -d --name api -p 8000:8000 api:1.0` |
| List running | `docker ps` |
| List all | `docker ps -a` |
| Logs | `docker logs -f api` |
| Shell | `docker exec -it api sh` |
| Inspect | `docker inspect api` |
| Resource use | `docker stats` |
| Stop | `docker stop api` |
| Remove | `docker rm api` |
| Compose up | `docker compose up --build -d` |
| Compose down | `docker compose down` |
| Compose status | `docker compose ps` |
| Compose logs | `docker compose logs -f` |
| Validate config | `docker compose config` |

## References

- [Docker CLI reference](https://docs.docker.com/reference/cli/docker/)
- [Docker build troubleshooting](https://docs.docker.com/build/)
- Cloud X Berry — [Docker Troubleshooting](https://youtu.be/Xo6EKx78swI)
- ByteMonk — [Docker in 2026: Dockerfile mistakes and build/runtime security](https://youtu.be/aaIw2cXRjEc?si=iVFgiyIZLtM7TfzS)
- Codebasics — [Docker Cheat Sheet, pages 1-3](../assets/docker-cheatsheet-codebasics.pdf)
- Apna College — [Docker Commands Cheat Sheet, pages 1-4](../assets/Docker-CheatSheet-ApnaCollege.pdf)

---

**← Previous** [Docker Security and Best Practices](../10-security-and-best-practices/README.md) | **Next →** End of the current Docker learning path
