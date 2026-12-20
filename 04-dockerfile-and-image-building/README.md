# Dockerfile and Image Building

> [!NOTE]
>
> **Section:** Docker - Dockerfiles and Image Building
>
> **Purpose:** Learn Dockerfile instructions, build context, .dockerignore, layer caching, multi-stage builds and safe image construction.

[← Back to Docker Repository](../README.md)

## 1. What is a Dockerfile?

A Dockerfile is a text file containing instructions for building an image. Docker reads the instructions and uses the build context to produce an image.

```text
Dockerfile + build context
          |
       docker build
          |
       Docker image
          |
       docker run
          |
       Container
```

<figure>
  <img src="../assets/diagrams/04-dockerfile-build-cache.svg" alt="Dockerfile instructions, image layers, cache and multi-stage build workflow" width="100%">
</figure>

## 2. Common Dockerfile instructions

| Instruction | Purpose | Important detail |
|---|---|---|
| `FROM` | Selects a base image | Start a stage; often pin a version |
| `WORKDIR` | Sets working directory | Creates the directory if needed (path in the image where files will be copied and commands will be executed)|
| `COPY` | Copies files from build context | Preferred for ordinary file copying |
| `ADD` | Copy plus special features | Can extract local tar archives or fetch URLs; use only when needed |
| `RUN` | Executes a command during build (we can have multiple `RUN` commands) | Commonly installs packages; filesystem changes are captured in image layers |
| `ENV` | Sets environment variables | Values persist as image configuration and are available at runtime |
| `ARG` | Build-time variable | Not a safe way to pass secrets |
| `EXPOSE` | Documents the container port | Does **not** publish a host port |
| `CMD` | Default command/arguments at container start (but only one `CMD` command) | Easily replaced by arguments to `docker run` |
| `ENTRYPOINT` | Main executable | `CMD` commonly supplies its default arguments |
| `USER` | Selects runtime user | Prefer non-root for the application process |
| `HEALTHCHECK` | Defines a health probe | Tests application health, not just container existence |
| `VOLUME` | Declares a mount point | Does not itself define a named volume in Compose |

Not every instruction creates a filesystem layer. Instructions that change the filesystem, such as `RUN`, `COPY` and `ADD`, create filesystem changes; metadata/configuration instructions can change image configuration without adding a filesystem layer.

## 3. A basic Python API Dockerfile

Assume the project contains:

```text
project/
├── app/
│   └── main.py
├── requirements.txt
├── Dockerfile
└── .dockerignore
```

```dockerfile
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies separately so the layer can be reused.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code after dependencies.
COPY app ./app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

For a real application, pin and lock dependencies, run as a non-root user and configure secrets at runtime. Those practices are covered in Chapter 10.

## 4. Build context and .dockerignore

The **build context** is the set of files the builder can access. In:

```bash
docker build -t my-api:1.0 .
```

the final `.` means the current directory is the context.

A `.dockerignore` file excludes files from that context:

```text
.git
.venv
venv
__pycache__
.pytest_cache
.mypy_cache
.env
.env.*
!.env.example
*.pyc
dist
build
```

Why it matters:

- Smaller context and faster builds.
- Avoid copying local virtual environments and caches.
- Reduce the chance of accidentally including local secrets.
- A file excluded from the build context cannot be copied by `COPY`.

## 5. Layer caching: put stable inputs first

Docker can reuse cached build steps when their inputs and instructions have not changed.

Poor order:

```dockerfile
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
```

A change to application code invalidates the broad `COPY` and may force dependency installation to run again.

Better order:

```dockerfile
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
```

Now an ordinary application-code change can reuse the dependency-installation layer as long as `requirements.txt` is unchanged.

Cache invalidation is more nuanced than line numbers alone: the builder considers the instruction and relevant input contents. If a step cannot reuse its cache, subsequent steps are evaluated again; preceding valid cache entries can still be reused.

<figure>
  <img src="./docker-build-cache-invalidation.svg" alt="Docker build cache diagram showing which layers can be reused when application code or requirements.txt changes" width="100%">
  <figcaption>Changing application code can leave earlier dependency layers cached. Changing requirements.txt invalidates the dependency-installation step and later steps.</figcaption>
</figure>

<figure>
  <img src="./cache-friendly-dockerfile-order.svg" alt="Side-by-side naive and cache-friendly Dockerfile order, showing dependency installation before application source copy" width="100%">
  <figcaption>Copy dependency manifests and install packages before copying frequently changing application source.</figcaption>
</figure>

### Why this order matters

- If only application source changes, Docker can usually reuse the base and dependency-installation cache.
- If `requirements.txt` changes, the dependency-installation step must run again.
- Keep the dependency manifest separate from frequently changed source files.
- Use `.dockerignore` so irrelevant local files do not unnecessarily change the build context.

## 6. Multi-stage builds

Multi-stage builds use multiple `FROM` instructions. Build/test tools can be kept in an earlier stage, while only the required output is copied into the final runtime stage.

```dockerfile
FROM python:3.12-slim AS builder
WORKDIR /build
COPY requirements.txt .
RUN pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt

