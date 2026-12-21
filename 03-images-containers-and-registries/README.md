# Images, Containers and Registries

> [!NOTE]
>
> **Section:** Docker - Images, Containers and Registries
>
> **Purpose:** Understand what an image and container are, how image layers work, what tags identify, and how to pull and publish images through a registry.

[← Back to Docker Repository](../README.md)

## 1. Docker image

A Docker image is a packaged template used to create containers. It contains the application's user-space files, dependencies and startup configuration. A Python API image may contain a base filesystem, Python, installed packages, application code and a default startup command.

An image is treated as a read-only template when a container uses it.

## 2. Docker container

A container is an instance created from an image. When Docker creates a container, it adds a separate writable layer above the image's read-only layers.

- Image layers can be shared by containers created from the same image.
- Each container has its own writable layer.
- Changes in one container's writable layer do not change the original image.
- Removing a container removes its writable layer. Persistent data should be stored in a volume or bind mount.

<figure><img src="../assets/diagrams/03-image-container-layers.svg" alt="Read-only image layers shared by two containers, each with its own writable layer" width="100%"></figure>

## 3. Image vs container

| Image | Container |
|---|---|
| Packaged template | Instance created from an image |
| Built or pulled | Created and started |
| Read-only image layers | Image layers plus a writable layer |
| One image can create many containers | Each container has its own state |

## 4. Image names and tags

An image reference commonly looks like:

```text
docker.io/library/python:3.12-slim
```

- Registry: `docker.io`.
- Namespace: `library`.
- Image name: `python`.
- Tag: `3.12-slim`.

A tag is a human-readable label that points to an image version. It is not the image itself.

Examples: `python:3.12-slim`, `postgres:16-alpine` and `my-api:1.0`.

If you omit a tag, Docker commonly uses `latest`. That is only a label; it does not guarantee that the image is the newest version.

## 5. Registries and Docker Hub

A registry stores and distributes Docker images. Docker Hub is a commonly used public registry. You can also use private registries.

### Download an image

```bash
docker pull python:3.12-slim
```

`docker pull` downloads the named image from its registry to your local image store.

### Publish your own image

Assume you have already built an image named `my-api:1.0`.

```bash
docker login
docker tag my-api:1.0 YOUR_USERNAME/my-api:1.0
docker push YOUR_USERNAME/my-api:1.0
```

| Command | Explanation |
|---|---|
| `docker login` | Authenticates your Docker CLI with Docker Hub or the selected registry. |
| `docker tag my-api:1.0 YOUR_USERNAME/my-api:1.0` | Adds a registry-ready name to the local image. Replace `YOUR_USERNAME` with your Docker Hub username. |
| `docker push YOUR_USERNAME/my-api:1.0` | Uploads that tagged image to your registry account. |

> [!IMPORTANT]
> 
> Build the image first, tag it with your registry username, log in, and then push it. Never include passwords or API keys in an image.

### Complete Docker Hub publishing workflow

1. Create a Docker Hub account and a repository under your username. Choose public or private visibility.
2. Build the image from the folder containing the Dockerfile.
3. Log in to Docker Hub from the terminal.
4. Tag the local image using the Docker Hub username/repository/tag format.
5. Push the tagged image, then verify its tag in Docker Hub.

<figure><img src="./publish-image-to-docker-hub.svg" alt="Build, log in, tag and push a Docker image to Docker Hub" width="100%"></figure>

Commands for the complete workflow:

```bash
docker build -t my-api:1.0 .
docker login
docker tag my-api:1.0 YOUR_USERNAME/my-api:1.0
docker push YOUR_USERNAME/my-api:1.0
```

On another machine, download the same image with `docker pull YOUR_USERNAME/my-api:1.0`. Replace `YOUR_USERNAME` with your Docker Hub namespace. The tag operation gives the local image its registry destination name; it does not rebuild the image.

## Quick self-check

1. What is the difference between an image and a container?
2. Why does each container get its own writable layer?
3. Can multiple containers use the same image?
4. What does an image tag identify?
5. What is the difference between `docker pull` and `docker push`?

## References

- [What is an image? - Docker Docs](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-an-image/)
- [What is a container? - Docker Docs](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/)
- [Docker Hub](https://hub.docker.com/)
- [Docker image reference](https://docs.docker.com/reference/cli/docker/image/)
- Apna College - [Docker Tutorial for Beginners - Complete One Shot](https://youtu.be/exmSJpJvIPs)
- Ansh Lamba - [Docker Tutorial (Data Domain Edition)](https://youtu.be/nAHx_uSBfTg) · [Companion repository](https://github.com/anshlambagit/Docker_Tutorial)

---

**← Previous** [Docker Engine and Architecture](../02-docker-engine-and-architecture/README.md) | **Next →** [Dockerfile and Image Building](../04-dockerfile-and-image-building/README.md)
