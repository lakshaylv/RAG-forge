# Operational Checklist: New Service Onboarding Checklist

**Category:** Operational Checklist  
**Company:** NexusCore Technologies  
**Date:** 2025-11-21  

## Purpose

This checklist ensures that all required tasks are completed for new service onboarding checklist. Each item must be verified and signed off by the responsible team member.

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

  - [Creating and Managing Dashboards in Helios](sop-2026-01-04-v1-creating-and-managing-dashboards-in-helios.md)
  - [Managing Kubernetes Node Health](sop-2025-09-23-v2-final-managing-kubernetes-node-health.md)
  - [Prometheus and Grafana Stack Deployment](runbook-2025-10-20-v2-final-prometheus-and-grafana-stack-deployment.txt)
  - [Deploying Rate Limiting Configuration Updates](runbook-2025-09-26-v2-deploying-rate-limiting-configuration-updates.docx)
