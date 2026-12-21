# Docker Storage

> [!NOTE]
>
> **Section:** Docker - Storage
>
> **Purpose:** Understand where container data is stored and when to use a named volume, anonymous volume, bind mount or temporary tmpfs mount.

[← Back to Docker Repository](../README.md)

## 1. Why Docker storage matters

A container has a writable layer, but that layer belongs to that container. When the container is removed, changes stored only in that layer are removed too.

Database files, user uploads and other important data should be stored outside the container writable layer.

<figure><img src="../assets/diagrams/05-container-storage-options.svg" alt="Docker writable layer, named volume, bind mount and tmpfs storage types" width="100%"></figure>

## 2. Four storage options

| Type | Where the data lives | Survives container removal? | Typical use |
|---|---|---:|---|
| Named volume | Docker-managed storage | Yes, until removed | Database files and persistent app data |
| Anonymous volume | Docker-managed storage with an automatically generated name | Yes, until removed | A mount when you do not provide a volume name |
| Bind mount | A specific folder or file on your host | Yes, on the host | Live source-code editing during development |
| tmpfs | Host memory | No | Temporary files that do not need to persist |

## 3. Named volume

A named volume is managed by Docker. It is the usual choice for local database storage.

```bash
docker volume create pg-data
docker run -d --name postgres-demo -e POSTGRES_PASSWORD=localpass -v pg-data:/var/lib/postgresql/data postgres:16-alpine
```

Explanation:

- `docker volume create pg-data` creates a Docker-managed volume named `pg-data`.
- `docker run -d` starts PostgreSQL in the background.
- `--name postgres-demo` gives the container a name.
- `-e POSTGRES_PASSWORD=localpass` supplies a local demo password. Do not use this example password for real data.
- `-v pg-data:/var/lib/postgresql/data` mounts the named volume at PostgreSQL's data directory.
- `postgres:16-alpine` is the image used.

If you remove the container, the named volume remains:

```bash
docker rm -f postgres-demo
docker volume ls
```

- `docker rm -f postgres-demo` force-removes the demo container.
- `docker volume ls` lists volumes that still exist.

The database files remain in `pg-data`. Removing a container and deleting a volume are separate actions.

### A complete named-volume workflow (MySQL example)

The same idea can be demonstrated with a MySQL container. The example uses MySQL's data directory, `/var/lib/mysql`:

```bash
docker volume create mysql-data

docker run -d --name mysql-db \\
  -e MYSQL_ROOT_PASSWORD=local-demo-password \\
  -p 3306:3306 \\
  -v mysql-data:/var/lib/mysql \\
  mysql:8.4

docker volume inspect mysql-data
docker rm -f mysql-db
```

- `docker volume create mysql-data` creates the Docker-managed volume.
- `-v mysql-data:/var/lib/mysql` mounts it at the MySQL data directory.
- `docker volume inspect` displays information about the volume.
- `docker rm -f mysql-db` removes the container, not the named volume.

You can now run a new MySQL container with the same `-v mysql-data:/var/lib/mysql` mount. It will use the database files already stored in the volume. The password shown is a local learning placeholder, not a production credential.

<figure><img src="./named-volume-workflow.svg" alt="Create a named volume, mount it in a MySQL container, remove the container and reuse the volume" width="100%"></figure>


## 4. Anonymous volume

An anonymous volume is created when a mount is specified without a volume name. For example, `-v /data` asks Docker to create an automatically named volume at `/data` inside the container.

You do not need to manage anonymous volumes in the beginner project. Know that Docker generates their names.

## 5. Bind mount

A bind mount connects a specific host path to a path inside the container. It is useful when you edit source files on your computer and want the container to see those changes.

```bash
docker run --rm -it --mount type=bind,source="$(pwd)",target=/workspace python:3.12-slim sh
```

- `--mount type=bind` tells Docker to create a bind mount.
- `source="$(pwd)"` selects the current host folder.
- `target=/workspace` makes that folder available inside the container.
- `--rm` removes the temporary container after you exit.
- `-it` opens an interactive terminal.
- `sh` starts a shell inside the Python container.

The exact host-path syntax may differ between Linux/macOS terminals and Windows PowerShell.

## 6. tmpfs mount

A tmpfs mount keeps temporary data in memory rather than persisting it to disk. Its contents are lost when the container stops.

```bash
docker run --rm --tmpfs /tmp nginx:alpine
```

- `--tmpfs /tmp` mounts temporary memory-backed storage at `/tmp`.
- Use it only when the data is safe to lose.

## 7. Volume commands

| Command | Explanation |
|---|---|
| `docker volume ls` | Lists Docker volumes. |
| `docker volume create app-data` | Creates a named volume. |
| `docker volume inspect app-data` | Shows details about a volume. |
| `docker volume rm app-data` | Deletes the named volume and its stored data. |
| `docker volume prune` | Removes unused anonymous local volumes by default. |
| `docker volume prune -a` | Removes all unused local volumes, including named volumes. |

Do not delete a volume unless you are certain its data is no longer needed.

`docker volume prune -a` can delete named volumes that are not currently attached to containers. An unused volume may still contain important database files. Inspect before pruning.

## 8. Compose volumes

```yaml
services:
  db:
    image: postgres:16-alpine
    volumes:
      - postgres-data:/var/lib/postgresql/data

volumes:
  postgres-data:
```

Compose creates the named volume and mounts it into the database container. The practical API + PostgreSQL example is in [Chapter 09](../09-dockerizing-python-fastapi_project/README.md).

## Quick self-check

1. Why should database files not live only in a container writable layer?
2. What is the difference between a named volume and a bind mount?
3. What happens to tmpfs data when a container stops?
4. Does removing a container automatically delete a named volume?
5. Which command lists Docker volumes?

## References

- [Docker storage overview](https://docs.docker.com/engine/storage/)
- [Volumes](https://docs.docker.com/engine/storage/volumes/)
- [Bind mounts](https://docs.docker.com/engine/storage/bind-mounts/)
- Apna College - [Docker Tutorial for Beginners - Complete One Shot](https://youtu.be/exmSJpJvIPs)
- Ansh Lamba - [Docker Tutorial (Data Domain Edition)](https://youtu.be/nAHx_uSBfTg)

---

**← Previous** [Docker CLI and Container Lifecycle](../05-docker-cli-and-container-lifecycle_commands/README.md) | **Next →** [Docker Networking](../07-docker-networking/README.md)
