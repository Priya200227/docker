# Docker Security Basics

> [!NOTE]
>
> **Section:** Docker - Security Basics
>
> **Purpose:** Follow a few practical rules to avoid common mistakes with base images, application permissions and secrets.

[← Back to Docker Repository](../README.md)

Docker provides isolation, but a container is not automatically secure. Start with these three habits. More advanced security tools can wait until you have a real deployment to protect.

<figure><img src="../assets/diagrams/09-docker-security-checklist.svg" alt="Three Docker security basics: use trusted images, run as a non-root user and keep secrets outside the image" width="100%"></figure>

## 1. Use a known base image

Choose a trusted image and an intentional version, such as `python:3.12-slim`, instead of relying on the moving `latest` tag.

Keep the base image and application packages updated when you deliberately upgrade and test the application.

## 2. Do not put secrets inside an image

Do not hard-code database passwords or API keys into the Dockerfile:

```dockerfile
# Avoid this:
ENV DB_PASSWORD=my-password
```

Do not copy your real `.env` file into the image either.

For local development, use a Git-ignored `.env` file and pass its values to the container at runtime. The project in [Chapter 09](../09-dockerizing-python-fastapi_project/README.md) demonstrates this pattern.

## 3. Run the application as a non-root user

A container process should not use elevated permissions when it does not need them.

The project Dockerfile creates an application user and switches to it:

```dockerfile
RUN groupadd --system app && useradd --system --gid app --create-home app
USER app
```

- `RUN` creates the system group and user while building the image.
- `USER app` makes later container commands run as that user.

You do not need to learn Linux capabilities, rootless Docker or image-signing tools at this stage.

## Quick security checklist

- [ ] Use a trusted base image with an intentional version.
- [ ] Do not put real passwords or API keys in the Dockerfile.
- [ ] Do not copy a real `.env` file into the image.
- [ ] Keep `.env` out of Git.
- [ ] Run the application as a non-root user when practical.

## Quick self-check

1. Why should you avoid hard-coding a password in the Dockerfile?
2. Why is `latest` not a reliable version choice?
3. What does `USER app` change?

## References

- [Docker Engine security](https://docs.docker.com/engine/security/)
- [Docker build best practices](https://docs.docker.com/build/building/best-practices/)
- [FastAPI in Containers](https://fastapi.tiangolo.com/deployment/docker/)
- ByteMonk - [Docker Tutorial 2026](https://youtu.be/aaIw2cXRjEc)

---

**← Previous** [Dockerizing Python and FastAPI with PostgreSQL](../09-dockerizing-python-fastapi_project/README.md) | **Next →** [Docker Troubleshooting Basics](../11-troubleshooting-and-cheatsheet/README.md)
