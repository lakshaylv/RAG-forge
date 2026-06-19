# Troubleshooting Guide: Mercury Connector Failing with SSL Error

**Category:** Troubleshooting Guide  
**Company:** NexusCore Technologies  
**Product:** PulseWatch  
**Date:** 2026-01-18  

## Symptom

The symptom described in this guide is: Mercury Connector Failing with SSL Error. Operators may observe this issue through PulseWatch alerts, Helios dashboard anomalies, or user reports.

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

  - [Conducting Post-Mortem Reviews](sop-2025-11-02-v1-conducting-post-mortem-reviews.md)
  - [Performing Log Collection and Analysis](sop-2025-09-22-v1-performing-log-collection-and-analysis.md)
  - [Forge Deployment Pipeline Stuck in Pending State](incident-2026-01-30-v1-forge-deployment-pipeline-stuck-in-pending-state.md)
  - [S3 Bucket Policy Misconfiguration Causes Data Inaccessibility](incident-2025-10-28-v1-s3-bucket-policy-misconfiguration-causes-data-inaccessibility.md)
