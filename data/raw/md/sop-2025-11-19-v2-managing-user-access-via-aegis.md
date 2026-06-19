# Managing User Access via Aegis

**Category:** Standard Operating Procedure  
**Company:** NexusCore Technologies  
**Product:** PulseWatch  
**Date:** 2025-11-19  

## Purpose

This document defines the standard operating procedure for managing user access via aegis within the PulseWatch ecosystem. All on-call engineers and platform team members must follow this procedure to ensure consistent and reliable outcomes.

## Scope

This procedure applies to all production and staging environments managed by NexusCore Technologies. Engineers on the SRE and Platform Engineering rotations are the primary audience.

## Prerequisites

- Access to PulseWatch dashboard with admin privileges
- Valid Aegis authentication token
- Access to the #sre-oncall Slack channel
- VPN connectivity to the internal network

## Procedure

### Step 1: Initial Assessment

Verify the current status of the relevant systems by checking the Helios observability dashboard. Confirm that the issue or task aligns with the scope defined above. If the situation involves a critical incident, pause and notify the on-call SRE lead immediately.

### Step 2: Preparation

Ensure the following tools and credentials are available:
- Helm CLI configured for the nexus-prod-eks cluster
- Access to the Forge deployment console
- Latest version of the runbook scripts in the internal Git repository
- Database connection credentials (stored in Vault)

### Step 3: Execution

Follow the specific technical steps required for managing user access via aegis:
1. Navigate to the relevant system console.
2. Verify current configuration state using the status command.
3. Apply the change or execute the procedure.
4. Confirm the change was applied correctly using the verification commands.
5. Update the system state in the tracking dashboard.

### Step 4: Verification

After completing the procedure, run the following validation checks:
- Check Helios for any new alerts related to the change.
- Verify system metrics return to expected baseline within 5 minutes.
- Notify the team via the #sre-ops channel.
- Update the runbook documentation if the procedure deviated from the documented steps.

### Step 5: Escalation

If any step in this procedure fails:
1. Roll back any partially applied changes.
2. Document the failure in the incident tracking system.
3. Escalate to Tier 2 via the on-call rotation.
4. Reference the troubleshooting guide for additional diagnostic steps.

## Related Documents

  - [Data Pipeline Backlog Mercury Worker Failure](incident-2025-10-23-v1-data-pipeline-backlog-mercury-worker-failure.txt)
  - [Unplanned DNS Migration Causes Intermittent Failures](incident-2025-09-19-v1-unplanned-dns-migration-causes-intermittent-failures.txt)
  - [Mercury Connector Failing with SSL Error](troubleshoot-2026-01-18-v2-mercury-connector-failing-with-ssl-error.md)
  - [Kafka Consumer Lag Spikes](troubleshoot-2026-01-22-v2-final-kafka-consumer-lag-spikes.md)

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-06-15 | Platform Team | Initial version |
| 2.0 | 2025-11-19 | SRE Team | Updated verification steps and escalation path |
