
---
title: OOMKilled Troubleshooting
source: https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
category: kubernetes_troubleshooting
technology: kubernetes
document_type: official_documentation_summary
---

# OOMKilled Troubleshooting

## Overview

OOMKilled means a container was terminated because the system's out-of-memory mechanism killed a process due to memory pressure.

A common reason is that the container attempted to use more memory than its configured memory limit.

## Understanding Memory Requests and Limits

Kubernetes provides two important memory settings:

### Memory Request

- Used by the Kubernetes scheduler when selecting a Node for a Pod.
- Represents the amount of memory requested for the container.
- Helps Kubernetes determine whether a Node has sufficient resources for scheduling.

### Memory Limit

- Defines the maximum memory a container is allowed to use.
- Enforced by the operating system's kernel.
- Exceeding the limit can cause the container to be terminated through an OOM kill.

## Common Causes

1. Application memory leaks.
2. High memory consumption during application execution.
3. Memory limits configured too low for the workload.
4. Memory-intensive operations that exceed available resources.
5. Memory pressure on the Kubernetes Node.

## How to Identify OOMKilled

### 1. Inspect Pod Details

Command:

```bash
kubectl describe pod <pod-name>
```

Look for:

- Last State: Terminated
- Reason: OOMKilled
- Exit Code: 137
- Restart Count

These details can help identify whether a container was terminated due to an out-of-memory condition.

### 2. Inspect Pod Status

Command:

```bash
kubectl get pods
```

Purpose:

Displays the current status of Pods and their restart counts.

### 3. Inspect Pod Configuration

Command:

```bash
kubectl get pod <pod-name> -o yaml
```

Purpose:

Allows engineers to inspect the Pod configuration, including memory requests and limits.

### 4. Inspect Node Details

Command:

```bash
kubectl describe nodes
```

Purpose:

Displays Node information, including resource capacity, allocated resources and relevant events.

## Troubleshooting Recommendations

1. Review application logs and identify memory-intensive operations.
2. Investigate possible memory leaks in the application.
3. Compare actual memory usage with the configured memory limit.
4. If the application legitimately requires more memory, consider increasing its memory limit.
5. Configure appropriate memory requests and limits based on workload requirements.

## Important Kubernetes Concepts

### OOMKilled vs CrashLoopBackOff

OOMKilled describes why a container was terminated due to an out-of-memory condition.

CrashLoopBackOff describes a restart backoff state after repeated container failures.

A container repeatedly terminated by OOM kills may eventually enter CrashLoopBackOff.

## Source

Official Kubernetes documentation:

https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
