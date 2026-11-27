
---
title: Docker Resource and Health Troubleshooting
source: https://docs.docker.com/engine/containers/resource_constraints/
category: docker_troubleshooting
technology: docker
document_type: official_documentation_summary
---

# Docker Resource and Health Troubleshooting

## Overview

Docker containers consume resources such as CPU and memory from the host machine.

Docker provides resource constraints to control how much CPU and memory a container can use.

Docker also supports health checks to determine whether an application inside a container is functioning correctly.

## 1. Monitoring Container Resource Usage

### Check Container Statistics

Command:

```bash
docker stats
```

Purpose:

Displays live resource usage statistics for running containers.

Important metrics include:

- CPU percentage
- Memory usage and limit
- Memory percentage
- Network input and output
- Block input and output
- Number of processes

To inspect a particular container:

```bash
docker stats <container-name>
```

### Inspect Container Configuration

Command:

```bash
docker inspect <container-name>
```

Purpose:

Displays detailed information about the container configuration and state.

## 2. Memory Constraints

Docker supports memory limits to prevent a container from consuming excessive memory.

### Set a Memory Limit

Command:

```bash
docker run -d -m 512m nginx
```

Purpose:

Restricts the container's memory usage to 512 MB.

### Understand Memory Limits

Docker supports:

- Hard memory limits: Restrict the maximum memory a container can use.
- Soft memory reservations: Specify a memory threshold that takes effect under memory contention.

### Common Memory Problems

1. Application memory leaks.
2. Memory-intensive operations.
3. Memory limits configured too low.
4. Host machine running out of memory.
5. Excessive memory consumption by application processes.

## 3. CPU Constraints

Docker allows CPU resource usage to be restricted.

### Set CPU Limit

Command:

```bash
docker run -d --cpus="1.5" nginx
```

Purpose:

Limits the container to using at most 1.5 CPUs.

### Common CPU Problems

1. Application consuming excessive CPU.
2. CPU-intensive operations.
3. Incorrect CPU constraints.
4. Multiple containers competing for available CPU resources.

## 4. Docker Health Checks

A Docker health check tests whether an application inside a container is functioning correctly.

A container can be running while its application is unhealthy.

Docker supports the HEALTHCHECK instruction in a Dockerfile.

Example:

```dockerfile
FROM nginx:alpine

HEALTHCHECK --interval=30s --timeout=10s --retries=3 \
  CMD wget -qO- http://localhost/ || exit 1
```

Purpose:

Periodically checks whether the web server responds to an HTTP request.

### Health Check Statuses

| Status | Meaning |
|---|---|
| starting | Health check has not yet completed successfully |
| healthy | Health check is passing |
| unhealthy | The configured number of consecutive health checks has failed |

### Important Health Check Options

| Option | Purpose |
|---|---|
| --interval | Time between health checks |
| --timeout | Maximum time allowed for a health check |
| --start-period | Initial period during which failures do not count towards the retry limit |
| --retries | Consecutive failures required to mark the container unhealthy |

## 5. Troubleshooting Steps

### Step 1: Check Running Containers

```bash
docker ps
```

Purpose:

Displays running containers and their status.

### Step 2: Monitor Resource Usage

```bash
docker stats
```

Purpose:

Identifies containers consuming excessive CPU or memory.

### Step 3: Inspect Container Logs

```bash
docker logs <container-name>
```

Purpose:

Helps identify application errors and unexpected behaviour.

### Step 4: Inspect Health Status

```bash
docker inspect --format='{{.State.Health.Status}}' <container-name>
```

Purpose:

Displays the container's health status when a health check is configured.

### Step 5: Inspect Health Check History

```bash
docker inspect <container-name>
```

Purpose:

Inspect the State.Health section to view health-check results and recent failures.

### Step 6: Review Resource Constraints

Check the container's configured memory and CPU limits.

Compare the configured limits with the application's actual resource requirements.

## 6. Troubleshooting Recommendations

1. Monitor CPU and memory usage using docker stats.
2. Investigate applications consuming excessive resources.
3. Verify memory and CPU constraints.
4. Review application logs.
5. Configure health checks for important services.
6. Inspect health-check history when a container becomes unhealthy.
7. Adjust resource limits based on application requirements.

## Important Concepts

### Running vs Healthy

A running container means its main process is running.

A healthy container means its configured health check is passing.

These are different states.

### Resource Constraints vs Resource Monitoring

- Resource constraints control the resources available to a container.
- Resource monitoring measures how much of those resources the container is using.

## Sources

Docker resource constraints:

https://docs.docker.com/engine/containers/resource_constraints/

Docker container statistics:

https://docs.docker.com/reference/cli/docker/container/stats/

Docker runtime metrics:

https://docs.docker.com/engine/containers/runmetrics

Docker HEALTHCHECK instruction:

https://docs.docker.com/reference/dockerfile/#healthcheck
