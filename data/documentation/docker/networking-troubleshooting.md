
---
title: Docker Networking Troubleshooting
source: https://docs.docker.com/engine/network/
category: docker_troubleshooting
technology: docker
document_type: official_documentation_summary
---

# Docker Networking Troubleshooting

## Overview

Docker networking allows containers to communicate with each other, external services and networks.

Networking problems can prevent applications from accessing databases, APIs or other containers.

## Common Causes

1. Containers are connected to different Docker networks.
2. Incorrect port mapping.
3. The application is listening on the wrong port.
4. Incorrect container hostname or IP address.
5. DNS resolution problems.
6. Network isolation or firewall configuration.
7. The container is connected to the wrong network driver.

## Docker Network Drivers

| Driver | Purpose |
|---|---|
| bridge | Connects containers on the same Docker host |
| host | Shares the host's network stack |
| none | Disables container networking |
| overlay | Connects containers across multiple Docker hosts |
| macvlan | Makes containers appear as physical devices on the network |
| ipvlan | Provides control over container IP addressing |

## Troubleshooting Steps

### 1. List Docker Networks

Command:

```bash
docker network ls
```

Purpose:

Displays the Docker networks available on the host.

### 2. Inspect a Docker Network

Command:

```bash
docker network inspect <network-name>
```

Purpose:

Displays detailed network information, including connected containers and network configuration.

### 3. Check Container Network Configuration

Command:

```bash
docker inspect <container-name>
```

Purpose:

Displays container configuration, including network settings and IP addresses.

### 4. Create a User-Defined Network

Command:

```bash
docker network create my-network
```

Purpose:

Creates a custom bridge network.

Containers connected to the same user-defined bridge network can communicate using container names.

### 5. Connect a Container to a Network

Command:

```bash
docker network connect my-network <container-name>
```

Purpose:

Connects an existing container to a Docker network.

### 6. Check Port Mapping

Command:

```bash
docker port <container-name>
```

Purpose:

Displays the published port mappings for a container.

When starting a container, use the publish option:

```bash
docker run -d -p 8080:80 nginx
```

Here:

- 8080 is the host port.
- 80 is the container port.

Requests to the host's port 8080 are forwarded to port 80 inside the container.

### 7. Test Container Connectivity

Open a shell inside a running container:

```bash
docker exec -it <container-name> sh
```

Test connectivity to another container:

```bash
ping <target-container-name>
```

Note: The ping utility must be available inside the container.

## Default Bridge vs User-Defined Bridge

| Feature | Default Bridge | User-Defined Bridge |
|---|---|---|
| Automatic DNS resolution by container name | No | Yes |
| Container communication | By IP address | By IP address or name |
| Network isolation | Shared default network | Custom network isolation |
| Dynamic connection and disconnection | Limited | Supported |

## Troubleshooting Recommendations

1. Verify that the containers are running.
2. Check whether both containers belong to the expected network.
3. Inspect network configuration using docker network inspect.
4. Verify container names and IP addresses.
5. Check port mappings.
6. Confirm that the application is listening on the expected container port.
7. Investigate DNS and firewall configuration if connectivity still fails.

## Source

Official Docker documentation:

https://docs.docker.com/engine/network/

Network drivers:

https://docs.docker.com/engine/network/drivers/

Bridge network driver:

https://docs.docker.com/engine/network/drivers/bridge/
