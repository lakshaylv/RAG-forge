# Troubleshooting Guide: PulseWatch Agent Not Reporting Metrics

**Category:** Troubleshooting Guide  
**Company:** NexusCore Technologies  
**Product:** PulseWatch  
**Date:** 2025-11-21  

## Symptom

The symptom described in this guide is: PulseWatch Agent Not Reporting Metrics. Operators may observe this issue through PulseWatch alerts, Helios dashboard anomalies, or user reports.

## Initial Diagnosis

### Check 1: Verify System Status

1. Log in to the Helios observability dashboard.
2. Navigate to the system health overview panel.
3. Check for any active alerts or anomalies.
4. Verify that all dependent services show a healthy status.

### Check 2: Review Recent Changes

1. Check the Forge deployment history for recent changes.
2. Review the Mercury pipeline status for any failures.
3. Examine Aegis audit logs for authentication failures.
4. Check the incident tracker for related ongoing issues.

### Check 3: Collect Diagnostic Data

1. Retrieve application logs from the affected service.
2. Capture system metrics for the last 30 minutes.
3. Run the health check endpoint on the affected service.
4. Check resource utilization on the underlying infrastructure.

## Common Causes

### Cause 1: Configuration Drift

Configuration files may have drifted from the expected state due to manual changes or incomplete automation.

**Resolution:**
1. Compare current configuration against the known good state in Git.
2. Reapply the configuration using Forge.
3. Verify the fix in Helios.

### Cause 2: Resource Exhaustion

The affected component may be running low on CPU, memory, disk, or network resources.

**Resolution:**
1. Scale up the affected component using Forge.
2. Review resource limits and requests in the Kubernetes manifests.
3. Add additional monitoring for early detection.

### Cause 3: Dependency Failure

An upstream or downstream dependency may be degraded or unavailable.

**Resolution:**
1. Check the status of all dependencies in Helios.
2. Restart any failed dependencies in the correct order.
3. Verify connectivity between services.

## Escalation

If the issue persists after attempting the resolutions above:
1. Escalate to the SRE on-call team via sre-team@nexuscore.io.
2. Open an incident ticket in the incident tracker.
3. Notify the relevant product team for further investigation.

## Prevention

- Ensure monitoring alerts are configured for this symptom.
- Review and update this guide quarterly.
- Add automated tests to catch this failure mode in CI/CD.

## Related Documents

  - [Handling Security Incident Response](sop-2025-10-04-v1-handling-security-incident-response.md)
  - [Handling Third-Party Integration Failures](sop-2026-02-04-v1-handling-third-party-integration-failures.docx)
  - [Network Latency Spike Cross-Region Replication](incident-2025-12-06-v1-network-latency-spike-cross-region-replication.md)
  - [Kafka Topic Replication Factor Degraded](incident-2026-01-30-v2-kafka-topic-replication-factor-degraded.txt)
