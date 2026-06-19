# Incident Report: S3 Bucket Policy Misconfiguration Causes Data Inaccessibility

**Severity:** SEV2  
**Date:** 2025-10-28  
**Reported by:** SRE On-Call  
**Duration:** 96 minutes  

## Summary

On 2025-10-28, NexusCore Technologies experienced a production incident involving s3 bucket policy misconfiguration causes data inaccessibility. The incident was detected by PulseWatch automated alerting and escalated to the SRE on-call rotation.

## Impact

Partial data loss in the Mercury pipeline affecting approximately 2 hours of events.

## Timeline

| Time (UTC) | Event |
|------------|-------|
| 2025-10-28T08:15 | PulseWatch alert triggered for anomalous metric. |
| +5 min | On-call engineer acknowledged the alert. |
| +12 min | Initial assessment completed. Incident escalated to Tier 2. |
| +25 min | Root cause identified as s3 bucket policy was inadvertently updated with incorrect principal arn. |
| +40 min | Mitigation steps initiated. |
| +65 min | Service restored to normal operation. |
| +90 min | Post-incident review initiated. |

## Root Cause Analysis

S3 bucket policy was inadvertently updated with incorrect principal ARN.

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
  - [Performing Database Health Checks](sop-2025-09-30-v1-performing-database-health-checks.md)
  - [API Rate Limit Exceeded Unexpectedly](troubleshoot-2025-09-16-v2-final-api-rate-limit-exceeded-unexpectedly.md)
  - [TLS Handshake Failures on Public Endpoints](troubleshoot-2025-11-16-v1-tls-handshake-failures-on-public-endpoints.docx)
