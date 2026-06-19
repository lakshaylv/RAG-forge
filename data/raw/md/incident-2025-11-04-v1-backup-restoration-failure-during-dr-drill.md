# Incident Report: Backup Restoration Failure During DR Drill

**Severity:** SEV2  
**Date:** 2025-11-04  
**Reported by:** SRE On-Call  
**Duration:** 177 minutes  

## Summary

On 2025-11-04, NexusCore Technologies experienced a production incident involving backup restoration failure during dr drill. The incident was detected by PulseWatch automated alerting and escalated to the SRE on-call rotation.

## Impact

Inability to deploy changes for 4 hours until the pipeline was restored.

## Timeline

| Time (UTC) | Event |
|------------|-------|
| 2025-11-04T08:15 | PulseWatch alert triggered for anomalous metric. |
| +5 min | On-call engineer acknowledged the alert. |
| +12 min | Initial assessment completed. Incident escalated to Tier 2. |
| +25 min | Root cause identified as wal-g backup script failed due to misconfigured s3 lifecycle policy. |
| +40 min | Mitigation steps initiated. |
| +65 min | Service restored to normal operation. |
| +90 min | Post-incident review initiated. |

## Root Cause Analysis

WAL-G backup script failed due to misconfigured S3 lifecycle policy.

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

  - [Managing SSL Certificate Lifecycle](sop-2026-02-17-v1-managing-ssl-certificate-lifecycle.md)
  - [Conducting Weekly Infrastructure Reviews](sop-2025-10-04-v2-conducting-weekly-infrastructure-reviews.docx)
  - [Aegis Authentication Failures](troubleshoot-2025-10-11-v1-aegis-authentication-failures.docx)
  - [Kafka Consumer Lag Spikes](troubleshoot-2026-01-22-v2-final-kafka-consumer-lag-spikes.md)
