# Incident Report: Aegis Token Expiry Causes API Outage

**Severity:** SEV2  
**Date:** 2025-11-27  
**Reported by:** SRE On-Call  
**Duration:** 77 minutes  

## Summary

On 2025-11-27, NexusCore Technologies experienced a production incident involving aegis token expiry causes api outage. The incident was detected by PulseWatch automated alerting and escalated to the SRE on-call rotation.

## Impact

Increased latency of 3000ms for API responses affecting approximately 15% of users.

## Timeline

| Time (UTC) | Event |
|------------|-------|
| 2025-11-27T08:15 | PulseWatch alert triggered for anomalous metric. |
| +5 min | On-call engineer acknowledged the alert. |
| +12 min | Initial assessment completed. Incident escalated to Tier 2. |
| +25 min | Root cause identified as aegis token service failed to validate refresh tokens due to clock skew. |
| +40 min | Mitigation steps initiated. |
| +65 min | Service restored to normal operation. |
| +90 min | Post-incident review initiated. |

## Root Cause Analysis

Aegis token service failed to validate refresh tokens due to clock skew.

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

  - [Handling Security Incident Response](sop-2025-10-04-v1-handling-security-incident-response.md)
  - [Managing API Rate Limits](sop-2026-01-16-v2-managing-api-rate-limits.md)
  - [Kubernetes Pod CrashLoopBackOff](troubleshoot-2025-10-20-v2-final-kubernetes-pod-crashloopbackoff.md)
  - [Helios Dashboard Query Timeout Errors](troubleshoot-2025-09-17-v2-final-helios-dashboard-query-timeout-errors.md)
