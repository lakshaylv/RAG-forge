# Incident Report: Data Lake Partition Corruption in Mercury Pipeline

**Severity:** SEV2  
**Date:** 2026-01-21  
**Reported by:** SRE On-Call  
**Duration:** 144 minutes  

## Summary

On 2026-01-21, NexusCore Technologies experienced a production incident involving data lake partition corruption in mercury pipeline. The incident was detected by PulseWatch automated alerting and escalated to the SRE on-call rotation.

## Impact

Inability to deploy changes for 4 hours until the pipeline was restored.

## Timeline

| Time (UTC) | Event |
|------------|-------|
| 2026-01-21T08:15 | PulseWatch alert triggered for anomalous metric. |
| +5 min | On-call engineer acknowledged the alert. |
| +12 min | Initial assessment completed. Incident escalated to Tier 2. |
| +25 min | Root cause identified as mercury worker pod oom-killed during a large backfill operation. |
| +40 min | Mitigation steps initiated. |
| +65 min | Service restored to normal operation. |
| +90 min | Post-incident review initiated. |

## Root Cause Analysis

Mercury worker pod OOM-killed during a large backfill operation.

## Resolution

The following actions were taken to resolve the incident:
1. Affected services were restarted in the correct order.
2. Configuration was updated to prevent recurrence.
3. Monitoring thresholds were adjusted in PulseWatch.
4. The engineering team was notified for follow-up investigation.

## Action Items

- [ ] Add monitoring alert for the identified failure mode.
- [ ] Update the relevant SOP with the lessons learned.
- [ ] Schedule a post-mortem meeting within 5 business days.
- [ ] Review and update the runbook for this scenario.

## Related Documents

  - [Managing User Access via Aegis](sop-2025-11-19-v2-managing-user-access-via-aegis.md)
  - [Handling Security Incident Response](sop-2025-10-04-v1-handling-security-incident-response.md)
  - [DuckDB Query Execution Failures](troubleshoot-2026-01-29-v1-duckdb-query-execution-failures.txt)
  - [Postgres Replication Lag Exceeding Threshold](troubleshoot-2026-01-28-v1-postgres-replication-lag-exceeding-threshold.md)
