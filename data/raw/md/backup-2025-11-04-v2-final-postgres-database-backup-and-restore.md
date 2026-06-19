# Backup and Recovery Procedure: Postgres Database Backup and Restore

**Category:** Backup and Recovery  
**Company:** NexusCore Technologies  
**Date:** 2025-11-04  
**RPO:** 1 hour  
**RTO:** 4 hours  

## Overview

This document describes the backup and recovery procedure for postgres database backup and restore. Regular backups are essential for maintaining business continuity and meeting our SLA commitments.

## Backup Configuration

### Schedule

| Component | Frequency | Retention | Type |
|-----------|-----------|-----------|------|
| Full backup | Daily at 02:00 UTC | 30 days | Physical |
| Incremental | Every 4 hours | 7 days | WAL |
| Transaction log | Continuous | 24 hours | Streaming |

### Storage Location

Backups are stored in the S3 bucket `nexuscore-data-lake` in the us-east-1 region. Cross-region replication is configured to us-west-2 for disaster recovery.

## Backup Procedure

### Automated Backup

The backup process is automated through the Mercury pipeline and runs on the defined schedule:
1. Mercury triggers the backup job via the Forge cron scheduler.
2. The backup agent connects to the source system.
3. Data is exported in the appropriate format.
4. The backup is compressed, encrypted, and uploaded to S3.
5. A verification checksum is computed and stored in DuckDB.
6. Notification is sent to the #sre-backup Slack channel.

### Manual Backup

If an on-demand backup is required:
1. Log in to the Forge console.
2. Navigate to the Backup Jobs panel.
3. Select the target system for backup.
4. Click "Run Backup" and monitor the progress.
5. Verify the backup completion in the backup tracking dashboard.

## Recovery Procedure

### Restore Steps

1. Open the Forge console and navigate to Restore Jobs.
2. Select the backup to restore from the available list.
3. Choose the target environment for the restore.
4. Confirm the restore operation.
5. Monitor the restore progress in Helios.
6. Verify data integrity after restore completion.

### Validation

After restoration, run the following validation checks:
- Verify row counts match the expected values.
- Run application smoke tests against the restored data.
- Confirm that PulseWatch alerts are functioning correctly.

## Disaster Recovery

In the event of a full region failure:
1. Activate the DR plan by notifying the SRE lead.
2. Promote the us-west-2 replica to primary.
3. Update DNS records to point to the DR region.
4. Verify all systems are functional.
5. Document the failover for post-mortem analysis.

## Related Documents

  - [Conducting Vulnerability Scanning](sop-2025-11-08-v1-conducting-vulnerability-scanning.md)
  - [Handling Security Incident Response](sop-2025-10-04-v1-handling-security-incident-response.md)
  - [Rolling Back a Failed Deployment in Forge](runbook-2025-11-25-v1-rolling-back-a-failed-deployment-in-forge.md)
  - [Zero-Downtime Kafka Cluster Upgrade](runbook-2026-02-20-v2-final-zero-downtime-kafka-cluster-upgrade.md)
