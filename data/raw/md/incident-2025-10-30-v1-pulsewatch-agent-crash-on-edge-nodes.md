# Incident Report: PulseWatch Agent Crash on Edge Nodes

**Severity:** SEV2  
**Date:** 2025-10-30  
**Reported by:** SRE On-Call  
**Duration:** 81 minutes  

## Summary

On 2025-10-30, NexusCore Technologies experienced a production incident involving pulsewatch agent crash on edge nodes. The incident was detected by PulseWatch automated alerting and escalated to the SRE on-call rotation.

## Impact

Increased latency of 3000ms for API responses affecting approximately 15% of users.

## Timeline

| Time (UTC) | Event |
|------------|-------|
| 2025-10-30T08:15 | PulseWatch alert triggered for anomalous metric. |
| +5 min | On-call engineer acknowledged the alert. |
| +12 min | Initial assessment completed. Incident escalated to Tier 2. |
| +25 min | Root cause identified as pulsewatch agent on edge nodes failed due to incompatible kernel module version. |
| +40 min | Mitigation steps initiated. |
| +65 min | Service restored to normal operation. |
| +90 min | Post-incident review initiated. |

## Root Cause Analysis

PulseWatch agent on edge nodes failed due to incompatible kernel module version.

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

  - [Managing API Rate Limits](sop-2026-01-16-v2-managing-api-rate-limits.md)
  - [Handling Database Migration Rollbacks](sop-2026-01-01-v2-final-handling-database-migration-rollbacks.txt)
  - [Aegis Token Refresh Failures](troubleshoot-2025-09-16-v2-aegis-token-refresh-failures.md)
  - [Aegis Authentication Failures](troubleshoot-2025-10-11-v1-aegis-authentication-failures.docx)
