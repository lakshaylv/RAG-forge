# Incident Report: Cross-Region Failover Fails During Testing

**Severity:** SEV1  
**Date:** 2025-09-03  
**Reported by:** SRE On-Call  
**Duration:** 54 minutes  

## Summary

On 2025-09-03, NexusCore Technologies experienced a production incident involving cross-region failover fails during testing. The incident was detected by PulseWatch automated alerting and escalated to the SRE on-call rotation.

## Impact

Increased latency of 3000ms for API responses affecting approximately 15% of users.

## Timeline

| Time (UTC) | Event |
|------------|-------|
| 2025-09-03T08:15 | PulseWatch alert triggered for anomalous metric. |
| +5 min | On-call engineer acknowledged the alert. |
| +12 min | Initial assessment completed. Incident escalated to Tier 2. |
| +25 min | Root cause identified as cross-region failover script contained a stale dns zone id reference. |
| +40 min | Mitigation steps initiated. |
| +65 min | Service restored to normal operation. |
| +90 min | Post-incident review initiated. |

## Root Cause Analysis

Cross-region failover script contained a stale DNS zone ID reference.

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

  - [Handling Database Migration Rollbacks](sop-2026-01-01-v2-final-handling-database-migration-rollbacks.txt)
  - [Performing Database Health Checks](sop-2025-09-30-v1-performing-database-health-checks.md)
  - [Helios Dashboard Not Loading Metrics](troubleshoot-2026-01-04-v2-helios-dashboard-not-loading-metrics.txt)
  - [Vault Secrets Rotation Not Propagating](troubleshoot-2026-01-02-v2-vault-secrets-rotation-not-propagating.txt)
