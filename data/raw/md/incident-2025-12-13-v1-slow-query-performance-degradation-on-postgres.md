# Incident Report: Slow Query Performance Degradation on Postgres

**Severity:** SEV1  
**Date:** 2025-12-13  
**Reported by:** SRE On-Call  
**Duration:** 126 minutes  

## Summary

On 2025-12-13, NexusCore Technologies experienced a production incident involving slow query performance degradation on postgres. The incident was detected by PulseWatch automated alerting and escalated to the SRE on-call rotation.

## Impact

Inability to deploy changes for 4 hours until the pipeline was restored.

## Timeline

| Time (UTC) | Event |
|------------|-------|
| 2025-12-13T08:15 | PulseWatch alert triggered for anomalous metric. |
| +5 min | On-call engineer acknowledged the alert. |
| +12 min | Initial assessment completed. Incident escalated to Tier 2. |
| +25 min | Root cause identified as missing index on the events table caused sequential scans during peak traffic. |
| +40 min | Mitigation steps initiated. |
| +65 min | Service restored to normal operation. |
| +90 min | Post-incident review initiated. |

## Root Cause Analysis

Missing index on the events table caused sequential scans during peak traffic.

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

  - [Handling Data Pipeline Failures in Mercury](sop-2026-01-25-v2-handling-data-pipeline-failures-in-mercury.docx)
  - [Conducting Post-Mortem Reviews](sop-2025-11-02-v1-conducting-post-mortem-reviews.md)
  - [Forge Deployment Pipeline Hanging](troubleshoot-2025-10-27-v2-forge-deployment-pipeline-hanging.txt)
  - [Mercury Pipeline Stuck Processing](troubleshoot-2026-02-27-v1-mercury-pipeline-stuck-processing.docx)
