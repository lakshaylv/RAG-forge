# Operational Checklist: Monthly Security Review Checklist

**Category:** Operational Checklist  
**Company:** NexusCore Technologies  
**Date:** 2025-10-24  

## Purpose

This checklist ensures that all required tasks are completed for monthly security review checklist. Each item must be verified and signed off by the responsible team member.

## Checklist Items

### System Health

- [ ] All critical services are showing healthy status in Helios.
- [ ] No unacknowledged critical alerts in PulseWatch.
- [ ] Mercury pipeline lag is within acceptable thresholds (< 1000ms).
- [ ] Kafka consumer group lag is within normal range.
- [ ] Database replication lag is below 5 seconds.
- [ ] Disk utilization on all nodes is below 80%.

### Security

- [ ] Aegis audit log reviewed for unauthorized access attempts.
- [ ] TLS certificates verified for all public-facing endpoints.
- [ ] VPN access logs reviewed for anomalies.
- [ ] API key rotation schedule is up to date.

### Operations

- [ ] Forge deployment queue is clear.
- [ ] Support tickets triaged and assigned.
- [ ] Runbook documentation reviewed and up to date.
- [ ] On-call handover notes prepared for next shift.

### Data Pipeline

- [ ] Mercury pipeline error rate is below 0.1%.
- [ ] DuckDB metadata warehouse health check passed.
- [ ] Schema Registry compatibility validated.
- [ ] Dead letter queue processed and resolved.

## Sign-Off

| Area | Responsible | Signature | Date |
|------|-------------|-----------|------|
| System Health | SRE On-Call | | |
| Security | Security Team | | |
| Operations | Team Lead | | |
| Data Pipeline | Data Engineering | | |

## Notes

Any deviations or issues discovered during this checklist should be documented below and escalated to the appropriate team.

## Related Documents

  - [Performing Log Collection and Analysis](sop-2025-09-22-v1-performing-log-collection-and-analysis.md)
  - [Performing Capacity Planning Assessments](sop-2026-01-20-v1-performing-capacity-planning-assessments.md)
  - [DuckDB Metadata Warehouse Deployment](runbook-2025-09-26-v1-duckdb-metadata-warehouse-deployment.md)
  - [EKS Cluster Node Group Upgrade](runbook-2026-01-01-v1-eks-cluster-node-group-upgrade.md)
