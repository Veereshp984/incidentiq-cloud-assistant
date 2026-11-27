
---
title: Docker Storage and Volume Troubleshooting
source: https://docs.docker.com/engine/storage/
category: docker_troubleshooting
technology: docker
document_type: official_documentation_summary
---

# Docker Storage and Volume Troubleshooting

## Overview

Docker containers have a writable filesystem layer. Data written directly into this layer is removed when the container is removed.

Docker provides storage mounts to persist data outside the container's writable layer.

## Types of Storage Mounts

### 1. Docker Volumes

Volumes are persistent storage locations created and managed by Docker.

They are useful for:
- Database storage.
- Application uploads.
- Persistent application data.
- Sharing data between containers.

### 2. Bind Mounts

Bind mounts connect a file or directory on the host machine to a path inside a container.

They are useful for:
- Sharing source code.
- Sharing configuration files.
- Accessing application files from both the host and container.

### 3. tmpfs Mounts

tmpfs mounts store temporary data in memory rather than permanently storing it on disk.

They are useful for temporary files and data that should not persist.

## Common Storage Problems

1. Application data disappears after container removal.
2. Incorrect host or container mount paths.
3. Permission errors when accessing mounted files.
4. Missing host directories.
5. Containers cannot write to read-only mounts.
6. Docker volume is missing or incorrectly configured.
7. Multiple containers are using unexpected storage locations.

## Troubleshooting Steps

### 1. List Docker Volumes

Command:

```bash
docker volume ls
```

Purpose:

Displays the volumes managed by Docker.

### 2. Inspect a Volume

Command:

```bash
docker volume inspect <volume-name>
```

Purpose:

Displays detailed information about a volume, including its driver and mountpoint.

### 3. Create a Volume

Command:

```bash
docker volume create my-volume
```

Purpose:

Creates a named volume for persistent storage.

### 4. Mount a Volume into a Container

Command:

```bash
docker run -d \
  --name my-container \
  --mount type=volume,src=my-volume,dst=/app/data \
  nginx
```

Purpose:

Mounts the named volume into the container at `/app/data`.

### 5. Inspect Container Mounts

Command:

```bash
docker inspect <container-name>
```

Purpose:

Displays container configuration.

Check the `Mounts` section to verify:

- Mount type.
- Source path or volume name.
- Destination path.
- Read/write permissions.

### 6. Use a Bind Mount

Command:

```bash
docker run -d \
  --name my-container \
  --mount type=bind,src=<host-path>,dst=/app/data \
  nginx
```

Purpose:

Shares a directory from the host machine with the container.

The host directory must exist when using the default `--mount` behaviour.

### 7. Configure a Read-Only Mount

Command:

```bash
docker run -d \
  --mount type=volume,src=my-volume,dst=/app/data,readonly \
  nginx
```

Purpose:

Mounts the volume without allowing the container to modify its contents.

## Volumes vs Bind Mounts

| Feature | Volume | Bind Mount |
|---|---|---|
| Managed by Docker | Yes | No |
| Storage location | Docker-managed directory | Host-selected path |
| Host file access | Less direct | Direct |
| Persistent after container removal | Yes | Yes |
| Suitable for database data | Yes | Possible |
| Suitable for source code sharing | Less common | Yes |

## Troubleshooting Recommendations

1. Verify that the required volume exists.
2. Inspect the volume configuration.
3. Check the source and destination mount paths.
4. Verify file and directory permissions.
5. Check whether the mount is read-only.
6. Confirm that the application is writing to the expected container path.
7. Avoid storing important persistent data only in the container writable layer.

## Important Commands

| Command | Purpose |
|---|---|
| docker volume ls | List volumes |
| docker volume create | Create a volume |
| docker volume inspect | Inspect a volume |
| docker volume rm | Remove a volume |
| docker volume prune | Remove unused volumes |
| docker inspect | Inspect container mounts |

## Source

Official Docker documentation:

https://docs.docker.com/engine/storage/

Volumes:

https://docs.docker.com/engine/storage/volumes/

Bind mounts:

https://docs.docker.com/engine/storage/bind-mounts/
