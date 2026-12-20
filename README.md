# Docker Learning Notes & Hands-on Projects

A structured Docker learning repository built while studying container fundamentals, Docker Engine architecture, images, containers, Dockerfiles, storage, networking, Docker Compose, security and troubleshooting. The practical path culminates in containerizing a Python/FastAPI application with PostgreSQL.

> [!NOTE]
> **Learning principle:** understand the system first, practise the commands, then combine the pieces in a multi-container project. These notes are original summaries and diagrams based on the listed courses, your study notes and official Docker documentation.

## Learning path

| Chapter | Topic | Main outcome |
|---|---|---|
| [01. Docker Fundamentals](./01-docker-fundamentals/README.md) | Why Docker, containers vs VMs, isolation | Explain what a container is and what problem Docker solves |
| [02. Docker Engine & Architecture](./02-docker-engine-and-architecture/README.md) | CLI, API, daemon, containerd, registries | Trace what happens when a Docker command runs |
| [03. Images, Containers & Registries](./03-images-containers-and-registries/README.md) | Layers, writable layer, tags, pull/push | Build, identify, run and manage images/containers |
| [04. Dockerfile & Image Building](./04-dockerfile-and-image-building/README.md) | Instructions, build context, caching, multi-stage | Build a reproducible Python application image |
| [05. Docker CLI & Container Lifecycle](./05-docker-cli-and-container-lifecycle/README.md) | Everyday commands, lifecycle, inspection | Operate and inspect containers confidently |
| [06. Volumes & Storage](./06-volumes-and-storage/README.md) | Writable layer, named volumes, bind mounts, tmpfs | Persist database and application data correctly |
| [07. Docker Networking](./07-docker-networking/README.md) | Bridge, DNS, port publishing, NAT | Make containers communicate safely |
| [08. Docker Compose](./08-docker-compose/README.md) | Services, networks, volumes, healthchecks | Run multi-container applications from one YAML file |
| [09. Dockerizing Python & FastAPI](./09-dockerizing-python-fastapi/README.md) | Dockerfile + Compose + PostgreSQL | Containerize a working Python API and database |
| [10. Security & Best Practices](./10-security-and-best-practices/README.md) | Non-root users, secrets, image hygiene, limits | Avoid common insecure Docker patterns |
| [11. Troubleshooting & Command Cheatsheet](./11-troubleshooting-and-cheatsheet/README.md) | Logs, inspect, stats, common failures | Diagnose the layer where a containerized app fails |

## Visual diagrams

Original SVG diagrams are stored in [assets/diagrams](./assets/diagrams/):

- [Container vs virtual machine](./assets/diagrams/01-containers-vs-virtual-machines.svg)
- [Docker Engine architecture](./assets/diagrams/02-docker-engine-architecture.svg)
- [Image and container layers](./assets/diagrams/03-image-container-layers.svg)
- [Dockerfile build and cache flow](./assets/diagrams/04-dockerfile-build-cache.svg)
- [Container storage choices](./assets/diagrams/05-container-storage-options.svg)
- [Docker networking flow](./assets/diagrams/06-docker-networking-flow.svg)
- [Docker Compose architecture](./assets/diagrams/07-docker-compose-architecture.svg)
- [FastAPI + PostgreSQL project architecture](./assets/diagrams/08-fastapi-postgres-compose.svg)
- [Docker image and runtime security](./assets/diagrams/09-docker-security-checklist.svg)
- [Troubleshooting decision flow](./assets/diagrams/10-docker-troubleshooting-flow.svg)

## Recommended study order

1. Read Chapters 01-03 to build the mental model.
2. Work through Chapters 04-05 while running the commands locally.
3. Study storage and networking before Compose (Chapters 06-08).
4. Build the FastAPI + PostgreSQL project in Chapter 09.
5. Apply the security practices in Chapter 10.
6. Use Chapter 11 as a debugging reference while practising.

## Scope

This repository focuses on Docker Engine, Docker Desktop, Docker CLI and Docker Compose for local development and learning. Kubernetes, Docker Swarm, advanced orchestration, cloud deployment and CI/CD are deliberately outside the beginner path and can be studied later.

## Learning sources

### Videos used as learning references

- [Harshita Verma - What Is Docker, Really?](https://youtu.be/wfyTgcmXSgc)
- [Vishakha Sadhwani - Docker Crash Course for Beginners](https://youtu.be/N0EUVY6EPcA)
- [Codebasics - Docker Tutorial for Beginners](https://youtu.be/_YEUMen_khg)
- [Tech With Diego - What Is Docker in 4 Minutes](https://youtu.be/1fL54Q-wa54)
- [Ansh Lamba - Docker Tutorial (Data Domain Edition)](https://youtu.be/nAHx_uSBfTg) · [Companion GitHub repository](https://github.com/anshlambagit/Docker_Tutorial)
- [CampusX - Docker for Machine Learning](https://youtu.be/GToyQTGDOS4)
- [KodeKloud - How Docker Networking Actually Works](https://youtu.be/W7X6u2BGVRY)
- [ByteMonk - Docker Tutorial 2026](https://youtu.be/aaIw2cXRjEc)
- [ByteMonk - Docker in 2026: What Changed?](https://youtu.be/T1nFYnonON8)
- [Cloud X Berry - Docker Troubleshooting](https://youtu.be/Xo6EKx78swI)
- [Apna College - Docker Cheat Sheet](https://youtu.be/exmSJpJvIPs)

### Official documentation

- [Docker Get Started](https://docs.docker.com/get-started/)
- [Docker learning paths](https://docs.docker.com/learn/)
- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/)
- [Docker build best practices](https://docs.docker.com/build/building/best-practices/)
- [Docker Compose documentation](https://docs.docker.com/compose/)
- [Docker storage](https://docs.docker.com/engine/storage/)
- [Docker networking](https://docs.docker.com/engine/network/)
- [Docker security](https://docs.docker.com/engine/security/)

---

**Revision rule:** do not only reread the notes. Recreate the diagrams from memory, run the commands, and explain why each service needs its own container, network and storage.
