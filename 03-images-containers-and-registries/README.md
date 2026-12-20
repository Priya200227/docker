# Images, Containers and Registries

> [!NOTE]
>
> **Section:** Docker - Images, Containers and Registries
>
> **Purpose:** Understand image layers, container writable layers, image tags, registries and the image/container lifecycle.

[← Back to Docker Repository](../README.md)

## 1. Docker image

A Docker image is a packaged, layered filesystem plus metadata used to create containers. It commonly includes:

- Base user-space filesystem.
- Runtime (for example, Python).
- Installed dependencies.
- Application code.
- Default configuration and startup metadata.

An image is normally treated as an immutable template. The image's filesystem layers are read-only when used by a container. Do not confuse an image with the tag that names it: tags are movable references and can be updated to point at a different image.

## 2. Docker container

A container is a created instance of an image. When it starts, Docker adds a writable container layer above the image's read-only layers.

- Files created/changed in the container's writable layer belong to that container.
- Removing the container removes that writable layer.
- A named volume or bind mount stores data outside that layer and can outlive the container.

<figure>
  <img src="../assets/diagrams/03-image-container-layers.svg" alt="Read-only Docker image layers and per-container writable layer" width="100%">
</figure>

## 3. Image vs container

| Image | Container |
|---|---|
| Packaged template | Runtime instance |
| Built or pulled | Created from an image |
| Layered filesystem and metadata | Image layers plus a writable layer and runtime config |
| Can be used to create many containers | Has its own lifecycle and state |
| Referenced by repository/tag or digest | Referenced by name or ID |

## 4. Image names and tags

A common image reference looks like:

```text
registry.example.com/team/api:1.2
```

- Registry: `registry.example.com`.
- Namespace/owner: `team`.
- Repository/image: `api`.
- Tag: `1.2`.

Examples:

```bash
docker pull python:3.12-slim
docker build -t my-api:1.0 .
docker tag my-api:1.0 username/my-api:1.0
docker push username/my-api:1.0
```

> [!IMPORTANT]
> If you omit a tag, Docker generally uses `:latest`. The `latest` tag is only a conventional default label; it does not guarantee that the image is the newest version. Pin an intentional version tag (and use digests when exact content identity is required).

## 5. Registries

A registry stores and distributes images.

| Registry | Use |
|---|---|
| Docker Hub | Public and private Docker repositories |
| GitHub Container Registry (GHCR) | Images associated with GitHub accounts/orgs |
| Cloud registries (e.g. ECR, ACR, Artifact Registry) | Images integrated with a cloud provider |
| Private/self-hosted registry | Organization-controlled image distribution |

Typical workflow:

```bash
docker login
docker pull python:3.12-slim

docker build -t username/my-api:1.0 .
docker push username/my-api:1.0
```

Do not push credentials, `.env` files or private keys into an image or a public repository.

## 6. Container lifecycle

```bash
docker create --name demo nginx:alpine
docker start demo
docker stop demo
docker start demo
docker rm demo
```

A stopped container still exists. `docker stop` stops its main process; it does not remove the container. `docker rm` removes the container. `docker run --rm ...` automatically removes the container after it exits.

## 7. Quick commands

```bash
docker images                 # List local images
docker image inspect python:3.12-slim
docker history python:3.12-slim
docker ps                     # Running containers
docker ps -a                  # All containers, including stopped
docker run --rm hello-world
docker logs <container>
docker rm <container>
docker rmi <image>
```

## Quick self-check

1. What is the writable layer?
2. What happens to data written only to the container layer when the container is removed?
3. Can one image create multiple containers?
4. Is `:latest` guaranteed to mean newest?
5. What is the difference between `docker stop` and `docker rm`?

## References

- [What is an image?](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-an-image/)
- [What is a container?](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/)
- [Docker Hub](https://hub.docker.com/)
- [Docker image reference](https://docs.docker.com/reference/cli/docker/image/)
- Codebasics - [Introduction to Docker](../assets/Introduction-to-Docker.pdf)
- Apna College - [Docker Cheat Sheet, page 1](../assets/Docker-CheatSheet-ApnaCollege.pdf)
- Tech With Diego - [Docker in 4 Minutes](https://youtu.be/1fL54Q-wa54?si=bn0T0dBEuGuz5b10)

---

**← Previous:** [Docker Engine and Architecture](../02-docker-engine-and-architecture/README.md) | **Next →:** [Dockerfile and Image Building](../04-dockerfile-and-image-building/README.md)
