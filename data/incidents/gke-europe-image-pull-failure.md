
---
title: Google Kubernetes Engine European Image Pull Failure
company: Google
service: Google Kubernetes Engine
incident_type: Container Image Pull Failure
technology:
  - Kubernetes
  - Docker
  - Google Container Registry
source: https://sre.google/workbook/incident-response/
source_section: Case Study 2 - Cache Me If You Can
document_type: historical_incident_report
---

# Google Kubernetes Engine European Image Pull Failure

## 1. Incident Overview

Google Kubernetes Engine (GKE) experienced an incident where users could not successfully create new Kubernetes clusters across European zones.

The issue was related to a container image required by the certificate signing component.

The image was corrupted in Google's European registry storage layer, preventing the certificate signer from starting.

## 2. Impact

- New cluster creation failed across European zones.
- Existing clusters were not affected.
- Other continents continued operating normally.
- Cluster creation failures exceeded 60% in two affected zones during the initial investigation.
- The incident lasted approximately 6 hours and 40 minutes.

## 3. Symptoms and Error Information

The engineers observed:

- CreateCluster prober failures.
- Kubernetes nodes failing to register with the master.
- Certificate signing component failing to start.
- Docker image pull failures in Europe.
- The same image pull succeeding in the US.

An error observed during investigation:

```text
error: failed to run Kubelet: cannot create certificate signing request
```

The failure was associated with the certificate signing process.

## 4. Root Cause

The certificate signer attempted to pull a required Docker image.

The image appeared to be corrupted in the European image storage layer.

The image pull failed in Europe but succeeded in the US.

Further investigation revealed that the image was being served through Google's internal container registry mirror.

The corrupt image in the European storage layer was the underlying cause.

## 5. Investigation Process

### Step 1: Identify the Impact

The on-call SRE noticed CreateCluster prober failures across European zones.

The engineer confirmed that new cluster creation was failing while existing clusters remained operational.

### Step 2: Inspect Startup Errors

Engineers examined cluster startup logs and identified an error involving certificate signing requests.

### Step 3: Investigate Dependencies

The response team investigated:

- Network connectivity.
- Resource availability.
- Certificate signing.
- Container image availability.

### Step 4: Compare Image Pulls Across Regions

The team attempted to pull the same Docker image from different geographic locations.

The pull failed in Europe but succeeded in the US.

This helped narrow down the problem to the European image delivery path.

### Step 5: Investigate the Registry Mirror

The team discovered that Docker image requests were being served through Google's internal registry mirror rather than directly from DockerHub.

### Step 6: Resolve the Incident

The Google Container Registry on-call team purged the corrupted image from its European storage layer.

After the corrupted image was removed, image pulls recovered and cluster creation errors dropped to zero.

## 6. Resolution

The corrupt image was removed from the European registry storage layer.

By 12:11 p.m. PST, all European zones had returned to a 0% error rate.

## 7. Lessons Learned

1. External dependencies can introduce failures into critical infrastructure.
2. Container image availability is important for cluster provisioning.
3. Registry mirrors can become an important part of the container image delivery path.
4. Regional differences can help isolate infrastructure failures.
5. Incident response requires clear coordination and communication.
6. Teams should prepare generic mitigation strategies before incidents occur.
7. Service recovery should be prioritized before completing the entire root-cause investigation.

## 8. Relevance to Troubleshooting

This incident is useful when investigating:

- ImagePullBackOff.
- ErrImagePull.
- Corrupted container images.
- Container registry failures.
- Regional image availability problems.
- Kubernetes cluster provisioning failures.

## 9. Source

Google Site Reliability Workbook:

https://sre.google/workbook/incident-response/

Section: Case Study 2 - Service Fault: Cache Me If You Can.
