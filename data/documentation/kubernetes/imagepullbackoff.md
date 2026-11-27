
---
title: ImagePullBackOff Troubleshooting
source: https://kubernetes.io/docs/concepts/containers/images/
category: kubernetes_troubleshooting
technology: kubernetes
document_type: official_documentation_summary
---

# ImagePullBackOff Troubleshooting

## Overview

ImagePullBackOff is a Kubernetes container status indicating that Kubernetes cannot pull the container image required to start a container.

The kubelet continues attempting to pull the image, but increases the waiting time between failed attempts.

The maximum backoff delay is 300 seconds (5 minutes).

## Common Causes

1. Incorrect container image name.
2. Incorrect image tag.
3. The image has not been pushed to the container registry.
4. The image belongs to a private registry and the required imagePullSecret is missing.
5. Kubernetes cannot retrieve the configured image pull credentials.

## Troubleshooting Steps

### 1. Inspect Pod Details and Events

Command:

```bash
kubectl describe pod <pod-name>
```

Purpose:

Displays the Pod's container state and events.

Look for image-related errors such as:

- ErrImagePull
- ImagePullBackOff
- FailedToRetrieveImagePullSecret

### 2. Verify the Image Name

Check the image name and tag in the Pod or Deployment configuration.

Make sure the image reference matches the image available in the registry.

### 3. Verify the Image Exists in the Registry

Confirm that the image has been successfully pushed to the container registry.

You can also attempt to pull the image manually:

```bash
docker pull <image-name>
```

If the image cannot be pulled manually, investigate the image name, registry availability or authentication.

### 4. Check Private Registry Credentials

For private registries, Kubernetes may require an imagePullSecret.

Verify that:

- The required Secret exists.
- The Secret name is correct.
- The Secret is in the same namespace as the Pod.
- The Pod references the correct imagePullSecret.

Inspect the Pod configuration:

```bash
kubectl get pod <pod-name> -o yaml
```

### 5. Inspect Image Pull Policy

Kubernetes supports three image pull policies:

| Policy | Behaviour |
|---|---|
| Always | Attempts to pull the image whenever the container launches |
| IfNotPresent | Pulls the image only when it is not already present locally |
| Never | Never attempts to pull the image |

Verify that the configured policy matches the workload requirements.

## Troubleshooting Recommendations

1. Correct an invalid image name or tag.
2. Push the required image to the container registry if it is missing.
3. Verify registry accessibility.
4. Configure the correct imagePullSecret for private registries.
5. Confirm that the Secret exists in the Pod's namespace.
6. Verify the imagePullPolicy configuration.

## Important Kubernetes Concepts

### ErrImagePull vs ImagePullBackOff

- ErrImagePull indicates that an image pull attempt failed.
- ImagePullBackOff indicates that Kubernetes is waiting before retrying a failed image pull.

## Source

Official Kubernetes documentation:

https://kubernetes.io/docs/concepts/containers/images/

Private registry documentation:

https://kubernetes.io/docs/tasks/configure-pod-container/pull-image-private-registry/

Pod debugging documentation:

https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/
