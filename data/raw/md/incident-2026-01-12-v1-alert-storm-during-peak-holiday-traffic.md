# Incident Report: Alert Storm During Peak Holiday Traffic

**Severity:** SEV1  
**Date:** 2026-01-12  
**Reported by:** SRE On-Call  
**Duration:** 112 minutes  

## Summary

On 2026-01-12, NexusCore Technologies experienced a production incident involving alert storm during peak holiday traffic. The incident was detected by PulseWatch automated alerting and escalated to the SRE on-call rotation.

## Impact

Increased latency of 3000ms for API responses affecting approximately 15% of users.

## Timeline

| Time (UTC) | Event |
|------------|-------|
| 2026-01-12T08:15 | PulseWatch alert triggered for anomalous metric. |
| +5 min | On-call engineer acknowledged the alert. |
| +12 min | Initial assessment completed. Incident escalated to Tier 2. |
| +25 min | Root cause identified as new monitoring agent version emitted duplicate alerts for the same metric. |
| +40 min | Mitigation steps initiated. |
| +65 min | Service restored to normal operation. |
| +90 min | Post-incident review initiated. |

## Root Cause Analysis

New monitoring agent version emitted duplicate alerts for the same metric.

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

  - [Performing Version Rollbacks in Forge](sop-2025-09-19-v2-final-performing-version-rollbacks-in-forge.txt)
  - [Handling Third-Party Integration Failures](sop-2026-02-04-v1-handling-third-party-integration-failures.docx)
  - [API Rate Limit Exceeded Unexpectedly](troubleshoot-2025-09-16-v2-final-api-rate-limit-exceeded-unexpectedly.md)
  - [Helios Dashboard Not Loading Metrics](troubleshoot-2026-01-04-v2-helios-dashboard-not-loading-metrics.txt)