FROM python:3.12-slim AS runtime
WORKDIR /app
COPY --from=builder /wheels /wheels
RUN pip install --no-cache-dir /wheels/*
COPY app ./app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

This example separates wheel-building from runtime, though a production image may need additional OS libraries depending on the Python packages used.

Build only a named stage:

```bash
docker build --target builder -t my-api:builder .
```

## 7. CMD vs ENTRYPOINT

| CMD | ENTRYPOINT |
|---|---|
| `CMD ["java", "-jar", "app.jar"]`| `ENTRYPOINT ["java", "-jar", "app.jar"] ` |
| Provides default command or arguments | Defines the main executable that locks the container into running a specific program |
| Easily replaced by `docker run IMAGE command` | Remains the executable unless explicitly overridden |
| Can provide default arguments to ENTRYPOINT | Often paired with CMD for default arguments |
| Used for flexible defaults | Used when the container must always run a specific program |

The execution diagrams below show how Docker selects the default command and what changes when you supply arguments to `docker run`.

<figure>
  <img src="../assets/diagrams/12-cmd-vs-entrypoint.svg" alt="Docker CMD and ENTRYPOINT combinations, runtime overrides and exec versus shell form" width="100%">
</figure>

> [!NOTE]
> **Remember:** with CMD alone, `docker run IMAGE other-command` replaces the default CMD. With exec-form ENTRYPOINT plus CMD, the runtime command becomes arguments to the ENTRYPOINT. Use `--entrypoint` only when you intentionally need to replace the configured executable.

Prefer exec form for the main process:

```dockerfile
CMD ["python", "app.py"]
```

Exec form starts the application directly as the container process and handles OS signals more predictably than a shell wrapper.

## 8. ADD vs COPY

| ADD | COPY |
|---|---|
| `ADD archive.tar.gz /app/` | `COPY app/ /app/` |
| Supports automatic extraction of local tar archives and additional source features | Copies files/directories from the build context |
| Use only when its extra behaviour is needed | Preferred for ordinary file and directory copying |


## 9. Build and inspect

```bash
docker build -t my-api:1.0 .
docker build --no-cache -t my-api:debug .
docker build --progress=plain -t my-api:debug .
docker image inspect my-api:1.0
docker history my-api:1.0
```

Use `--no-cache` for a deliberate clean rebuild, not as the default for every build.

## 10. Secrets: do not bake them into images

Avoid putting passwords, API keys or private tokens in:

- `COPY .env ...`
- Dockerfile `ENV SECRET=...`
- Dockerfile `ARG SECRET=...`
- hard-coded application source.

Use runtime configuration/secrets for the running app. For credentials needed only during image build, use BuildKit secret mounts.

References: [Build secrets](https://docs.docker.com/build/building/secrets/).

## Quick self-check

1. What is the build context?
2. What does `EXPOSE` do, and what does it not do?
3. Why copy requirements before application code?
4. What is the difference between `ARG` and `ENV`?
5. Why use multi-stage builds?
6. Why is `COPY .env` a dangerous pattern?

## References

- [Dockerfile overview](https://docs.docker.com/build/concepts/dockerfile/)
- [Dockerfile reference](https://docs.docker.com/learn/content/write-your-first-dockerfile/)
- [Build context and .dockerignore](https://docs.docker.com/build/concepts/context/)
- [Build cache](https://docs.docker.com/build/cache/)
- [Multi-stage builds](https://docs.docker.com/build/building/multi-stage/)
- [Build secrets](https://docs.docker.com/build/building/secrets/)
- Codebasics - [Docker Cheat Sheet, page 2](../assets/Introduction-to-Docker.pdf)
- ByteMonk - [Docker in 2026: layer ordering, non-root users and image hardening](https://youtu.be/aaIw2cXRjEc?si=BdcZ-YfXBOhSMHpt)

---

**← Previous** [Images, Containers and Registries](../03-images-containers-and-registries/README.md) | **Next →** [Docker CLI and Container Lifecycle](../05-docker-cli-and-container-lifecycle_commands/README.md)
