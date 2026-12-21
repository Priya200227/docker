# Docker Networking

> [!NOTE]
>
> **Section:** Docker - Networking
>
> **Purpose:** Understand bridge networks, container DNS, host-to-container port publishing, outbound NAT and communication between application services.

[← Back to Docker Repository](../README.md)

## 1. Why containers need networks

A container can run an application process in isolation, but applications often need to communicate:

- A browser or API client needs to reach a web/API container.
- A FastAPI container needs to connect to PostgreSQL.
- An API may need Redis or another internal service.
- A container may need outbound access to the internet.

Docker networking provides virtual networks and rules for connecting containers to one another, to the host and to external systems.

<figure>
  <img src="../assets/diagrams/06-docker-networking-flow.svg" alt="Docker bridge networking, service DNS, port publishing and outbound NAT" width="100%">
  <figcaption>Inside a user-defined bridge/Compose network, containers reach services by name; published ports create a host-to-container path.</figcaption>
</figure>

## 2. Common network drivers

| Driver | Use | Beginner mental model |
|---|---|---|
| `bridge` | Common single-host networking | Containers on the same user-defined bridge can communicate |
| `host` | Container shares host network namespace (Linux) | No separate container network stack or port mapping |
| `none` | Disable container networking | No normal network connectivity |
| `overlay` | Multi-host/container orchestration networks | Connect services across Docker hosts when the environment supports it |

For most local Compose applications, the default user-defined bridge network is enough. Learn bridge networking first; do not start with overlay networking.

<figure>
  <img src="./docker-network-drivers.svg" alt="Comparison of Docker bridge, host, none and overlay network drivers" width="100%">
  <figcaption>Bridge is the usual starting point for single-host applications. Host shares the host network namespace, none disables normal networking, and overlay connects workloads across hosts.</figcaption>
</figure>

### **Driver selection:**
- **Bridge:** best default for containers communicating on one Docker host.
- **Host:** shares the host network namespace on supported Linux setups; normal port publishing is not used.
- **None:** disables normal container networking (loopback remains).
- **Overlay:** provides multi-host networking, commonly used with Swarm services.

## 3. User-defined bridge networking

Create a network and run two containers on it:

```bash
docker network create app-net

docker run -d --name web --network app-net nginx:alpine
docker run --rm --network app-net busybox nslookup web
```

Containers on the same user-defined bridge can resolve one another by container name. Prefer this over hard-coding container IP addresses because container IPs can change when containers are recreated.

Inspect the network:

```bash
docker network ls
docker network inspect app-net
docker network connect app-net <container>
docker network disconnect app-net <container>
```

## 4. Port publishing: host port vs container port

```bash
docker run -d --name web -p 8080:80 nginx:alpine
```

The syntax is:

```text
-p HOST_PORT:CONTAINER_PORT
```

- Host port: `8080` - where the host/browser connects.
- Container port: `80` - where Nginx listens inside its container.

Now open `http://localhost:8080` on the host.

**EXPOSE is not port publishing.** Dockerfile `EXPOSE 80` documents the intended container port. The `-p` option (or Compose `ports`) publishes a port.

## 5. localhost inside a container

This is one of the most important Docker networking rules:

- `localhost` inside a container means that same container.
- It does not automatically mean the host machine or another container.
- In Compose, connect to another service using its service name and container port.

For example, in a Compose project with services `api` and `db`:

```text
API container -> db:5432
```

Do not use `localhost:5432` from the API container to reach the database container.

If a container needs to reach a service running on the host, Docker Desktop commonly supports `host.docker.internal`; Linux Engine setups may need explicit host-gateway configuration.

## 6. Bind the application to 0.0.0.0

A web server listening only on `127.0.0.1` inside the container may accept connections only from that container's loopback interface.

For a containerized FastAPI application, use:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Then publish a host port:

```bash
docker run -p 8000:8000 my-api:1.0
```

- `0.0.0.0`: listen on all container interfaces.
- `127.0.0.1`: listen only on container loopback.
- `-p 8000:8000`: forward host port 8000 to container port 8000.

## 7. What happens underneath? (high-level)

On common Linux bridge networking paths:

1. The container has a network namespace and interface (often named `eth0`).
2. A virtual Ethernet pair connects the container interface to a host-side bridge.
3. Containers on the same bridge can communicate through that bridge.
4. Outbound traffic can be translated (NAT/masquerading) by the host.
5. Published ports add forwarding rules that allow traffic to reach a container port.

The exact implementation can differ across Docker Desktop, Linux and networking modes. Learn the conceptual path first; then inspect the current host implementation.


<figure>
  <img src="../assets/diagrams/11-linux-bridge-networking-under-the-hood.svg" alt="Linux Docker bridge networking showing container network namespaces, eth0 interfaces, virtual Ethernet pairs, bridge switching, host NAT and published-port forwarding" width="100%">
  <figcaption>High-level Linux networking path: veth pairs connect container interfaces to the bridge; host packet rules handle outbound masquerading and published-port forwarding. Exact implementation varies by platform and network mode.</figcaption>
</figure>

### Read the diagram in three paths

1. **Inbound published traffic:** browser → host port 8080 → host forwarding/DNAT rules → Docker bridge → host-side veth → container `eth0` → application listening on `0.0.0.0:8000`.
2. **Outbound traffic:** application → container `eth0` → veth pair → bridge → host masquerading/SNAT → host network interface → Internet.
3. **Container-to-container traffic:** containers on the same user-defined bridge communicate through that bridge. In Compose, service-name DNS (for example, `db`) resolves the destination container; publishing a host port is not required for this internal connection.

The drawing represents a common Linux bridge setup. Docker Desktop adds a VM boundary, and firewall backends/rootless networking can change the plumbing.

## Quick self-check

1. Why does `localhost` from the API container not reach the DB container?
2. What does `-p 8080:80` mean?
3. Why does a server need to bind to `0.0.0.0` inside a container?
4. What benefit does a user-defined bridge provide over hard-coded container IPs?
5. Does `EXPOSE` publish a host port?

## References

- [Docker network drivers](https://docs.docker.com/engine/network/drivers/)
- [Docker bridge networks](https://docs.docker.com/engine/network/drivers/bridge/)
- [Compose networking](https://docs.docker.com/compose/how-tos/networking/)
- KodeKloud - [How Docker Networking Actually Works](https://youtu.be/W7X6u2BGVRY)
- Ansh Lamba - [Docker Tutorial, networking and microservices project](https://youtu.be/nAHx_uSBfTg?si=Q2LEJ3WT9_sAtcnd)

---

**← Previous** [Volumes and Storage](../06-volumes-and-storage/README.md) | **Next →** [Docker Compose](../08-docker-compose/README.md)
