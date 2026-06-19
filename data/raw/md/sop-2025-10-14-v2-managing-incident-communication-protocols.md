# Managing Incident Communication Protocols

**Category:** Standard Operating Procedure  
**Company:** NexusCore Technologies  
**Product:** PulseWatch  
**Date:** 2025-10-14  

## Purpose

This document defines the standard operating procedure for managing incident communication protocols within the PulseWatch ecosystem. All on-call engineers and platform team members must follow this procedure to ensure consistent and reliable outcomes.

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

Follow the specific technical steps required for managing incident communication protocols:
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

  - [Helios Dashboard Query Timeout Due to Large Dataset](incident-2026-02-10-v2-helios-dashboard-query-timeout-due-to-large-dataset.txt)
  - [Alert Storm During Peak Holiday Traffic](incident-2026-01-12-v1-alert-storm-during-peak-holiday-traffic.md)
  - [Vault Secrets Rotation Not Propagating](troubleshoot-2026-01-02-v2-vault-secrets-rotation-not-propagating.txt)
  - [Helios Dashboard Not Loading Metrics](troubleshoot-2026-01-04-v2-helios-dashboard-not-loading-metrics.txt)

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-06-15 | Platform Team | Initial version |
| 2.0 | 2025-10-14 | SRE Team | Updated verification steps and escalation path |
