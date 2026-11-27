
---
title: GitHub Database Connection Saturation Incident
company: GitHub
service: GitHub Platform
incident_date: 2026-05-04
incident_type: Database Connection Saturation
technology:
  - Database
  - SQL
  - Database Schema Migration
  - Connection Pooling
source: https://github.blog/news-insights/company-news/github-availability-report-may-2026/
source_section: May 04 15:45 UTC
document_type: historical_incident_report
---

# GitHub Database Connection Saturation Incident

## 1. Incident Overview

On May 4, 2026, GitHub experienced a service disruption that caused elevated latency and increased request failures across several customer-facing services.

The incident was triggered by a routine online schema migration running against a large, heavily accessed database table.

The combined workload from the migration and normal production traffic saturated database connection capacity.

## 2. Impact

Affected services included:

- Pull Requests
- Issues
- GitHub Actions
- Webhooks
- Git operations
- Codespaces
- GitHub Pages
- Packages
- OAuth and GitHub Apps
- Marketplace
- Copilot

The Pull Requests service was the most significantly affected.

At peak impact, approximately 1.3% of requests returned HTTP 5xx responses.

The total customer impact lasted approximately one hour and six minutes.

## 3. Symptoms

The incident produced:

1. Elevated request latency.
2. Increased HTTP 5xx errors.
3. Intermittent failures across multiple services.
4. Database query contention.
5. Cascading timeouts in services dependent on the primary database.

## 4. Root Cause

The primary trigger was a routine online schema migration running against a large, heavily accessed database table.

The migration had been progressing without issues for several hours.

However, as normal production traffic increased toward the weekly peak, the combined workload from the migration and application traffic saturated database connection capacity.

This produced query contention on the primary database and cascading timeouts across dependent services.

## 5. Investigation Process

### Step 1: Detect the Incident

Automated monitoring and on-call observation detected the first signs of customer impact.

The incident was detected within approximately three minutes.

### Step 2: Investigate Database Performance

Engineers investigated the database and identified connection capacity saturation and query contention.

### Step 3: Identify the Migration

The team identified the ongoing online schema migration as a contributing source of database load.

### Step 4: Mitigate the Problem

The team paused the contributing migration.

### Step 5: Monitor Recovery

Dependent services recovered shortly after the migration was paused.

The team continued monitoring until full resolution.

## 6. Resolution

The contributing database migration was paused.

Dependent services recovered shortly afterward.

Time to mitigation was approximately 33 minutes, and full resolution followed approximately 30 minutes later.

## 7. Corrective Actions and Lessons Learned

GitHub described several planned improvements:

1. Schedule migrations against large, high-traffic tables during lower-traffic periods.
2. Introduce dynamic throttling that adapts to live database cluster load.
3. Add automated circuit breakers to pause migrations when database latency or connection utilization crosses safe thresholds.
4. Improve monitoring for migration-induced database pressure.
5. Alert on database write rate, lock time and connection saturation.
6. Review connection-pool capacity to maintain sufficient headroom during migrations.

## 8. Relevance to Troubleshooting

This incident is useful when investigating:

- Database connection pool exhaustion.
- Database query contention.
- Slow database queries.
- HTTP 5xx errors.
- Connection timeouts.
- Database migration performance.
- Cascading failures across dependent services.
- High database load during production traffic peaks.

## 9. Source

GitHub official availability report:

https://github.blog/news-insights/company-news/github-availability-report-may-2026/

Section: May 04 15:45 UTC.
