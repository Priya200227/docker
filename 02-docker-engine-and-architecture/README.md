# Docker Engine and Architecture

> [!NOTE]
>
> **Section:** Docker - Engine and Architecture
>
> **Purpose:** Understand how the Docker CLI communicates with the daemon, how images are found or downloaded, and how containers are created and started.

[← Back to Docker Repository](../README.md)

## 1. The main components

Docker is more than the command you type in the terminal. The CLI sends requests to the Docker Engine, and the daemon performs the work.

| Component | Simple responsibility |
|---|---|
| Docker CLI | The terminal command, such as `docker run` |
| Docker Engine API | The interface the CLI uses to send requests |
| Docker daemon (`dockerd`) | Background service that manages images, containers, networks and volumes |
| Image store | Keeps images available on the local machine |
| Registry | Stores and distributes images; Docker Hub is a common public registry |

Remember the main path:

`Docker CLI → Engine API → Docker daemon → Docker objects / container process`

<figure><img src="../assets/diagrams/02-docker-engine-architecture.svg" alt="Docker CLI, Engine API, daemon, image store, containers and registry" width="100%"></figure>

## 2. What happens when you run a Docker command?

```bash
docker run --name hello hello-world
```

1. The CLI sends the request to the daemon.
2. The daemon checks whether the `hello-world` image is available locally.
3. If it is missing, Docker downloads it from a registry.
4. Docker creates a container from the image and starts its main process.
5. The CLI shows the output.

<figure><img src="./docker-cli-registry-container-flow.svg" alt="Docker CLI asks the daemon to check local images, pull a missing image and create and start a container" width="100%"></figure>

**Command explanation:** `docker run` creates a new container and starts it. `--name hello` assigns a readable name. `hello-world` is the image used.

## 3. Build an image vs run a container

```bash
docker build -t hello-app:1.0 .
docker run --name hello-app hello-app:1.0
```

| Command | What it does |
|---|---|
| `docker build -t hello-app:1.0 .` | Builds an image from the Dockerfile in the current folder. `-t` names and tags it; `.` is the build context. |
| `docker run --name hello-app hello-app:1.0` | Creates and starts a container from the image. |

The first command produces an image. The second runs a process from that image.

## 4. Docker Engine vs Docker Desktop

- **Docker Engine** is the core platform that builds and runs containers.
- **Docker Desktop** provides a convenient local environment and UI for Docker on Windows and macOS.
- Linux containers need a Linux kernel. Docker Desktop commonly provides a lightweight Linux environment behind the scenes on Windows and macOS.

You can run Docker Engine on a Linux server without Docker Desktop.

## 5. Basic checks

```bash
docker version
docker info
```

- `docker version` shows the client and server versions.
- `docker info` shows details about the Docker Engine.

If the CLI cannot reach the daemon, check that Docker Desktop or the Docker Engine service is running.

## Quick self-check

1. Does the Docker CLI itself run the container process?
2. What does the Docker daemon manage?
3. Why might Docker download an image before creating a container?
4. What is the difference between building an image and running a container?

## References

- [Docker overview](https://docs.docker.com/get-started/docker-overview/)
- [Docker Engine](https://docs.docker.com/engine/)
- [Docker Desktop](https://docs.docker.com/desktop/)
- Apna College - [Docker Tutorial for Beginners - Complete One Shot](https://youtu.be/exmSJpJvIPs)

---

**← Previous** [Docker Fundamentals](../01-docker-fundamentals/README.md) | **Next →** [Images, Containers and Registries](../03-images-containers-and-registries/README.md)
