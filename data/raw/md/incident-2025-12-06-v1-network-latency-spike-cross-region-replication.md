# Incident Report: Network Latency Spike Cross-Region Replication

**Severity:** SEV1  
**Date:** 2025-12-06  
**Reported by:** SRE On-Call  
**Duration:** 174 minutes  

## Summary

On 2025-12-06, NexusCore Technologies experienced a production incident involving network latency spike cross-region replication. The incident was detected by PulseWatch automated alerting and escalated to the SRE on-call rotation.

## Impact

Partial data loss in the Mercury pipeline affecting approximately 2 hours of events.

## Timeline

| Time (UTC) | Event |
|------------|-------|
| 2025-12-06T08:15 | PulseWatch alert triggered for anomalous metric. |
| +5 min | On-call engineer acknowledged the alert. |
| +12 min | Initial assessment completed. Incident escalated to Tier 2. |
| +25 min | Root cause identified as aws transit gateway attachment reached connection limit. |
| +40 min | Mitigation steps initiated. |
| +65 min | Service restored to normal operation. |
| +90 min | Post-incident review initiated. |

## Root Cause Analysis

AWS Transit Gateway attachment reached connection limit.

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

  - [Performing User Access Audits in Aegis](sop-2026-01-15-v2-final-performing-user-access-audits-in-aegis.md)
  - [Deploying Configuration Changes](sop-2025-09-16-v2-final-deploying-configuration-changes.txt)
  - [Mercury Connector Failing with SSL Error](troubleshoot-2026-01-18-v2-mercury-connector-failing-with-ssl-error.md)
  - [PulseWatch Agent Not Reporting Metrics](troubleshoot-2025-11-21-v1-pulsewatch-agent-not-reporting-metrics.md)
