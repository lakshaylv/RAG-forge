# Incident Report: Kubernetes Node Failure in us-east-1

**Severity:** SEV2  
**Date:** 2025-11-20  
**Reported by:** SRE On-Call  
**Duration:** 44 minutes  

## Summary

On 2025-11-20, NexusCore Technologies experienced a production incident involving kubernetes node failure in us-east-1. The incident was detected by PulseWatch automated alerting and escalated to the SRE on-call rotation.

## Impact

Service degradation for 45 minutes affecting all customer-facing dashboards.

## Timeline

| Time (UTC) | Event |
|------------|-------|
| 2025-11-20T08:15 | PulseWatch alert triggered for anomalous metric. |
| +5 min | On-call engineer acknowledged the alert. |
| +12 min | Initial assessment completed. Incident escalated to Tier 2. |
| +25 min | Root cause identified as aws ec2 instance hosting the kubernetes node experienced hardware degradation. |
| +40 min | Mitigation steps initiated. |
| +65 min | Service restored to normal operation. |
| +90 min | Post-incident review initiated. |

## Root Cause Analysis

AWS EC2 instance hosting the Kubernetes node experienced hardware degradation.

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

  - [Creating and Managing Dashboards in Helios](sop-2026-01-04-v1-creating-and-managing-dashboards-in-helios.md)
  - [Conducting Vulnerability Scanning](sop-2025-11-08-v1-conducting-vulnerability-scanning.md)
  - [DuckDB Query Execution Failures](troubleshoot-2026-01-29-v1-duckdb-query-execution-failures.txt)
  - [Helios Dashboard Query Timeout Errors](troubleshoot-2025-09-17-v2-final-helios-dashboard-query-timeout-errors.md)
