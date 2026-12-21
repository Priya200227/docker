# Docker Networking

> [!NOTE]
>
> **Section:** Docker - Networking
>
> **Purpose:** Understand how containers communicate, what bridge/host/none networking means, how port publishing works and why containers use service names instead of localhost.

[← Back to Docker Repository](../README.md)

## 1. Why containers need networks

Containers often need to communicate with a browser or API client, a database, another application container or an external API. Docker networking provides connections between containers, the host and external networks.

## 2. The three network drivers to know

| Driver | Simple meaning | When you might use it |
|---|---|---|
| `bridge` | Containers connect through a private network on one Docker host. | Normal local applications and Compose projects. |
| `host` | On supported Linux setups, the container shares the host network namespace. | A special case when host networking is required. |
| `none` | Disables normal network connectivity for the container. | A container that should not have normal network access. |

A standard Docker Engine setup includes built-in networks named `bridge`, `host` and `none`. You can see them, along with networks you create, using `docker network ls`. For your own multi-container application, create a user-defined bridge such as `app-net`.

<figure><img src="./docker-network-drivers.svg" alt="Docker bridge, host and none network driver comparison" width="100%"></figure>

## 3. Create a bridge network

```bash
docker network create app-net
docker run -d --name web --network app-net nginx:alpine
docker network ls
docker network inspect app-net
```

| Command | Explanation |
|---|---|
| `docker network create app-net` | Creates a user-defined bridge network named `app-net`. |
| `docker run -d --name web --network app-net nginx:alpine` | Starts Nginx in the background and connects it to `app-net`. |
| `docker network ls` | Lists Docker networks. |
| `docker network inspect app-net` | Shows details and connected containers for the network. |

Containers attached to the same user-defined bridge can communicate. Docker also provides name-based discovery on user-defined bridge networks.

## 4. Port publishing: host port vs container port

**Docker does not automatically publish a container port to your host. You must explicitly publish it.**

Example:

```bash
docker run -d --name web -p 8080:80 nginx:alpine
```

The syntax is:

```text
-p HOST_PORT:CONTAINER_PORT
```

- Host port: `8080` - the port your browser connects to on the host.
- Container port: `80` - the port Nginx listens on inside the container.
- `-p` asks Docker to forward traffic from the host port to the container port.

Open `http://localhost:8080` in your browser.

<figure><img src="./docker-port-publishing.svg" alt="Host port 8080 is published and forwarded to port 80 inside the Nginx container" width="100%"></figure>

> [!IMPORTANT]
>
> Dockerfile `EXPOSE 80` documents the intended container port. It does not publish a host port. The `-p` option (or Compose `ports`) publishes the port.

## 5. localhost inside a container

`localhost` always refers to the same network environment where the process is running.

- Inside the API container, `localhost` means the API container itself.
- It does not automatically mean the host computer.
- It does not mean another container.

In Docker Compose, if the database service is named `db`, the API connects to `db:5432`. Here, `db` is the Compose service name and `5432` is PostgreSQL's container port.

## 6. Bind the application to 0.0.0.0

For a containerized FastAPI app, use:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

- `--host 0.0.0.0` tells Uvicorn to listen on all container network interfaces.
- `--port 8000` selects the port inside the container.
- Then publish that port, for example with `-p 8000:8000`.

If the app listens only on `127.0.0.1` inside the container, forwarded traffic may not reach it.

## 7. What happens underneath?

On a common Linux bridge path:

1. The container has its own network namespace and network interface, often called `eth0`.
2. A virtual Ethernet pair connects the container to the host bridge.
3. The bridge forwards traffic between containers on that network.
4. The host can use NAT for outbound traffic.
5. Published ports create a forwarding path from a host port to a container port.

The exact implementation can differ across Linux, Docker Desktop and rootless networking.

<figure><img src="../assets/diagrams/11-linux-bridge-networking-under-the-hood.svg" alt="Three Docker bridge traffic paths: inbound published port, outbound internet access and internal container communication" width="100%"></figure>

For a simpler overview of how a client reaches an API and database:

<figure><img src="../assets/diagrams/06-docker-networking-flow.svg" alt="Browser reaches the API through a published host port while API and database communicate over an internal bridge network" width="100%"></figure>

## Quick self-check

1. What is the difference between bridge, host and none?
2. What does `-p 8080:80` mean?
3. Does `EXPOSE` publish a port?
4. Why does the API container use `db:5432` instead of `localhost:5432`?
5. Why should a containerized API listen on `0.0.0.0`?

## References

- [Docker network drivers](https://docs.docker.com/engine/network/drivers/)
- [Docker bridge networks](https://docs.docker.com/engine/network/drivers/bridge/)
- [Compose networking](https://docs.docker.com/compose/how-tos/networking/)
- KodeKloud - [How Docker Networking Actually Works](https://youtu.be/W7X6u2BGVRY)
- Ansh Lamba - [Docker Tutorial (Data Domain Edition)](https://youtu.be/nAHx_uSBfTg)

---

**← Previous** [Docker Storage](../06-docker-storage/README.md) | **Next →** [Docker Compose](../08-docker-compose/README.md)
