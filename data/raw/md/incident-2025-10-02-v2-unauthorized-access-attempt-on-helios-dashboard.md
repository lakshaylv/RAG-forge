# Incident Report: Unauthorized Access Attempt on Helios Dashboard

**Severity:** SEV2  
**Date:** 2025-10-02  
**Reported by:** SRE On-Call  
**Duration:** 69 minutes  

## Summary

On 2025-10-02, NexusCore Technologies experienced a production incident involving unauthorized access attempt on helios dashboard. The incident was detected by PulseWatch automated alerting and escalated to the SRE on-call rotation.

## Impact

Increased latency of 3000ms for API responses affecting approximately 15% of users.

## Timeline

| Time (UTC) | Event |
|------------|-------|
| 2025-10-02T08:15 | PulseWatch alert triggered for anomalous metric. |
| +5 min | On-call engineer acknowledged the alert. |
| +12 min | Initial assessment completed. Incident escalated to Tier 2. |
| +25 min | Root cause identified as api key for a former employee was not rotated after offboarding. |
| +40 min | Mitigation steps initiated. |
| +65 min | Service restored to normal operation. |
| +90 min | Post-incident review initiated. |

## Root Cause Analysis

API key for a former employee was not rotated after offboarding.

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

  - [Deploying Configuration Changes](sop-2025-09-16-v2-final-deploying-configuration-changes.txt)
  - [Managing API Rate Limits](sop-2026-01-16-v2-managing-api-rate-limits.md)
  - [Postgres Replication Lag Exceeding Threshold](troubleshoot-2026-01-28-v1-postgres-replication-lag-exceeding-threshold.md)
  - [Aegis Token Refresh Failures](troubleshoot-2025-09-16-v2-aegis-token-refresh-failures.md)
