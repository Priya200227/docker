# Docker Networking

> [!NOTE]
>
> **Section:** Docker - Networking
>
> **Purpose:** Understand how containers communicate, what bridge/host/none networking means, how port publishing works and why containers use service names instead of localhost.

[← Back to Docker Repository](../README.md)

## 1. Why containers need networks

Containers often need to communicate with a browser or API client, a database, another application container or an external API. Docker networking provides connections between containers, the host and external networks.

## 2. Docker's built-in networks and drivers

On a standard Docker Engine installation, `docker network ls` shows three built-in networks:

```bash
docker network ls
```

| Network name | Driver shown by Docker | Simple meaning |
|---|---|---|
| `bridge` | `bridge` | Default private bridge network on one Docker host. |
| `host` | `host` | Uses the host network namespace on supported Linux systems. |
| `none` | `null` | Disables normal external/container network connectivity. |

The `none` network's driver is displayed as `null` in the CLI output. `none` is the network name; `null` is the driver label shown in the list.

A **network driver** defines how a Docker network provides connectivity. The network is the named network object; the driver supplies its networking behaviour.

<figure><img src="./docker-network-drivers.svg" alt="Docker built-in bridge, host and none networks and their network drivers" width="100%"></figure>

### Bridge

- The `bridge` driver connects containers through a private virtual network on one Docker host.
- When you create a network without specifying a driver, Docker uses `bridge` by default.
- For your own application, a **user-defined bridge** is generally better than relying on the default bridge.
- Containers on a user-defined bridge can discover each other by container name. They do not need published host ports to communicate with each other.

### Host

- On supported Linux systems, the container shares the host's network namespace.
- It does not get a separate container network IP in this mode.
- Port publishing with `-p` is not used in host network mode.

### None

- The container is isolated from normal external networking.
- It has loopback networking for communication within itself.
- Use this only when the container does not need normal network access.

Overlay, macvlan and other drivers exist, but they are not needed for your current single-machine Docker and Compose learning.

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

### Network creation workflow

```bash
docker network create --driver bridge app-net
docker run -d --name db --network app-net postgres:16-alpine
docker run -d --name api --network app-net -p 8000:8000 my-api:1.0
docker network inspect app-net
```

- First create the network.
- Start each container with `--network app-net` so both join the same network.
- The API can reach the database at `db:5432` by its container name and database container port.
- Publish the API port only because a browser/host client needs to reach it. The database does not need a published host port for API-to-database traffic.

The database command above illustrates the network attachment; a real PostgreSQL container also needs its required environment variables and persistent storage.

<figure><img src="./network-creation-workflow.svg" alt="Create a user-defined bridge network, connect API and database containers and inspect the network" width="100%"></figure>

### Attach an existing container

```bash
docker network connect app-net existing-container
docker network disconnect app-net existing-container
```

- `docker network connect` attaches an existing container to the network.
- `docker network disconnect` detaches it.

To remove an unused custom network, use `docker network rm app-net`. To remove all unused custom networks, use `docker network prune`; inspect first because containers cannot use a network after it is removed.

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

`-d` and `-p` are different flags: `-d` runs detached, while `-p` publishes a host port. The compact `-dp` form combines them; it is shorthand for `-d -p`, not a separate networking mode.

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
