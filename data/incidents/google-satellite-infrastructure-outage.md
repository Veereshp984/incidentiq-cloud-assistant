
---
title: Google Satellite Infrastructure Outage
company: Google
service: Frontend Infrastructure
incident_type: Infrastructure Automation Failure
incident_date: 2014-08-11
technology:
  - Infrastructure Automation
  - Datacenter Operations
  - Traffic Management
source: https://sre.google/workbook/postmortem-culture/
source_section: Case Study - Postmortem Culture
document_type: historical_incident_report
---

# Google Satellite Infrastructure Outage

## 1. Incident Overview

On August 11, 2014, a routine satellite rack decommissioning process triggered a global infrastructure incident at Google.

A bug in the decommission automation caused all satellite machines globally, rather than only the intended rack, to be sent to disk erasure.

The incident resulted in satellite frontend machines becoming unavailable.

## 2. Impact

- Satellite frontend infrastructure was affected globally.
- Frontend queries normally served by satellite machines were impacted.
- Users experienced increased latency.
- Some advertisements were not served.
- The main outage lasted approximately 40 minutes.
- Reconstruction and residual impact continued until August 13, 2014.

## 3. Symptoms

The incident resulted in:

- Satellite machines becoming unavailable.
- Frontend queries dropping.
- Increased latency for traffic normally served by satellites.
- Reduced availability of satellite-based frontend infrastructure.

## 4. Root Cause

The root cause was a longstanding input validation bug in the Traffic Admin server.

The server used an API to retrieve machine names associated with a satellite rack.

During the first decommission attempt, the rack was successfully sent to the decommission workflow.

A later step failed, so engineers retried the workflow.

However, the second attempt returned an empty machine list because the machines had already been decommissioned.

The API incorrectly interpreted an empty list as the absence of a machine filter rather than an instruction to operate on no machines.

As a result, the decommission operation selected all satellite machines globally.

The datacenter automation then initiated disk erasure on those machines.

## 5. Investigation Process

### Step 1: Identify the Failure

The decommission workflow encountered a failure after the disk erasure step had completed.

### Step 2: Retry the Workflow

Engineers retried the decommission process to complete the remaining operations.

### Step 3: Trigger the Input Validation Bug

The retry returned an empty machine list.

The API incorrectly treated this empty list as no filtering restriction.

### Step 4: Unintended Machine Selection

Instead of selecting only the intended rack, the workflow selected all satellite machines.

### Step 5: Global Disk Erasure

Datacenter automation initiated disk erasure across satellite machines globally.

### Step 6: User Impact

The satellite machines became unavailable, causing increased latency for traffic normally served by those machines.

## 6. Resolution and Recovery

The incident required rebuilding the affected satellite machines.

The Traffic team spent approximately 48 hours rebuilding the infrastructure.

The incident was eventually closed after reconstruction and residual issues were addressed.

## 7. Contributing Factors

1. Missing input validation for empty machine lists.
2. Unsafe API behaviour when handling empty filters.
3. Decommission workflow was not idempotent.
4. Insufficient safeguards around destructive infrastructure operations.
5. Insufficient rate limits on the automation process.

## 8. Corrective Actions and Lessons Learned

1. Audit systems capable of performing destructive operations on live servers.
2. Reject invalid or unexpected input before executing destructive actions.
3. Add safeguards to prevent accidental operations across all machines.
4. Make decommission workflows idempotent.
5. Improve monitoring and emergency response procedures.
6. Add sanity checks before executing large-scale infrastructure changes.
7. Limit the blast radius of automated operations.

## 9. Relevance to Troubleshooting

This incident is useful for understanding:

- Infrastructure automation failures.
- Incorrect API input validation.
- Destructive automation operations.
- Global infrastructure outages.
- Increased frontend latency.
- Failure to make workflows idempotent.
- The importance of limiting blast radius.

## 10. Source

Google Site Reliability Workbook:

https://sre.google/workbook/postmortem-culture/

Section: Case Study - Postmortem Culture.

Related original postmortem:
Postmortem: All Satellite Machines Sent to Diskerase, August 11, 2014.
