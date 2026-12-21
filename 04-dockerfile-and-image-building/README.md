# Dockerfile and Image Building

> [!NOTE]
>
> **Section:** Docker - Dockerfile and Image Building
>
> **Purpose:** Write a basic Dockerfile, understand the most useful instructions, use the build context correctly and make rebuilds faster with layer caching.

[← Back to Docker Repository](../README.md)

## 1. What is a Dockerfile?

A Dockerfile is a text file containing instructions Docker follows to build an image.

```text
Dockerfile + build context
          |
      docker build
          |
       Image
          |
      docker run
          |
      Container
```

<figure><img src="../assets/diagrams/04-dockerfile-build-cache.svg" alt="Dockerfile instructions create image layers; dependency layers can be cached when application code changes" width="100%"></figure>

## 2. Useful Dockerfile instructions

| Instruction | Simple meaning |
|---|---|
| `FROM` | Selects the base image the new image starts from. |
| `WORKDIR` | Sets the working directory inside the image/container. |
| `COPY` | Copies files from the build context into the image. |
| `RUN` | Runs a command while the image is being built, for example installing packages. |
| `ENV` | Sets an environment variable available in the container. |
| `EXPOSE` | Documents the port the application listens on. It does **not** publish that port on the host. |
| `CMD` | Sets the default command that runs when a container starts. |
| `ENTRYPOINT` | Sets the main executable for the container. Often paired with `CMD` for default arguments. |
| `ADD` | Copies files and has extra behaviour such as extracting local tar archives. Use `COPY` for normal copying. |

## 3. A basic Python API Dockerfile

Assume this project structure:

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

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Copy the dependency list first.
COPY requirements.txt .

# Install packages while building the image.
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application source after dependencies.
COPY app ./app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Read the Dockerfile

- `FROM python:3.12-slim` starts from a Python 3.12 base image.
- `ENV` sets container environment variables. Here they prevent extra bytecode files and make Python logs appear immediately.
- `WORKDIR /app` sets `/app` as the working directory for later instructions.
- `COPY requirements.txt .` copies the dependency list into that directory.
- `RUN pip install ...` installs dependencies during the image build.
- `COPY app ./app` copies the application code into the image.
- `EXPOSE 8000` documents the application's container port. It does not make the port reachable from the host by itself.
- `CMD [...]` starts Uvicorn when the container runs. This JSON-array style is called exec form.

**Important distinction:** `RUN` executes during image building. `CMD` executes when a container starts.

## 4. Build the image

Run this command from the folder that contains the Dockerfile:

```bash
docker build -t my-api:1.0 .
```

- `docker build` tells Docker to build an image.
- `-t my-api:1.0` names the image and gives it the tag `1.0`.
- `.` means the current folder is the build context.

## 5. Build context and .dockerignore

The build context is the set of files Docker can access during the build. The `.` in the build command selects the current folder as that context.

A `.dockerignore` file excludes unnecessary files from the context:

```text
.git
.venv
venv
__pycache__
.pytest_cache
.env
.env.*
!.env.example
*.pyc
dist
build
```

This avoids sending local virtual environments, caches and real environment files to the builder. A file excluded from the context cannot be copied with `COPY`.

## 6. Layer caching: put stable files first

Docker can reuse a build step when the instruction and its inputs have not changed.

**Less efficient order:**

```dockerfile
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
```

A small change to application code changes the broad copy step, so Docker may need to run dependency installation again.

**Better order:**

```dockerfile
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
```

Now an application-code change can usually reuse the dependency-installation step, as long as `requirements.txt` is unchanged.

If `requirements.txt` changes, Docker must run the installation step again. Later steps are then rebuilt as needed.

## 7. CMD vs ENTRYPOINT

| CMD | ENTRYPOINT |
|---|---|
| Provides the default command or default arguments. | Defines the executable to run. |
| Runtime arguments can replace the default CMD. | Remains the executable unless explicitly overridden. |
| Can supply default arguments to ENTRYPOINT. | Often paired with CMD. |

Example:

```dockerfile
ENTRYPOINT ["python"]
CMD ["app.py"]
```

By default, this runs `python app.py`. If you run the image with `worker.py` as the runtime argument, it runs `python worker.py`.

Use exec form (the JSON-array form) for the main process so it receives operating-system signals directly.

See the [CMD vs ENTRYPOINT diagram](../assets/diagrams/12-cmd-vs-entrypoint.svg).

## 8. ADD vs COPY

| COPY | ADD |
|---|---|
| Copies files and folders from the build context. | Copies files and has additional behaviour. |
| Best choice for ordinary application files. | Can automatically extract local tar archives. |

For normal project files, prefer `COPY` because its behaviour is simpler and more predictable.

## Quick self-check

1. What does `FROM` select?
2. What is the difference between `RUN` and `CMD`?
3. Does `EXPOSE` publish a host port?
4. Why should dependency files be copied before frequently changing source code?
5. What does the final `.` mean in `docker build -t my-api:1.0 .`?

## References

- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/)
- [Build context and .dockerignore](https://docs.docker.com/build/concepts/context/)
- [Build cache](https://docs.docker.com/build/cache/)
- [Docker build best practices](https://docs.docker.com/build/building/best-practices/)
- Apna College - [Docker Tutorial for Beginners - Complete One Shot](https://youtu.be/exmSJpJvIPs)
- Ansh Lamba - [Docker Tutorial (Data Domain Edition)](https://youtu.be/nAHx_uSBfTg)

---

**← Previous** [Images, Containers and Registries](../03-images-containers-and-registries/README.md) | **Next →** [Docker CLI and Container Lifecycle](../05-docker-cli-and-container-lifecycle_commands/README.md)
