# Incident Report: Deployment Failure Schema Migration Conflict

**Severity:** SEV2  
**Date:** 2025-12-23  
**Reported by:** SRE On-Call  
**Duration:** 98 minutes  

## Summary

On 2025-12-23, NexusCore Technologies experienced a production incident involving deployment failure schema migration conflict. The incident was detected by PulseWatch automated alerting and escalated to the SRE on-call rotation.

## Impact

Increased latency of 3000ms for API responses affecting approximately 15% of users.

## Timeline

| Time (UTC) | Event |
|------------|-------|
| 2025-12-23T08:15 | PulseWatch alert triggered for anomalous metric. |
| +5 min | On-call engineer acknowledged the alert. |
| +12 min | Initial assessment completed. Incident escalated to Tier 2. |
| +25 min | Root cause identified as flyway schema migration script contained a breaking change in indexes. |
| +40 min | Mitigation steps initiated. |
| +65 min | Service restored to normal operation. |
| +90 min | Post-incident review initiated. |

## Root Cause Analysis

Flyway schema migration script contained a breaking change in indexes.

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

  - [Managing Kubernetes Node Health](sop-2025-09-23-v2-final-managing-kubernetes-node-health.md)
  - [Performing User Access Audits in Aegis](sop-2026-01-15-v2-final-performing-user-access-audits-in-aegis.md)
  - [Postgres Query Performance Degradation](troubleshoot-2026-02-18-v1-postgres-query-performance-degradation.md)
  - [API Rate Limit Exceeded Unexpectedly](troubleshoot-2025-09-16-v2-final-api-rate-limit-exceeded-unexpectedly.md)
