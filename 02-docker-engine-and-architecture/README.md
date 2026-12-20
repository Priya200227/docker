# Docker Engine and Architecture

> [!NOTE]
>
> **Section:** Docker - Engine and Architecture
>
> **Purpose:** Understand the Docker CLI, Engine API, daemon, container runtime, BuildKit and registry, and trace what happens when Docker commands execute.

[← Back to Docker Repository](../README.md)

## 1. The main components

Docker is not just the `docker` command in your terminal. The command-line client communicates with the Docker Engine through the Docker API.

| Component | Responsibility |
|---|---|
| Docker CLI (`docker`) | The command you type in a terminal |
| Docker Engine API | Interface used by clients/tools to send requests |
| Docker daemon (`dockerd`) | Background service that manages Docker objects and operations |
| containerd | Container runtime component used by Docker Engine to manage container lifecycle |
| OCI runtime (commonly `runc`) | Sets up and starts the container process using Linux kernel features |
| BuildKit | Modern image build backend |
| Registry | Stores and distributes images; e.g. Docker Hub or GHCR |

The simplified mental model is **CLI → Engine API → Docker daemon → container/runtime operations**. The daemon may pull an image, create a container, configure networking/storage and start the container process.

<figure>
  <img src="../assets/diagrams/02-docker-engine-architecture.svg" alt="Docker client, daemon, image store, container runtime and registry architecture" width="100%">
</figure>

## 2. What happens when you run a Docker command?

Example:

```bash
docker run --name hello hello-world
```

At a high level:

1. The Docker CLI sends a request to the Engine API.
2. The daemon checks whether the requested image is available locally.
3. If the image is missing, Docker pulls it from the configured registry (Docker Hub is the default for an unqualified image reference).
4. Docker creates a container from the image and adds a writable container layer.
5. Docker configures the requested namespaces, resource controls, networking and mounts.
6. The runtime starts the container's main process.
7. The CLI displays output/status or returns, depending on the command and flags.

<figure>
  <img src="./docker-cli-registry-container-flow.svg" alt="Docker CLI sends a run request to the daemon, which checks local images, pulls from a registry if needed, then creates a container and writable layer" width="100%">
  <figcaption>The registry stores and distributes images. The Docker daemon manages local images, containers, networking and storage.</figcaption>
</figure>

**Trace the flow:** the CLI sends the request to the daemon; the daemon checks the local image store; if the image is missing, it pulls the image from a registry; then it creates and starts a container with its own writable layer.

## 3. Build vs run are different operations

### Build an image

```bash
docker build -t hello-app:1.0 .
```

- Reads a Dockerfile.
- Uses the current directory (`.`) as the build context.
- Executes build instructions.
- Produces an image.

### Run a container

```bash
docker run --name hello-app hello-app:1.0
```

- Uses an existing image.
- Creates a container.
- Starts its configured main process.

An image is not a running process; a container is the runtime instance.

## 4. Docker Desktop vs Docker Engine

- **Docker Engine** is the core client/daemon/runtime platform.
- **Docker Desktop** is a desktop application that packages a convenient local Docker development environment and UI, including a backend for running Linux containers on Windows/macOS.
- A Linux server can run Docker Engine without Docker Desktop or a graphical interface.

On Windows, Docker Desktop commonly uses WSL 2 or another supported backend. See the official installation guidance rather than following old OS-specific commands copied from an outdated tutorial.

Reference: [Install Docker Desktop on Windows](https://docs.docker.com/desktop/setup/install/windows-install/)

## 5. Useful inspection commands

```bash
docker version       # Client and server versions
docker info          # Engine configuration and details
docker context ls    # Available Docker contexts
docker system df     # Docker disk usage
```

If the CLI cannot connect to the daemon, check that Docker Desktop/Engine is running and that the active Docker context points to the expected engine.

## 6. Registry direction

- `docker pull`: registry → local image store.
- `docker push`: local image → registry.
- `docker run`: local image → new container.
- `docker build`: Dockerfile + build context → new image.

## Quick self-check

1. Does the Docker CLI itself run containers?
2. What does the daemon manage?
3. Why might `docker run` pull an image before creating a container?
4. What is the difference between Docker Desktop and Docker Engine?
5. Which component stores/distributes images?

## References

- [Docker overview](https://docs.docker.com/get-started/docker-overview/)
- [Docker Engine](https://docs.docker.com/engine/)
- [Docker Desktop for Windows / WSL 2](https://docs.docker.com/desktop/features/wsl/)
- CampusX - [Introduction to Docker PDF, page 2](../assets/Introduction-to-Docker.pdf) (CLI, REST API and daemon diagram)
- ApnaCollege - [Docker Tutorial for beginners - Complete One Shot](https://youtu.be/exmSJpJvIPs?si=Zy5mDMpPcnw5kJLL)

---

**← Previous** [Docker Fundamentals](../01-docker-fundamentals/README.md) | **Next →** [Images, Containers and Registries](../03-images-containers-and-registries/README.md)
