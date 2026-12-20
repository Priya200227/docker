# Volumes and Storage

> [!NOTE]
>
> **Section:** Docker - Volumes and Storage
>
> **Purpose:** Understand the container writable layer, named volumes, bind mounts and tmpfs, and choose the right storage for persistent or temporary data.

[← Back to Docker Repository](../README.md)

## 1. Why storage needs special attention

A container has a writable layer on top of the read-only image layers. Files written only to that writable layer belong to the container and disappear when the container is removed.

That is unsuitable for data that must survive container replacement, such as:

- PostgreSQL/MySQL database files.
- User uploads.
- Application state that must persist.
- Files shared between a host development folder and a container.

Docker provides different mount types so data can exist outside the container's writable layer.

<figure>
  <img src="../assets/diagrams/05-container-storage-options.svg" alt="Docker named volume, bind mount and tmpfs storage comparison" width="100%">
  <figcaption>Choose storage based on whether data must persist and who manages the files.</figcaption>
</figure>

## 2. Storage options

| Type | Managed by | Persists after container removal? | Typical use |
|---|---|---:|---|
| Container writable layer | Container | No | Temporary runtime changes |
| Named volume | Docker | Yes | Database files, durable application state |
| Anonymous volume | Docker | Yes until removed/pruned | Container-specific persistent mount |
| Bind mount | Host filesystem path | Yes, on host | Live source-code editing, sharing files |
| tmpfs | Host memory | No | Temporary sensitive/scratch data |

### Named volume

Docker manages the volume's storage location. The application sees it as a directory inside the container.

```bash
docker volume create pg-data

docker run -d \
  --name postgres-demo \
  -e POSTGRES_PASSWORD=localpass \
  -v pg-data:/var/lib/postgresql/data \
  postgres:16-alpine
```

Removing the container does not remove the named volume:

```bash
docker rm -f postgres-demo
docker volume ls
```

The data remains in `pg-data` until the volume itself is deleted.

### Bind mount

A bind mount maps an explicit host path into the container.

```bash
docker run --rm -it \
  --mount type=bind,source="$PWD",target=/workspace \
  python:3.12-slim sh
```

Use it for local development when you want edits on the host to be visible inside the container.

Be careful: a container process with write permission can modify the mounted host files.

### tmpfs mount

A tmpfs mount stores temporary files in memory and does not persist them to disk.

```bash
docker run --rm \
  --tmpfs /tmp:rw,noexec,nosuid,size=64m \
  nginx:alpine
```

Use only when losing the contents after container stop/restart is acceptable.

## 3. Inspect and manage volumes

```bash
docker volume ls
docker volume create app-data
docker volume inspect app-data
docker volume rm app-data
docker volume prune
```

`docker volume prune` is destructive: inspect unused volumes before removing them.

## 4. Compose volume example

```yaml
services:
  db:
    image: postgres:16-alpine
    volumes:
      - postgres-data:/var/lib/postgresql/data

volumes:
  postgres-data:
```

Compose creates and manages the named volume. Recreating the database container does not erase that volume.

## 5. Key distinctions

- **Container lifecycle is not data lifecycle.** Containers can be recreated; named volumes can remain.
- **Bind mount is not a volume.** A bind mount points to a known host path; a volume is managed by Docker.
- **A volume is not a backup.** Persistent data can still be corrupted or deleted. Back up databases and test restore procedures.
- **A mount hides the image directory contents at its target path while mounted.** This can surprise you when a bind mount points at an application directory.

## Quick self-check

1. Why can database files not safely live only in a container writable layer?
2. When should you choose a named volume instead of a bind mount?
3. Does `docker compose down` delete named volumes by default?
4. What happens to tmpfs data when the container stops?
5. Why is `docker volume prune` potentially dangerous?

## References

- [Docker storage overview](https://docs.docker.com/engine/storage/)
- [Volumes](https://docs.docker.com/engine/storage/volumes/)
- [Bind mounts](https://docs.docker.com/engine/storage/bind-mounts/)
- Codebasics - [Docker Cheat Sheet, page 3](../assets/docker-cheatsheet-codebasics.pdf)
- Apna College - [Docker Commands Cheat Sheet, pages 3-4](../assets/Docker-CheatSheet-ApnaCollege.pdf)
- Ansh Lamba - [Docker Tutorial, Volume project](https://youtu.be/nAHx_uSBfTg?si=cr-zGohirMLziRsT)

---

**← Previous:** [Docker CLI and Container Lifecycle](../05-docker-cli-and-container-lifecycle/README.md)  | **Next →:** [Docker Networking](../07-docker-networking/README.md)
