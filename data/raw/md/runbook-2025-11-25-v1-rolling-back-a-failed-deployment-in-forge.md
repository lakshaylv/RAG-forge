# Deployment Runbook: Rolling Back a Failed Deployment in Forge

**Category:** Deployment Runbook  
**Company:** NexusCore Technologies  
**Environment:** Production  
**Date:** 2025-11-25  

## Overview

This runbook describes the steps required to deploy rolling back a failed the service in forge. Following these steps in order ensures a consistent, auditable, and safe deployment process.

## Pre-Deployment Checks

- [ ] All CI/CD pipelines for the target service are passing on the main branch.
- [ ] Required approvals have been obtained in the Forge deployment console.
- [ ] The target environment has sufficient capacity (CPU, memory, storage).
- [ ] Recent backups of critical data have been completed and verified.
- [ ] The maintenance window has been announced in #sre-ops.
- [ ] Rollback plan has been reviewed and approved.

## Deployment Steps

### Phase 1: Preparation

1. Verify the current version in production via the Helios dashboard.
2. Confirm the artifact version to be deployed in the Forge console.
3. Notify the on-call team via Slack that deployment is starting.
4. Create a snapshot of critical database tables if applicable.

### Phase 2: Execution

1. Switch the Forge deployment pipeline to the target version.
2. Deploy to the canary instance first and monitor for 5 minutes.
3. Verify canary health via PulseWatch alerts and Helios metrics.
4. Proceed with rolling deployment across the remaining instances.
5. Monitor deployment progress in the Forge console.

### Phase 3: Validation

1. Run smoke tests against the production API endpoint.
2. Verify key metrics in Helios are within expected ranges.
3. Check that PulseWatch alerts are not firing for the deployed service.
4. Confirm log ingestion is working in the Mercury pipeline.

## Rollback Procedure

If the deployment causes issues:
1. Initiate rollback in the Forge console.
2. Forge will automatically redeploy the previous version.
3. Verify rollback completion via Helios.
4. Announce rollback and next steps in #sre-ops.

## Post-Deployment

- Update the deployment tracker in the internal wiki.
- Document any deviations from this runbook.
- Share deployment summary in the team standup channel.

## Related Documents

  - [Responding to Critical Alerts in PulseWatch](sop-2026-01-05-v2-final-responding-to-critical-alerts-in-pulsewatch.txt)
  - [Performing Version Rollbacks in Forge](sop-2025-09-19-v2-final-performing-version-rollbacks-in-forge.txt)
  - [Data Lake Architecture on S3 and DuckDB](arch-2025-12-08-v1-data-lake-architecture-on-s3-and-duckdb.md)
  - [DuckDB Metadata Warehouse Schema Design](arch-2025-11-14-v2-final-duckdb-metadata-warehouse-schema-design.md)
