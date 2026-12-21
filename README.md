# Docker Learning Notes & Hands-on Projects

A focused beginner learning path for Docker: understand containers, build images, run containers, manage storage and networking, use Docker Compose, and package a small Python/FastAPI application with PostgreSQL.

The notes are based on your course study, the Docker topic checklist and official documentation. The goal is to understand the useful concepts and commands without turning this repository into an advanced production or orchestration manual.

## Learning path

| Chapter | Topic | What you will learn |
|---|---|---|
| [01. Docker Fundamentals](./01-docker-fundamentals/README.md) | Docker, containers vs VMs, namespaces and cgroups | What a container is and what Docker solves |
| [02. Docker Engine and Architecture](./02-docker-engine-and-architecture/README.md) | CLI, API, daemon, local image store and registry | What happens when you run a Docker command |
| [03. Images, Containers and Registries](./03-images-containers-and-registries/README.md) | Image layers, writable layer, tags, Docker Hub | How images are stored, used and shared |
| [04. Dockerfile and Image Building](./04-dockerfile-and-image-building/README.md) | Base image, instructions, build context, cache, CMD and ENTRYPOINT | Build your own application image |
| [05. Docker CLI and Container Lifecycle](./05-docker-cli-and-container-lifecycle_commands/README.md) | Run, list, logs, exec, start, stop and remove | Use the everyday Docker commands |
| [06. Docker Storage](./06-docker-storage/README.md) | Named/anonymous volumes, bind mounts, tmpfs | Keep important data outside a container |
| [07. Docker Networking](./07-docker-networking/README.md) | Bridge, host, none, DNS and port publishing | Connect containers and reach an API |
| [08. Docker Compose](./08-docker-compose/README.md) | Services, environment variables, networks and volumes | Run a small multi-container application |
| [09. Dockerizing Python and FastAPI](./09-dockerizing-python-fastapi_project/README.md) | FastAPI + PostgreSQL project | Apply Dockerfile and Compose concepts |
| [10. Docker Security Basics](./10-security-and-best-practices/README.md) | Trusted image, non-root user, runtime secrets | Avoid common beginner security mistakes |
| [11. Docker Troubleshooting Basics](./11-troubleshooting-and-cheatsheet/README.md) | Status, logs, inspect, networking and storage checks | Find common problems without destructive cleanup |

## Visual revision diagrams

- [Containers vs virtual machines](./assets/diagrams/01-containers-vs-virtual-machines.svg)
- [Docker Engine architecture](./assets/diagrams/02-docker-engine-architecture.svg)
- [Image layers and container writable layers](./assets/diagrams/03-image-container-layers.svg)
- [Dockerfile build order and layer cache](./assets/diagrams/04-dockerfile-build-cache.svg)
- [Container storage options](./assets/diagrams/05-container-storage-options.svg)
- [Docker networking overview](./assets/diagrams/06-docker-networking-flow.svg)
- [Container lifecycle](./05-docker-cli-and-container-lifecycle_commands/container-lifecycle.svg)
- [Docker network drivers](./07-docker-networking/docker-network-drivers.svg)
- [Port publishing](./07-docker-networking/docker-port-publishing.svg)
- [FastAPI + PostgreSQL Compose architecture](./assets/diagrams/08-fastapi-postgres-compose.svg)
- [Docker security basics](./assets/diagrams/09-docker-security-checklist.svg)
- [Docker troubleshooting basics](./assets/diagrams/10-docker-troubleshooting-flow.svg)
- [Linux bridge networking under the hood](./assets/diagrams/11-linux-bridge-networking-under-the-hood.svg)
- [CMD vs ENTRYPOINT](./assets/diagrams/12-cmd-vs-entrypoint.svg)
- [Docker CLI → daemon → registry → container](./02-docker-engine-and-architecture/docker-cli-registry-container-flow.svg)

## Recommended study order

1. Read Chapters 01-03 to understand containers, images and registries.
2. Build a simple image using Chapter 04.
3. Practise container commands and lifecycle in Chapter 05.
4. Learn storage and networking before moving to Compose.
5. Complete the FastAPI + PostgreSQL project in Chapter 09.
6. Read the short security and troubleshooting chapters after the project works.

## What is intentionally out of scope for now?

These notes focus on local Docker Engine, Docker Desktop and Compose. Advanced topics such as Kubernetes, Swarm, multi-stage production builds, CI/CD pipelines, image signing, SBOMs, advanced Linux capabilities, complex observability and cloud deployment are left for later.

## Learning sources

### Courses and videos

- [Apna College - Docker Tutorial for Beginners - Complete One Shot](https://youtu.be/exmSJpJvIPs)
- [Ansh Lamba - Docker Tutorial (Data Domain Edition)](https://youtu.be/nAHx_uSBfTg) · [Companion GitHub repository](https://github.com/anshlambagit/Docker_Tutorial)
- [Harshita Verma - What Is Docker, Really?](https://youtu.be/wfyTgcmXSgc)
- [Vishakha Sadhwani - Docker Crash Course for Beginners](https://youtu.be/N0EUVY6EPcA)
- [Codebasics - Docker Tutorial for Beginners](https://youtu.be/_YEUMen_khg)
- [Tech With Diego - What Is Docker in 4 Minutes](https://youtu.be/1fL54Q-wa54)
- [KodeKloud - How Docker Networking Actually Works](https://youtu.be/W7X6u2BGVRY)
- [ByteMonk - Docker Tutorial 2026](https://youtu.be/aaIw2cXRjEc)
- [CampusX - Docker for Machine Learning](https://youtu.be/GToyQTGDOS4)

### Official documentation

- [Docker Get Started](https://docs.docker.com/get-started/)
- [Docker learning paths](https://docs.docker.com/learn/)
- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/)
- [Build context and .dockerignore](https://docs.docker.com/build/concepts/context/)
- [Docker volumes](https://docs.docker.com/engine/storage/volumes/)
- [Docker networking](https://docs.docker.com/engine/network/)
- [Docker Compose](https://docs.docker.com/compose/)
