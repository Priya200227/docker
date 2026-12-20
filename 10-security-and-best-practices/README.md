# Docker Security and Best Practices

> [!NOTE]
>
> **Section:** Docker - Security and Best Practices
>
> **Purpose:** Apply least privilege, non-root users, secret handling, trusted images, resource limits, healthchecks and controlled network exposure.

[← Back to Docker Repository](../README.md)

Docker packages and isolates processes, but a container is not automatically a secure sandbox. Security depends on the image, user, privileges, mounts, secrets, network exposure and host configuration.

<figure>
  <img src="../assets/diagrams/09-docker-security-checklist.svg" alt="Docker security checklist: trusted base, non-root, secret handling, least privilege, scanning and healthchecks" width="100%">
</figure>

## 1. Use trusted and maintained base images

- Prefer official or otherwise trusted images.
- Pin an intentional version tag rather than relying on `latest`.
- Keep the base image and packages updated.
- Use a slim/minimal image when it supports the application requirements.
- Understand that a tag can move; use a digest when exact image identity is required.

A small image is not automatically a secure image. It still needs patching and scanning.

## 2. Pin and lock application dependencies

Your Docker image installs Python packages such as FastAPI, Uvicorn and SQLAlchemy. Avoid installing unconstrained versions that may resolve differently each time you rebuild.

- **Pinning** means choosing an explicit version for a dependency instead of allowing any compatible/latest version.
- **Locking** means recording the exact resolved versions of direct and transitive dependencies (and, where supported, package hashes) in a lockfile.
- Commit the lockfile to Git and install from it during the image build. This makes rebuilds more repeatable across machines and over time.

For example, a project using `uv` can keep a `uv.lock` file:

```bash
uv lock          # resolve and write the lockfile
uv sync --locked # install only if the lockfile is already up to date
```

The Docker build should copy the project dependency files and lockfile before copying frequently changed application code. This also helps Docker reuse the dependency-installation cache.

**Important:** a locked version is not automatically a safe version. Review and update dependencies when security fixes are released, then rebuild and test the image.

## 3. Do not run the application as root

Create a non-root user and switch to it:

```dockerfile
RUN groupadd --system app \
    && useradd --system --gid app --create-home app

COPY --chown=app:app . /app
USER app
```

Ensure writable directories are owned by the application user. Do not use `USER` without checking that the application can still read its files and write only where necessary.

## 4. Keep secrets out of images

Never bake secrets into:

- Dockerfile `ENV`.
- Dockerfile `ARG`.
- Source code.
- Files copied into an image.
- Public registry tags or build logs.

Why? A person with access to an image may inspect its layers and metadata.

For local development, a git-ignored `.env` file is convenient. For builds that need a credential temporarily, use BuildKit secret mounts. For runtime production secrets, use the deployment platform's secrets facility.

References: [Docker build secrets](https://docs.docker.com/build/building/secrets/).

## 5. Apply least privilege

- Avoid `--privileged` unless there is a narrowly justified need.
- Do not mount the Docker socket into an application container unless you understand the host-level control this can grant.
- Avoid unnecessary Linux capabilities.
- Do not mount the host filesystem broadly.
- Make mounts read-only when the application only needs to read.
- Consider a read-only container root filesystem when the application supports it.
- Consider rootless Docker where appropriate.

## 6. Limit resource use

Containers are not automatically capped at a fixed amount of CPU or memory.

Example:

```bash
docker run -d \
  --name limited-api \
  --memory 512m \
  --cpus 1.5 \
  my-api:1.0
```

Set limits based on measurement and workload needs. Too-low limits can cause crashes or out-of-memory termination.

## 7. Add meaningful healthchecks

A process can be running while the service is unable to serve useful requests.

Good healthchecks test an important capability, such as:

- Does the HTTP health endpoint respond?
- Can the API reach a required database?
- Is a required dependency ready?

Do not make an expensive healthcheck that overloads the service. Decide whether the check measures liveness or readiness and what your orchestrator does with the result.

## 8. Keep the build context clean

Use `.dockerignore` to exclude:

```text
.git
.venv
__pycache__
.pytest_cache
.env
.env.*
*.pem
*.key
```

Only include the exclusions that match your project. Do not accidentally exclude files the Dockerfile needs.

## 9. Scan and verify images

Image scanning can find known vulnerable packages. It is one input to risk management, not proof that an image is safe.

Useful topics to learn:

- Vulnerability scanning (for example, Docker Scout).
- Software Bill of Materials (SBOM).
- Image signatures/provenance.
- Base-image patch cadence.
- Rebuilding when dependencies or base images change.

## 10. Do not expose internal services unnecessarily

In a Compose stack, publish only the ports that host users or external clients need.

For a typical local stack:

- Publish FastAPI on the host.
- Keep PostgreSQL and Redis on the internal Compose network unless direct host access is intentionally needed.

Use network boundaries and authentication, not obscurity, as security controls.

## Security checklist

- [ ] Trusted, versioned base image.
- [ ] Application process runs as non-root.
- [ ] No secrets baked into image or source.
- [ ] `.env` is ignored by Git and Docker build context.
- [ ] No unnecessary privileged mode/capabilities.
- [ ] No unnecessary host mounts or published ports.
- [ ] Resource limits considered.
- [ ] Healthcheck verifies real service health.
- [ ] Image and dependencies are scanned/updated.
- [ ] Logs do not expose credentials or sensitive information.

## References

- [Docker Engine security](https://docs.docker.com/engine/security/)
- [Rootless mode](https://docs.docker.com/engine/security/rootless/)
- [Docker build secrets](https://docs.docker.com/build/building/secrets/)
- [Docker build best practices](https://docs.docker.com/build/building/best-practices/)
- [Resource constraints](https://docs.docker.com/engine/containers/resource_constraints/)
- ByteMonk - [Docker in 2026: non-root containers, healthchecks and hardened images](https://youtu.be/aaIw2cXRjEc?si=i8ZhSp7XKtpUbO6r)

---

**← Previous** [Dockerizing Python and FastAPI with PostgreSQL](../09-dockerizing-python-fastapi_project/README.md) | **Next →** [Docker Troubleshooting and Command Cheatsheet](../11-troubleshooting-and-cheatsheet/README.md)
