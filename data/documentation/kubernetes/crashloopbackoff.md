
---
title: CrashLoopBackOff Troubleshooting
source: https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/
category: kubernetes_troubleshooting
technology: kubernetes
document_type: official_documentation_summary
---

# CrashLoopBackOff Troubleshooting

## Overview

CrashLoopBackOff is a status that may appear when a container inside a Pod repeatedly fails to start or exits after starting.

Kubernetes attempts to restart the failed container. When failures continue, Kubernetes applies an exponential backoff delay between restart attempts.

## How CrashLoopBackOff Works

The restart process follows these steps:

1. Initial crash: Kubernetes attempts to restart the container based on the Pod's restart policy.
2. Repeated crashes: Kubernetes increases the waiting time between subsequent restart attempts.
3. CrashLoopBackOff: This indicates that the backoff delay is currently active.
4. Backoff reset: If the container runs successfully for 10 minutes, Kubernetes resets the backoff timer.

## Restart Backoff Behaviour

The default restart delay follows an exponential backoff pattern:

| Restart Attempt | Waiting Time |
|---|---|
| First retry | 10 seconds |
| Second retry | 20 seconds |
| Third retry | 40 seconds |
| Further retries | Continues increasing |
| Maximum delay | 300 seconds (5 minutes) |

The backoff mechanism prevents a failing container from continuously restarting and overloading the system.

## Common Causes

CrashLoopBackOff can occur because of:

1. Application errors that cause the container to exit.
2. Configuration errors, such as incorrect environment variables or missing configuration files.
3. Resource constraints, where the container does not have enough memory or CPU.
4. Health checks failing because the application does not start serving within the expected time.
5. Liveness or startup probes returning a failure result.

## Troubleshooting Steps

### 1. Check Container Logs

Command:

```bash
kubectl logs <pod-name>
```

Purpose:

Displays container logs to help identify application errors causing the crashes.

### 2. Inspect Pod Details and Events

Command:

```bash
kubectl describe pod <pod-name>
```

Purpose:

Displays container states and Pod events that may reveal configuration or resource-related issues.

### 3. Review Configuration

Check whether:

- Environment variables are configured correctly.
- Required configuration files are available.
- Mounted volumes are configured correctly.
- Required external resources are accessible.

### 4. Check Resource Limits

Verify that the container has sufficient CPU and memory resources.

Insufficient resources can prevent an application from starting properly.

### 5. Investigate Application Errors

Review the application code and its logs for bugs or misconfigurations.

Running the container image locally or in a development environment can help identify application-specific issues.

## Important Kubernetes Concepts

### restartPolicy

A Pod has a `restartPolicy` field that determines how Kubernetes handles terminated containers.

Possible values:

| Policy | Behaviour |
|---|---|
| Always | Restarts the container after any termination |
| OnFailure | Restarts only when the container exits with an error |
| Never | Does not automatically restart the terminated container |

The default value is `Always`.

## Source

Official Kubernetes documentation:

https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/
