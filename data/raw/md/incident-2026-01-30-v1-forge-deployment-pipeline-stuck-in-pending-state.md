# Incident Report: Forge Deployment Pipeline Stuck in Pending State

**Severity:** SEV1  
**Date:** 2026-01-30  
**Reported by:** SRE On-Call  
**Duration:** 131 minutes  

## Summary

On 2026-01-30, NexusCore Technologies experienced a production incident involving forge deployment pipeline stuck in pending state. The incident was detected by PulseWatch automated alerting and escalated to the SRE on-call rotation.

## Impact

Service degradation for 45 minutes affecting all customer-facing dashboards.

## Timeline

| Time (UTC) | Event |
|------------|-------|
| 2026-01-30T08:15 | PulseWatch alert triggered for anomalous metric. |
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

  - [Handling Third-Party Integration Failures](sop-2026-02-04-v1-handling-third-party-integration-failures.docx)
  - [Managing SSL Certificate Lifecycle](sop-2026-02-17-v1-managing-ssl-certificate-lifecycle.md)
  - [Aegis Token Refresh Failures](troubleshoot-2025-09-16-v2-aegis-token-refresh-failures.md)
  - [Mercury Pipeline Stuck Processing](troubleshoot-2026-02-27-v1-mercury-pipeline-stuck-processing.docx)
