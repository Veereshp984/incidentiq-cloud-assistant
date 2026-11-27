
---
title: Kubernetes Service Connection Issues
source: https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/
category: kubernetes_troubleshooting
technology: kubernetes
document_type: official_documentation_summary
---

# Kubernetes Service Connection Issues

## Overview

A Kubernetes Service provides network access to a set of backend Pods.

Sometimes an application cannot communicate with a Service or receives no response when trying to access it.

This can happen because of incorrect Service configuration, missing endpoints, unhealthy Pods, DNS problems or networking issues.

## Common Causes

1. The Kubernetes Service does not exist.
2. The Service selector does not match the Pod labels.
3. The Service targetPort does not match the application's listening port.
4. Backend Pods are not running or are not ready.
5. DNS resolution is failing.
6. The application is not listening on the expected port.
7. kube-proxy or the cluster networking implementation is not forwarding traffic correctly.

## Troubleshooting Steps

### 1. Verify That the Service Exists

Command:

```bash
kubectl get svc <service-name>
```

Purpose:

Checks whether the requested Kubernetes Service exists.

If the Service does not exist, verify its name and namespace and create it if necessary.

### 2. Check Whether Backend Pods Are Running

Command:

```bash
kubectl get pods
```

Purpose:

Displays Pod status, readiness and restart counts.

Verify that the Pods expected to serve the application are running and ready.

### 3. Inspect Service Configuration

Command:

```bash
kubectl get service <service-name> -o yaml
```

Purpose:

Displays the Service configuration.

Verify:

- Service selector
- Service port
- Target port
- Protocol

The Service selector must match the labels on the backend Pods.

### 4. Check EndpointSlices

Command:

```bash
kubectl get endpointslices -l kubernetes.io/service-name=<service-name>
```

Purpose:

Displays the EndpointSlices associated with the Service.

Verify that the expected backend Pod IP addresses appear in the endpoints.

If the endpoints are empty, check whether the Service selector matches the Pod labels.

### 5. Test Backend Pods Directly

Command:

```bash
kubectl get pods -o wide
```

Purpose:

Displays additional Pod information, including Pod IP addresses.

From another Pod inside the cluster, test the backend Pod directly:

```bash
wget -qO- <pod-ip>:<container-port>
```

Purpose:

Helps determine whether the backend application is responding independently of the Service.

If the Pod is not responding, investigate the application and its listening port.

### 6. Verify DNS Resolution

From a Pod inside the cluster, run:

```bash
nslookup <service-name>
```

For a Service in another namespace:

```bash
nslookup <service-name>.<namespace>
```

Purpose:

Checks whether the Service name resolves through Kubernetes DNS.

If DNS resolution fails, investigate the namespace, Service name and cluster DNS configuration.

### 7. Test the Service Using Its IP Address

Command:

```bash
kubectl get svc <service-name>
```

Use the ClusterIP returned by the command to test connectivity from another Pod:

```bash
wget -qO- <service-ip>:<service-port>
```

Purpose:

Helps determine whether the Service is reachable through its IP address.

### 8. Investigate kube-proxy

If the Service exists, has valid EndpointSlices, DNS works and backend Pods respond, investigate the Service proxy mechanism.

On clusters using kube-proxy, verify that kube-proxy is running and inspect its logs.

## Troubleshooting Recommendations

1. Verify the Service name and namespace.
2. Ensure backend Pods are running and ready.
3. Correct mismatched Service selectors and Pod labels.
4. Verify the Service port and targetPort.
5. Check whether EndpointSlices contain the expected Pod addresses.
6. Test the backend application directly.
7. Investigate DNS resolution.
8. If the previous checks succeed, investigate kube-proxy or the cluster's networking implementation.

## Important Kubernetes Concepts

### Service

A Kubernetes Service provides a stable network endpoint for accessing a group of Pods.

### EndpointSlice

EndpointSlices track the network endpoints associated with a Service.

### Selector

A Service selector determines which Pods are selected as its backends using their labels.

### targetPort

The targetPort specifies the port on the backend Pod to which Service traffic is directed.

## Source

Official Kubernetes documentation:

https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/

Additional reference:

https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/
