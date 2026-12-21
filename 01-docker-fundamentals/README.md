# Docker Fundamentals

> [!NOTE]
>
> **Section:** Docker - Fundamentals
>
> **Purpose:** Understand what Docker solves, what a container is, how containers differ from virtual machines, and how Linux namespaces and cgroups provide isolation.

[← Back to Docker Repository](../README.md)


## 1. What is Docker?

Docker is a platform and toolset for building, distributing, and running applications inside lightweight, portable units called containers.

A container packages an application process with the user-space files and dependencies it needs. Docker makes that runtime environment reproducible across a developer laptop, test system and server.

The problem Docker addresses is often called **"it works on my machine"**:

- Development, testing and production may have different Python, Node, OS package or library versions.
- Installing every dependency manually on every machine is slow and error-prone.
- Multiple applications may require conflicting versions of the same dependency.
- Reproducing a working environment for another developer or CI system can be difficult.

Docker lets you define the environment once, build an image and run containers from that image.

## 2. What is a container?

A container is an **isolated process with the files, configuration and dependencies it needs to run**.

> [!IMPORTANT]
> A container is not normally a complete virtual machine. Linux containers share the host's Linux kernel while getting isolated views of processes, networking, mounts and other resources. The container image supplies a user-space filesystem, not a separate Linux kernel.

### Container vs virtual machine

| Virtual machine | Container |
|---|---|
| Runs a guest operating system with its own kernel | Shares the host kernel |
| Virtualized hardware managed by a hypervisor | Isolated processes managed by a container runtime |
| Usually larger because it includes a guest OS | Usually lighter for the same application workload |
| Starts a complete guest OS | Starts the container's main process |
| Useful for different operating systems or stronger VM boundaries | Useful for packaging and isolating application processes |

<figure>
  <img src="../assets/diagrams/01-containers-vs-virtual-machines.svg" alt="Containers compared with virtual machines" width="100%">
</figure>

### Important Windows/macOS note

A Linux container still needs a Linux kernel. On Windows and macOS, Docker Desktop commonly provides a lightweight Linux environment/VM behind the scenes. On Windows, Docker Desktop commonly uses WSL 2 as its backend. The container shares that Linux kernel; it doesn't bundle a separate kernel in each container.

Reference: [Docker Desktop with WSL 2](https://docs.docker.com/desktop/features/wsl/)

## 3. How does Docker isolate containers?

Two Linux kernel mechanisms are useful to understand:

| Mechanism | Simple meaning | What it controls |
|---|---|---|
| **Namespaces** | What a process can see | Process IDs, network interfaces, mount points, hostnames and other views |
| **Cgroups (control groups)** | How much resource a process group can use | Resource accounting and limits such as CPU and memory |

Think of it this way:

- Namespaces provide isolation of views.
- Cgroups account for and can constrain resource usage.

<figure>
  <img src="./linux-namespaces-vs-cgroups.svg" alt="Linux namespaces compared with cgroups: namespaces isolate process views while cgroups account for and control CPU, memory, I/O and process counts" width="100%">
  <figcaption>Namespaces answer “what can this process see?” Cgroups answer “how much resource can this group use?”</figcaption>
</figure>

**Remember the distinction:** namespaces isolate views of kernel resources (such as process IDs, network interfaces and mount points). Cgroups organise processes and account for or constrain resource usage.

Do not assume every container automatically receives a dedicated CPU share or memory limit. Resource limits must be configured.

References: [Docker resource constraints](https://docs.docker.com/engine/containers/resource_constraints/)

## 4. Why use Docker?

- **Consistency:** run with the same packaged dependencies across environments.
- **Isolation:** separate application processes and their filesystems/configuration.
- **Portability:** distribute an image through a registry.
- **Repeatability:** reconstruct an environment from a Dockerfile and Compose configuration.
- **Service separation:** run an API, database, and cache as separate services.
- **Resource efficiency:** containers share a host kernel instead of each running a full guest OS.

Docker does not automatically make an application secure, scalable or production-ready. Those depend on configuration, application design, resource limits, monitoring and deployment architecture.

## 5. Core vocabulary

| Term | Meaning |
|---|---|
| Dockerfile | Instructions used to build an image |
| Image | A packaged, layered template used to create containers |
| Container | A created/running instance of an image |
| Registry | Service that stores and distributes images |
| Docker Hub | Docker's public image registry service |
| Volume | Docker-managed persistent storage |
| Network | Allows containers and external clients to communicate |
| Compose | Tool for defining and running multi-container applications |

## 6. The essential mental model

`Dockerfile → docker build → Image → docker run → Container`

A registry lets you share/pull images. Volumes preserve data outside a container's writable layer. Networks connect separate containers.

## Quick self-check

1. Is a container a mini virtual machine? Explain the kernel difference.
2. What does the image contain, and what does the host provide?
3. What is the difference between namespaces and cgroups?
4. Why is a container not automatically resource-limited?
5. Why might Docker Desktop use a Linux VM on Windows or macOS?

## References

- [What is a container? - Docker Docs](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/)
- [Docker Desktop WSL 2 backend](https://docs.docker.com/desktop/features/wsl/)
- [Resource constraints](https://docs.docker.com/engine/containers/resource_constraints/)
- Harshita Verma - [What Is Docker, Really?](https://youtu.be/wfyTgcmXSgc)
- Tech With Diego - [What Is Docker in 4 Minutes](https://youtu.be/1fL54Q-wa54)
- CampusX - [Introduction to Docker PDF](../assets/Introduction-to-Docker.pdf)

---

**Next →** [Docker Engine and Architecture](../02-docker-engine-and-architecture/README.md)
