
---
title: Amazon S3 US-East-1 Service Disruption
company: Amazon Web Services
service: Amazon S3
incident_date: 2017-02-28
incident_type: Infrastructure Capacity Removal Failure
technology:
  - AWS
  - Amazon S3
  - Infrastructure Automation
  - Distributed Systems
source: https://aws.amazon.com/message/41926/
document_type: historical_incident_report
---

# Amazon S3 US-East-1 Service Disruption

## 1. Incident Overview

On February 28, 2017, Amazon S3 experienced a major service disruption in the Northern Virginia (US-EAST-1) region.

An authorized S3 team member was investigating a problem that caused the S3 billing system to progress more slowly than expected.

During the investigation, a command intended to remove a small number of servers was executed with an incorrect input.

As a result, a much larger set of servers was removed than intended.

The removed servers supported two critical S3 subsystems: the index subsystem and the placement subsystem.

## 2. Impact

The incident affected:

- Amazon S3 object operations.
- S3 console.
- New EC2 instance launches.
- EBS volumes when data was needed from S3 snapshots.
- AWS Lambda.
- AWS Service Health Dashboard administration.

S3 was unable to service requests while the affected subsystems were restarting.

## 3. Symptoms

The main symptoms included:

1. S3 API requests failing.
2. GET, LIST, PUT and DELETE operations becoming unavailable.
3. Applications depending on S3 experiencing failures.
4. New EC2 instance launches being affected.
5. AWS Lambda and other dependent services experiencing disruption.
6. AWS status communication being affected by its dependency on S3.

## 4. Root Cause

The root cause was an incorrectly entered input in an operational command.

The command was intended to remove a small number of servers associated with the S3 billing subsystem.

However, the incorrect input caused more servers to be removed than intended.

The affected servers also supported two other critical subsystems:

### Index Subsystem

The index subsystem manages metadata and location information for S3 objects in a region.

It is required to process GET, LIST, PUT and DELETE requests.

### Placement Subsystem

The placement subsystem manages the allocation of new storage for objects.

It depends on the index subsystem functioning correctly.

Removing a significant portion of their capacity caused both subsystems to require a full restart.

## 5. Investigation Process

### Step 1: Identify the Billing System Problem

The S3 team was investigating why the billing system was progressing more slowly than expected.

### Step 2: Execute the Operational Command

An authorized team member executed an established operational command intended to remove a small number of servers.

### Step 3: Incorrect Capacity Removal

One of the command inputs was entered incorrectly.

A much larger set of servers was removed than intended.

### Step 4: Identify Affected Subsystems

The team identified that the removed servers supported the S3 index and placement subsystems.

### Step 5: Restart the Subsystems

Both subsystems required full restarts.

The recovery process took longer than expected because these large-region subsystems had not undergone a complete restart for many years.

### Step 6: Restore Service

The index subsystem recovered first, followed by the placement subsystem.

## 6. Recovery Timeline

| Time (PST) | Event |
|---|---|
| 9:37 AM | Incorrect capacity-removal command executed |
| 12:26 PM | Index subsystem had enough capacity to serve GET, LIST and DELETE |
| 1:18 PM | Index subsystem fully recovered |
| 1:54 PM | Placement subsystem recovered and S3 returned to normal |

## 7. Resolution

The affected index and placement subsystems were restarted and restored.

The index subsystem recovered first, allowing GET, LIST and DELETE operations to resume.

The placement subsystem subsequently recovered, restoring normal S3 operation.

## 8. Corrective Actions and Lessons Learned

AWS described the following improvements:

1. Modify the capacity-removal tool so it removes servers more slowly.
2. Add safeguards to prevent removing capacity below the minimum required for a subsystem.
3. Audit other operational tools for similar risks.
4. Accelerate the partitioning of the index subsystem into smaller cells to reduce blast radius.
5. Improve recovery procedures for large-scale subsystem restarts.
6. Make the AWS Service Health Dashboard administration console operate across multiple regions.

## 9. Relevance to Troubleshooting

This incident is useful when investigating:

- Cloud storage service failures.
- Infrastructure capacity removal.
- Cascading service failures.
- Distributed system recovery.
- Metadata service failures.
- Dependency-related outages.
- Operational command mistakes.
- Large-scale infrastructure automation risks.

## 10. Source

Official AWS postmortem:

https://aws.amazon.com/message/41926/

Title: Summary of the Amazon S3 Service Disruption in the Northern Virginia (US-EAST-1) Region.
