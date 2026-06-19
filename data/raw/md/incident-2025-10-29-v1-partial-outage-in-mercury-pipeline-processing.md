# Incident Report: Partial Outage in Mercury Pipeline Processing

**Severity:** SEV2  
**Date:** 2025-10-29  
**Reported by:** SRE On-Call  
**Duration:** 65 minutes  

## Summary

On 2025-10-29, NexusCore Technologies experienced a production incident involving partial outage in mercury pipeline processing. The incident was detected by PulseWatch automated alerting and escalated to the SRE on-call rotation.

## Impact

Complete production outage for 23 minutes during peak traffic hours.

## Timeline

| Time (UTC) | Event |
|------------|-------|
| 2025-10-29T08:15 | PulseWatch alert triggered for anomalous metric. |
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

  - [Managing Incident Communication Protocols](sop-2025-10-14-v2-managing-incident-communication-protocols.md)
  - [Managing Kubernetes Node Health](sop-2025-09-23-v2-final-managing-kubernetes-node-health.md)
  - [Kafka Consumer Lag Spikes](troubleshoot-2026-01-22-v2-final-kafka-consumer-lag-spikes.md)
  - [TLS Handshake Failures on Public Endpoints](troubleshoot-2025-11-16-v1-tls-handshake-failures-on-public-endpoints.docx)
