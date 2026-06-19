"""
NexusCore Technologies — Enterprise Knowledge Corpus Generator

Generates 175 realistic enterprise documents across 10 categories
in Markdown, TXT, and DOCX formats.
"""

import os
import random
from datetime import datetime, timedelta
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

random.seed(42)

# ── Company & System Definitions ────────────────────────────────────────────

COMPANY = "NexusCore Technologies"
PRODUCT = "PulseWatch"
TAGLINE = "Real-time infrastructure monitoring and alerting"
DOMAIN = "nexuscore.io"

SYSTEMS = {
    "Mercury": {"type": "Data pipeline", "desc": "Streaming data ingestion and processing"},
    "Aegis": {"type": "Access control", "desc": "Identity and access management"},
    "Forge": {"type": "Deployment", "desc": "CI/CD and deployment orchestration"},
    "Helios": {"type": "Observability", "desc": "Dashboards and visualization"},
    "PulseWatch": {"type": "Monitoring", "desc": "Infrastructure monitoring and alerting"},
}

INFRA = {
    "aws_region": "us-east-1",
    "k8s_cluster": "nexus-prod-eks",
    "db_instance": "nexus-prod-postgres-01",
    "kafka_cluster": "nexus-events-kafka",
    "mercury_cluster": "mercury-prod-cluster",
    "storage_bucket": "nexuscore-data-lake",
    "vpc": "vpc-nexus-prod",
}

TEAMS = {
    "platform": "Platform Engineering",
    "sre": "Site Reliability Engineering",
    "data": "Data Engineering",
    "sec": "Security",
    "infra": "Infrastructure",
    "product": "Product",
}

CONTACTS = {
    "oncall_sre": "sre-team@nexuscore.io",
    "oncall_data": "data-team@nexuscore.io",
    "oncall_sec": "security@nexuscore.io",
    "support": "support@nexuscore.io",
}

# ── Utility ─────────────────────────────────────────────────────────────────

def random_date(base=None, days_range=180):
    base = base or datetime(2026, 3, 1)
    offset = random.randint(-days_range, 0)
    d = base + timedelta(days=offset)
    return d.strftime("%Y-%m-%d")


def doc_id(cat, idx):
    return f"{cat}-{idx:03d}"


def make_filename(cat_short, date_str, version_str, topic_slug, ext):
    return f"{cat_short}-{date_str}-{version_str}-{topic_slug}.{ext}"


# ── Cross-Reference System ──────────────────────────────────────────────────

# Document registry — populated at generation time, used for cross-references
_doc_registry = {}  # doc_id -> {"title": ..., "category": ..., "filename": ...}

def register_doc(docid, title, category, filename):
    _doc_registry[docid] = {"title": title, "category": category, "filename": filename}


def find_refs(category, count=2):
    """Find up to `count` references from a given category."""
    candidates = [k for k, v in _doc_registry.items() if v["category"] == category]
    if not candidates:
        return []
    chosen = random.sample(candidates, min(count, len(candidates)))
    return [(c, _doc_registry[c]["title"]) for c in chosen]


# ── Document Specs ──────────────────────────────────────────────────────────

CAT_SHORT = {
    "SOPs": "sop",
    "Incident reports": "incident",
    "Deployment runbooks": "runbook",
    "Onboarding guides": "onboard",
    "Meeting notes": "meeting",
    "Architecture notes": "arch",
    "Troubleshooting guides": "troubleshoot",
    "Data pipeline documentation": "datapipeline",
    "Backup and recovery procedures": "backup",
    "Operational checklists": "checklist",
}

def build_specs():
    specs = []

    # ── SOPs ──────────────────────────────────────────────────────────────
    sop_topics = [
        ("Responding to Critical Alerts in PulseWatch", "v2-final"),
        ("Escalating Incidents to Tier 2 Support", "v2-final"),
        ("Performing Database Health Checks", "v1"),
        ("Rotating TLS Certificates", "v2-final"),
        ("Managing User Access via Aegis", "v2"),
        ("Conducting Post-Mortem Reviews", "v1"),
        ("Deploying Configuration Changes", "v2-final"),
        ("Monitoring Kafka Consumer Lag", "v1"),
        ("Handling Data Pipeline Failures in Mercury", "v2"),
        ("Performing Log Collection and Analysis", "v1"),
        ("Managing Kubernetes Node Health", "v2-final"),
        ("Creating and Managing Dashboards in Helios", "v1"),
        ("Performing Version Rollbacks in Forge", "v2-final"),
        ("Managing API Rate Limits", "v2"),
        ("Handling Security Incident Response", "v1"),
        ("Conducting Weekly Infrastructure Reviews", "v2"),
        ("Managing SSL Certificate Lifecycle", "v1"),
        ("Handling Database Migration Rollbacks", "v2-final"),
        ("Performing Capacity Planning Assessments", "v1"),
        ("Managing Incident Communication Protocols", "v2"),
        ("Conducting Vulnerability Scanning", "v1"),
        ("Performing User Access Audits in Aegis", "v2-final"),
        ("Handling Third-Party Integration Failures", "v1"),
    ]
    for i, (topic, ver) in enumerate(sop_topics, 1):
        specs.append({
            "cid": i, "category": "SOPs",
            "topic": topic, "version": ver,
            "cross_ref_cats": ["Incident reports", "Troubleshooting guides"],
        })

    # ── Incident Reports ──────────────────────────────────────────────────
    inc_topics = [
        ("Production Outage Database Connection Pool Exhaustion", "v1"),
        ("Partial Service Degradation Kafka Cluster Outage", "v1"),
        ("Memory Leak in PulseWatch Alert Processor", "v1"),
        ("TLS Certificate Expiry Causes API Outage", "v1"),
        ("Data Pipeline Backlog Mercury Worker Failure", "v1"),
        ("Kubernetes Node Failure in us-east-1", "v2"),
        ("Slow Query Performance Degradation on Postgres", "v1"),
        ("Authentication Service Outage Aegis SSO Failure", "v2"),
        ("Disk Space Exhaustion on Metrics Storage", "v1"),
        ("Network Latency Spike Cross-Region Replication", "v1"),
        ("Deployment Failure Schema Migration Conflict", "v2"),
        ("Alert Storm During Peak Holiday Traffic", "v1"),
        ("DNS Resolution Failure Third-Party API Dependency", "v1"),
        ("Unauthorized Access Attempt on Helios Dashboard", "v2"),
        ("Backup Restoration Failure During DR Drill", "v1"),
        ("Partial Outage in Mercury Pipeline Processing", "v1"),
        ("Helios Dashboard Rendering Failures", "v2"),
        ("Aegis Token Expiry Causes API Outage", "v1"),
        ("Postgres Connection Limit Exceeded During Traffic Spike", "v2"),
        ("Forge Deployment Pipeline Stuck in Pending State", "v1"),
        ("Data Lake Partition Corruption in Mercury Pipeline", "v2"),
        ("PulseWatch Agent Crash on Edge Nodes", "v1"),
        ("Kafka Topic Replication Factor Degraded", "v2"),
        ("S3 Bucket Policy Misconfiguration Causes Data Inaccessibility", "v1"),
        ("Cross-Region Failover Fails During Testing", "v2"),
        ("Secrets Rotation Failure in Vault", "v1"),
        ("Helios Dashboard Query Timeout Due to Large Dataset", "v2"),
        ("Container Image Pull Failure in EKS", "v1"),
        ("Mercury Dead Letter Queue Exhaustion", "v2"),
        ("Unplanned DNS Migration Causes Intermittent Failures", "v1"),
    ]
    for i, (topic, ver) in enumerate(inc_topics, 1):
        specs.append({
            "cid": i, "category": "Incident reports",
            "topic": topic, "version": ver,
            "cross_ref_cats": ["SOPs", "Troubleshooting guides"],
        })

    # ── Deployment Runbooks ────────────────────────────────────────────────
    run_topics = [
        ("Deploying PulseWatch to Production EKS", "v2-final"),
        ("Rolling Back a Failed Deployment in Forge", "v1"),
        ("Deploying Mercury Pipeline Update", "v2-final"),
        ("Upgrading Postgres Database in Production", "v1"),
        ("Deploying Aegis Access Control Module", "v2"),
        ("Helios Dashboard Deployment to Staging", "v1"),
        ("Zero-Downtime Kafka Cluster Upgrade", "v2-final"),
        ("PulseWatch Agent Rollout to Edge Nodes", "v1"),
        ("Canary Deployment for Config Changes in Forge", "v2-final"),
        ("Deploying TLS Certificate Renewal via Forge", "v1"),
        ("Airgap Environment Deployment Procedure", "v2"),
        ("Emergency Patch Deployment Process", "v2-final"),
        ("Migrating Postgres to New Instance Type", "v1"),
        ("Deploying Mercury Connector Updates", "v2"),
        ("Helios Dashboard Version Upgrade", "v2-final"),
        ("EKS Cluster Node Group Upgrade", "v1"),
        ("Deploying Vault Secrets Rotation", "v2"),
        ("Prometheus and Grafana Stack Deployment", "v2-final"),
        ("DuckDB Metadata Warehouse Deployment", "v1"),
        ("Deploying Rate Limiting Configuration Updates", "v2"),
    ]
    for i, (topic, ver) in enumerate(run_topics, 1):
        specs.append({
            "cid": i, "category": "Deployment runbooks",
            "topic": topic, "version": ver,
            "cross_ref_cats": ["SOPs", "Architecture notes"],
        })

    # ── Onboarding Guides ──────────────────────────────────────────────────
    onboard_topics = [
        ("New Engineer Onboarding Week 1 Guide", "v2-final"),
        ("Access Provisioning via Aegis", "v1"),
        ("Setting Up Local Development Environment", "v2-final"),
        ("PulseWatch Developer Onboarding Guide", "v1"),
        ("Data Engineering Team Onboarding", "v2"),
        ("SRE Team Onboarding", "v1"),
        ("Understanding the Mercury Pipeline", "v2-final"),
        ("Observability Tooling Overview for New Hires", "v1"),
        ("On-Call Rotation Training Manual", "v2"),
        ("Security Awareness and Compliance Training", "v2-final"),
        ("Kubernetes and EKS Environment Setup", "v1"),
        ("Helios Dashboard User Training", "v2"),
        ("Forge CI/CD Pipeline Onboarding", "v2-final"),
        ("DuckDB and Data Warehouse Access Guide", "v1"),
        ("Incident Response Process Training", "v2"),
        ("Cross-Team Collaboration Guidelines", "v2-final"),
        ("Remote Work Best Practices and Tools", "v1"),
    ]
    for i, (topic, ver) in enumerate(onboard_topics, 1):
        specs.append({
            "cid": i, "category": "Onboarding guides",
            "topic": topic, "version": ver,
            "cross_ref_cats": ["Architecture notes", "Operational checklists"],
        })

    # ── Meeting Notes ──────────────────────────────────────────────────────
    meeting_topics = [
        ("Sprint Planning PulseWatch Alert Redesign", "v1"),
        ("Incident Retrospective DBCONN-2025", "v1"),
        ("Architecture Review Mercury Pipeline v3", "v2"),
        ("Quarterly Infrastructure Review Q4", "v1"),
        ("Data Team Sync Pipeline Optimization", "v1"),
        ("Security Posture Review and Aegis Audit", "v2"),
        ("Kubernetes Migration Planning Session", "v1"),
        ("On-Call Process Improvement Working Group", "v1"),
        ("Post-Mortem Review TLS Certificate Outage", "v2"),
        ("Product Roadmap Review PulseWatch Q1", "v1"),
        ("Mercury Pipeline Performance Tuning Discussion", "v2"),
        ("Q4 OKR Planning for Platform Engineering", "v1"),
        ("Cross-Team Incident Response Drill Debrief", "v2"),
        ("Helios Dashboard Redesign Requirements", "v1"),
        ("Database Migration Strategy Review", "v2"),
        ("Vault Secrets Management Migration Planning", "v1"),
        ("DuckDB Warehouse Schema Review", "v2"),
        ("SRE Team Quarterly Resource Planning", "v1"),
    ]
    for i, (topic, ver) in enumerate(meeting_topics, 1):
        specs.append({
            "cid": i, "category": "Meeting notes",
            "topic": topic, "version": ver,
            "cross_ref_cats": ["Incident reports", "Architecture notes"],
        })

    # ── Architecture Notes ──────────────────────────────────────────────────
    arch_topics = [
        ("PulseWatch Alert Pipeline Architecture", "v2-final"),
        ("Mercury Data Ingestion Architecture", "v1"),
        ("Aegis Authentication and Authorization Flow", "v2"),
        ("Helios Dashboard Data Model", "v1"),
        ("Multi-Region Deployment Topology", "v2-final"),
        ("Kafka Event Bus Architecture", "v1"),
        ("Postgres Replication and Sharding Strategy", "v2"),
        ("Observability Stack Overview Helios and PulseWatch", "v1"),
        ("Network Architecture and VPC Design", "v2-final"),
        ("Data Lake Architecture on S3 and DuckDB", "v1"),
        ("Forge CI/CD Pipeline Architecture", "v2"),
        ("Mercury Stream Processing Architecture", "v2-final"),
        ("PulseWatch Alert Aggregation Engine Design", "v1"),
        ("Aegis Role-Based Access Control Model", "v2"),
        ("DuckDB Metadata Warehouse Schema Design", "v2-final"),
    ]
    for i, (topic, ver) in enumerate(arch_topics, 1):
        specs.append({
            "cid": i, "category": "Architecture notes",
            "topic": topic, "version": ver,
            "cross_ref_cats": ["Data pipeline documentation", "Deployment runbooks"],
        })

    # ── Troubleshooting Guides ──────────────────────────────────────────────
    ts_topics = [
        ("PulseWatch Alerts Not Firing", "v2-final"),
        ("Mercury Pipeline Stuck Processing", "v1"),
        ("Kafka Consumer Lag Spikes", "v2-final"),
        ("Postgres Query Performance Degradation", "v1"),
        ("Helios Dashboard Not Loading Metrics", "v2"),
        ("Aegis Authentication Failures", "v1"),
        ("Kubernetes Pod CrashLoopBackOff", "v2-final"),
        ("TLS Handshake Failures on Public Endpoints", "v1"),
        ("Forge Deployment Pipeline Hanging", "v2"),
        ("API Rate Limit Exceeded Unexpectedly", "v2-final"),
        ("Postgres Replication Lag Exceeding Threshold", "v1"),
        ("Mercury Connector Failing with SSL Error", "v2"),
        ("Helios Dashboard Query Timeout Errors", "v2-final"),
        ("PulseWatch Agent Not Reporting Metrics", "v1"),
        ("Aegis Token Refresh Failures", "v2"),
        ("EKS Node Not Joining Cluster", "v2-final"),
        ("DuckDB Query Execution Failures", "v1"),
        ("Vault Secrets Rotation Not Propagating", "v2"),
    ]
    for i, (topic, ver) in enumerate(ts_topics, 1):
        specs.append({
            "cid": i, "category": "Troubleshooting guides",
            "topic": topic, "version": ver,
            "cross_ref_cats": ["SOPs", "Incident reports"],
        })

    # ── Data Pipeline Documentation ─────────────────────────────────────────
    dp_topics = [
        ("Mercury Pipeline Data Flow Overview", "v2-final"),
        ("Mercury Source Connectors Configuration Guide", "v1"),
        ("DuckDB Metadata Warehouse Schema", "v2"),
        ("Mercury Transform and Enrich Stage", "v1"),
        ("Mercury Sink Connectors and Destinations", "v2-final"),
        ("Data Quality Checks and Validation Rules", "v1"),
        ("Pipeline Monitoring and Alerting in Helios", "v2"),
        ("Schema Registry and Compatibility Rules", "v2-final"),
        ("Mercury Dead Letter Queue Management", "v1"),
        ("Pipeline Metrics Collection and Reporting", "v2"),
        ("Mercury Connector Deployment via Forge", "v2-final"),
        ("Data Partitioning and Retention Policies", "v1"),
        ("Mercury Pipeline Error Handling Patterns", "v2"),
        ("End-to-End Pipeline Testing Framework", "v2-final"),
        ("Mercury Pipeline Capacity Planning Guide", "v1"),
    ]
    for i, (topic, ver) in enumerate(dp_topics, 1):
        specs.append({
            "cid": i, "category": "Data pipeline documentation",
            "topic": topic, "version": ver,
            "cross_ref_cats": ["Architecture notes", "SOPs"],
        })

    # ── Backup and Recovery Procedures ─────────────────────────────────────
    bu_topics = [
        ("Postgres Database Backup and Restore", "v2-final"),
        ("Kafka Topic Data Backup and Recovery", "v1"),
        ("Mercury Pipeline State Backup", "v2"),
        ("Aegis Configuration Backup Procedure", "v1"),
        ("Full Disaster Recovery Runbook", "v2-final"),
        ("Helios Dashboard Configuration Backup", "v2"),
        ("S3 Data Lake Backup and Replication", "v1"),
        ("Forge Pipeline Configuration Backup", "v2"),
        ("PulseWatch Alert Rules and Dashboard Backup", "v2-final"),
        ("DuckDB Metadata Warehouse Backup", "v2"),
    ]
    for i, (topic, ver) in enumerate(bu_topics, 1):
        specs.append({
            "cid": i, "category": "Backup and recovery procedures",
            "topic": topic, "version": ver,
            "cross_ref_cats": ["SOPs", "Deployment runbooks"],
        })

    # ── Operational Checklists ─────────────────────────────────────────────
    cl_topics = [
        ("Weekly Production Health Check", "v2-final"),
        ("Pre-Deployment Validation Checklist", "v1"),
        ("End-of-Week Handover Checklist", "v2"),
        ("Monthly Security Review Checklist", "v2-final"),
        ("Quarterly DR Drill Checklist", "v1"),
        ("New Service Onboarding Checklist", "v2"),
        ("Post-Incident Review Checklist", "v2-final"),
        ("Vendor Security Review Checklist", "v1"),
        ("Database Maintenance Window Checklist", "v2"),
    ]
    for i, (topic, ver) in enumerate(cl_topics, 1):
        specs.append({
            "cid": i, "category": "Operational checklists",
            "topic": topic, "version": ver,
            "cross_ref_cats": ["SOPs", "Deployment runbooks"],
        })

    return specs


# ── Content Templates ───────────────────────────────────────────────────────

def sop_content(topic, date_str, cross_refs):
    topic_lower = topic.lower()
    ref_lines = "\n".join(f"  - [{title}]({fname})" for cid, title, fname in cross_refs)

    return f"""# {topic}

**Category:** Standard Operating Procedure  
**Company:** {COMPANY}  
**Product:** {PRODUCT}  
**Date:** {date_str}  

## Purpose

This document defines the standard operating procedure for {topic_lower} within the {PRODUCT} ecosystem. All on-call engineers and platform team members must follow this procedure to ensure consistent and reliable outcomes.

## Scope

This procedure applies to all production and staging environments managed by {COMPANY}. Engineers on the SRE and Platform Engineering rotations are the primary audience.

## Prerequisites

- Access to {PRODUCT} dashboard with admin privileges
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

Follow the specific technical steps required for {topic_lower}:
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

{ref_lines}

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-06-15 | Platform Team | Initial version |
| 2.0 | {date_str} | SRE Team | Updated verification steps and escalation path |
"""


def incident_content(topic, date_str, cross_refs):
    parts = topic.split(" ", 1)
    severity = random.choice(["SEV1", "SEV2"])
    root_cause_map = {
        "Database": "Connection pool exhaustion caused by connection leak in the PulseWatch alert processor.",
        "Kafka": "Kafka broker node failed due to disk space exhaustion on the persistent volume.",
        "Memory": "Memory leak in the PulseWatch alert aggregation module caused gradual OOM kills.",
        "TLS": "Automated certificate renewal failed due to expired service principal credentials.",
        "Pipeline": "Mercury worker pod OOM-killed during a large backfill operation.",
        "Kubernetes": "AWS EC2 instance hosting the Kubernetes node experienced hardware degradation.",
        "Slow": "Missing index on the events table caused sequential scans during peak traffic.",
        "Authentication": "Aegis SSO certificate expired causing all authentication requests to fail.",
        "Disk": "Log rotation was not configured for the metrics storage volume.",
        "Network": "AWS Transit Gateway attachment reached connection limit.",
        "Deployment": "Flyway schema migration script contained a breaking change in indexes.",
        "Alert": "New monitoring agent version emitted duplicate alerts for the same metric.",
        "DNS": "AWS Route53 health check failed due to incorrect resolver configuration.",
        "Unauthorized": "API key for a former employee was not rotated after offboarding.",
        "Backup": "WAL-G backup script failed due to misconfigured S3 lifecycle policy.",
        "Helios": "Helios dashboard service encountered an unhandled exception during data aggregation.",
        "Aegis": "Aegis token service failed to validate refresh tokens due to clock skew.",
        "Postgres": "Postgres connection pool configuration was too low for the traffic surge.",
        "Partition": "Mercury pipeline partition file was corrupted due to incomplete write operation.",
        "Crash": "PulseWatch agent on edge nodes failed due to incompatible kernel module version.",
        "S3": "S3 bucket policy was inadvertently updated with incorrect principal ARN.",
        "Failover": "Cross-region failover script contained a stale DNS zone ID reference.",
        "Secrets": "Vault rotation agent failed to update secrets due to expired service token.",
        "Container": "EKS container image pull failed due to expired ECR authorization token.",
        "Dead": "Mercury dead letter queue grew beyond retention limit due to schema mismatch.",
        "Migration": "Unplanned DNS migration was initiated without proper change management approval.",
    }
    root_cause = "Root cause undetermined."
    for key, val in root_cause_map.items():
        if key in topic:
            root_cause = val
            break

    impact = random.choice([
        "Service degradation for 45 minutes affecting all customer-facing dashboards.",
        "Complete production outage for 23 minutes during peak traffic hours.",
        "Partial data loss in the Mercury pipeline affecting approximately 2 hours of events.",
        "Increased latency of 3000ms for API responses affecting approximately 15% of users.",
        "Inability to deploy changes for 4 hours until the pipeline was restored.",
    ])

    topic_lower = topic.lower()
    ref_lines = "\n".join(f"  - [{title}]({fname})" for cid, title, fname in cross_refs)

    return f"""# Incident Report: {topic}

**Severity:** {severity}  
**Date:** {date_str}  
**Reported by:** SRE On-Call  
**Duration:** {random.randint(15, 180)} minutes  

## Summary

On {date_str}, {COMPANY} experienced a production incident involving {topic_lower}. The incident was detected by {PRODUCT} automated alerting and escalated to the SRE on-call rotation.

## Impact

{impact}

## Timeline

| Time (UTC) | Event |
|------------|-------|
| {date_str}T08:15 | {PRODUCT} alert triggered for anomalous metric. |
| +5 min | On-call engineer acknowledged the alert. |
| +12 min | Initial assessment completed. Incident escalated to Tier 2. |
| +25 min | Root cause identified as {root_cause.split(".")[0].lower()}. |
| +40 min | Mitigation steps initiated. |
| +65 min | Service restored to normal operation. |
| +90 min | Post-incident review initiated. |

## Root Cause Analysis

{root_cause}

## Resolution

The following actions were taken to resolve the incident:
1. Affected services were restarted in the correct order.
2. Configuration was updated to prevent recurrence.
3. Monitoring thresholds were adjusted in {PRODUCT}.
4. The engineering team was notified for follow-up investigation.

## Action Items

- [ ] Add monitoring alert for the identified failure mode.
- [ ] Update the relevant SOP with the lessons learned.
- [ ] Schedule a post-mortem meeting within 5 business days.
- [ ] Review and update the runbook for this scenario.

## Related Documents

{ref_lines}
"""


def runbook_content(topic, date_str, cross_refs):
    ref_lines = "\n".join(f"  - [{title}]({fname})" for cid, title, fname in cross_refs)

    return f"""# Deployment Runbook: {topic}

**Category:** Deployment Runbook  
**Company:** {COMPANY}  
**Environment:** Production  
**Date:** {date_str}  

## Overview

This runbook describes the steps required to deploy {topic.lower().replace("deploying ", "").replace("deployment", "the service")}. Following these steps in order ensures a consistent, auditable, and safe deployment process.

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
3. Verify canary health via {PRODUCT} alerts and Helios metrics.
4. Proceed with rolling deployment across the remaining instances.
5. Monitor deployment progress in the Forge console.

### Phase 3: Validation

1. Run smoke tests against the production API endpoint.
2. Verify key metrics in Helios are within expected ranges.
3. Check that {PRODUCT} alerts are not firing for the deployed service.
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

{ref_lines}
"""


def onboarding_content(topic, date_str, cross_refs):
    ref_lines = "\n".join(f"  - [{title}]({fname})" for cid, title, fname in cross_refs)

    return f"""# Onboarding Guide: {topic}

**Category:** Onboarding Guide  
**Company:** {COMPANY}  
**Date:** {date_str}  

## Welcome to {COMPANY}

This guide will help you get started with your role at {COMPANY}. Our mission is to provide the best infrastructure monitoring experience through {PRODUCT}, and your contributions will help us achieve that goal.

## Prerequisites

Before starting, ensure you have:
- A company laptop with the standard development image
- Access to the corporate VPN
- Your Aegis account credentials
- Access to the team collaboration tools

## Getting Started

### Week 1: Environment Setup and Orientation

1. Complete your workstation setup following the development environment guide.
2. Meet your team members and assigned mentor.
3. Review the company architecture documentation.
4. Set up access to {PRODUCT}, Helios, Mercury, and Aegis.
5. Complete the security awareness training module.
6. Review the on-call rotation schedule and expectations.

### Week 2: Deep Dive

1. Walk through the Mercury data pipeline with a team member.
2. Review recent incident reports to understand common failure modes.
3. Participate in the weekly team standup meetings.
4. Complete the first small task assigned by your mentor.
5. Review the SOPs relevant to your team area.

### Weeks 3-4: Independent Contributions

1. Take ownership of a small, well-defined task.
2. Participate in the on-call rotation shadowing.
3. Contribute to a code review.
4. Present a summary of your learnings to the team.

## Key Resources

- Internal Wiki: https://wiki.{DOMAIN}
- Incident Tracker: https://incidents.{DOMAIN}
- Forge Deployment Console: https://forge.{DOMAIN}
- Helios Dashboards: https://helios.{DOMAIN}

## Important Contacts

- IT Support: it-support@{DOMAIN}
- Security Team: {CONTACTS["oncall_sec"]}
- SRE On-Call: {CONTACTS["oncall_sre"]}

## Related Documents

{ref_lines}
"""


def meeting_content(topic, date_str, cross_refs):
    ref_lines = "\n".join(f"  - [{title}]({fname})" for cid, title, fname in cross_refs)

    return f"""# Meeting Notes: {topic}

**Category:** Meeting Notes  
**Company:** {COMPANY}  
**Date:** {date_str}  
**Facilitator:** TBD  

## Attendees

- Platform Engineering Team
- SRE Team Representatives
- Data Engineering Lead

## Agenda

1. Review of previous action items
2. Discussion on {topic}
3. Decision points and open questions
4. Action items and owners

## Discussion Summary

### Key Points

The team discussed the current state of {topic} and identified several areas requiring attention. The primary concerns revolved around system reliability, team capacity, and alignment with the product roadmap.

### Technical Discussion

Several technical approaches were evaluated:
- Approach A: Incremental improvements to the existing system.
- Approach B: A redesign based on lessons learned from recent incidents.
- Approach C: Phased migration with parallel running of old and new systems.

The team leaned toward an approach that balances short-term stability with long-term architectural improvements.

### Decisions

1. The team agreed to prioritize documentation updates for the affected systems.
2. A follow-up deep dive session will be scheduled within two weeks.
3. The proposed changes will be reviewed against the current incident trends.

## Action Items

| Action Item | Owner | Due Date |
|-------------|-------|----------|
| Document the current system state | Platform Team | +7 days |
| Schedule follow-up architecture review | SRE Lead | +3 days |
| Update related runbooks with lessons learned | On-call rotation | +14 days |

## Next Meeting

A follow-up meeting will be scheduled to review progress on the action items and finalize the technical approach.

## Related Documents

{ref_lines}
"""


def arch_content(topic, date_str, cross_refs):
    ref_lines = "\n".join(f"  - [{title}]({fname})" for cid, title, fname in cross_refs)

    return f"""# Architecture Note: {topic}

**Category:** Architecture Note  
**Company:** {COMPANY}  
**Date:** {date_str}  

## Overview

This document describes the architecture and design decisions for {topic.lower()}. The system is part of {PRODUCT}, the infrastructure monitoring platform at {COMPANY}.

## System Context

The component described in this note operates within the broader {COMPANY} ecosystem, which includes:
- **Mercury:** Real-time data ingestion pipeline.
- **Aegis:** Identity and access management service.
- **Forge:** CI/CD and deployment orchestration.
- **Helios:** Observability and visualization platform.
- **PulseWatch:** Core monitoring and alerting engine.

## Design Goals

1. **Reliability:** The system must maintain 99.95% uptime.
2. **Scalability:** Support 10x growth in data volume without architectural changes.
3. **Observability:** All components must emit structured logs and metrics.
4. **Security:** Data in transit and at rest must be encrypted.

## Architecture Details

### Component Model

The system follows a layered architecture:
- **Ingestion Layer:** Accepts data from multiple sources through standardized APIs.
- **Processing Layer:** Transforms and enriches data using the Mercury pipeline.
- **Storage Layer:** Persists data in Postgres, Kafka topics, and S3-backed DuckDB.
- **Serving Layer:** Exposes data through REST APIs and WebSocket connections.

### Data Flow

1. Data enters the system through the ingestion API.
2. Mercury validates, transforms, and routes the data.
3. Processed data is stored in the appropriate backend.
4. Downstream consumers access data through the serving layer.

### Deployment Topology

The system is deployed across multiple AWS availability zones in us-east-1. Kubernetes on EKS manages container orchestration. Each microservice runs with at least 3 replicas spread across availability zones.

## Key Decisions

| Decision | Rationale |
|----------|-----------|
| Event-driven architecture using Kafka | Decouples producers from consumers |
| DuckDB for analytical queries | Fast columnar storage for metadata |
| EKS for container orchestration | AWS-native Kubernetes management |

## Future Considerations

- Multi-region active-active deployment.
- Real-time streaming analytics on the Mercury pipeline.
- Machine learning-based anomaly detection in PulseWatch.

## Related Documents

{ref_lines}
"""


def troubleshoot_content(topic, date_str, cross_refs):
    ref_lines = "\n".join(f"  - [{title}]({fname})" for cid, title, fname in cross_refs)

    return f"""# Troubleshooting Guide: {topic}

**Category:** Troubleshooting Guide  
**Company:** {COMPANY}  
**Product:** {PRODUCT}  
**Date:** {date_str}  

## Symptom

The symptom described in this guide is: {topic}. Operators may observe this issue through {PRODUCT} alerts, Helios dashboard anomalies, or user reports.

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
1. Escalate to the SRE on-call team via {CONTACTS["oncall_sre"]}.
2. Open an incident ticket in the incident tracker.
3. Notify the relevant product team for further investigation.

## Prevention

- Ensure monitoring alerts are configured for this symptom.
- Review and update this guide quarterly.
- Add automated tests to catch this failure mode in CI/CD.

## Related Documents

{ref_lines}
"""


def datapipeline_content(topic, date_str, cross_refs):
    ref_lines = "\n".join(f"  - [{title}]({fname})" for cid, title, fname in cross_refs)

    return f"""# Data Pipeline Documentation: {topic}

**Category:** Data Pipeline Documentation  
**Company:** {COMPANY}  
**System:** Mercury  
**Date:** {date_str}  

## Overview

This document describes {topic.lower()} in the Mercury data pipeline at {COMPANY}. Mercury is the backbone of our data infrastructure, handling over 1 million events per minute across all production systems.

## Architecture Context

Mercury processes data from {PRODUCT} monitoring agents, application logs, infrastructure metrics, and business event streams. The pipeline is built on Kafka for message brokering and DuckDB for analytical metadata storage.

## Pipeline Stages

### Stage 1: Ingestion

Data enters Mercury through source connectors that read from various producers:
- PulseWatch monitoring agents
- Application log shippers
- Infrastructure metric collectors
- Business event trackers

Each source connector validates the data schema against the Schema Registry and tags the message with metadata.

### Stage 2: Transformation

The transform stage applies business logic to the incoming data:
- Data normalization and cleansing
- Enrichment with system metadata
- Aggregation for time-series metrics
- Routing to appropriate sink connectors

### Stage 3: Storage

Processed data is written to multiple sinks:
- Kafka topics for real-time consumers
- DuckDB tables for analytical queries
- S3-backed data lake for long-term retention
- Postgres for operational state

## Configuration

Key configuration parameters for this component:

```yaml
mercury:
  pipeline:
    batch_size: 1000
    max_lag_ms: 5000
    retry_attempts: 3
    dead_letter_topic: mercury-dlq
  schema_registry:
    url: http://schema-registry.mercury.svc:8081
    compatibility: BACKWARD
```

## Monitoring

Mercury exposes the following metrics in Helios:
- Events ingested per second
- Pipeline processing latency (p50, p95, p99)
- Error rate by stage
- Consumer lag per topic

## Related Documents

{ref_lines}
"""


def backup_content(topic, date_str, cross_refs):
    ref_lines = "\n".join(f"  - [{title}]({fname})" for cid, title, fname in cross_refs)

    return f"""# Backup and Recovery Procedure: {topic}

**Category:** Backup and Recovery  
**Company:** {COMPANY}  
**Date:** {date_str}  
**RPO:** 1 hour  
**RTO:** 4 hours  

## Overview

This document describes the backup and recovery procedure for {topic.lower()}. Regular backups are essential for maintaining business continuity and meeting our SLA commitments.

## Backup Configuration

### Schedule

| Component | Frequency | Retention | Type |
|-----------|-----------|-----------|------|
| Full backup | Daily at 02:00 UTC | 30 days | Physical |
| Incremental | Every 4 hours | 7 days | WAL |
| Transaction log | Continuous | 24 hours | Streaming |

### Storage Location

Backups are stored in the S3 bucket `{INFRA["storage_bucket"]}` in the us-east-1 region. Cross-region replication is configured to us-west-2 for disaster recovery.

## Backup Procedure

### Automated Backup

The backup process is automated through the Mercury pipeline and runs on the defined schedule:
1. Mercury triggers the backup job via the Forge cron scheduler.
2. The backup agent connects to the source system.
3. Data is exported in the appropriate format.
4. The backup is compressed, encrypted, and uploaded to S3.
5. A verification checksum is computed and stored in DuckDB.
6. Notification is sent to the #sre-backup Slack channel.

### Manual Backup

If an on-demand backup is required:
1. Log in to the Forge console.
2. Navigate to the Backup Jobs panel.
3. Select the target system for backup.
4. Click "Run Backup" and monitor the progress.
5. Verify the backup completion in the backup tracking dashboard.

## Recovery Procedure

### Restore Steps

1. Open the Forge console and navigate to Restore Jobs.
2. Select the backup to restore from the available list.
3. Choose the target environment for the restore.
4. Confirm the restore operation.
5. Monitor the restore progress in Helios.
6. Verify data integrity after restore completion.

### Validation

After restoration, run the following validation checks:
- Verify row counts match the expected values.
- Run application smoke tests against the restored data.
- Confirm that PulseWatch alerts are functioning correctly.

## Disaster Recovery

In the event of a full region failure:
1. Activate the DR plan by notifying the SRE lead.
2. Promote the us-west-2 replica to primary.
3. Update DNS records to point to the DR region.
4. Verify all systems are functional.
5. Document the failover for post-mortem analysis.

## Related Documents

{ref_lines}
"""


def checklist_content(topic, date_str, cross_refs):
    ref_lines = "\n".join(f"  - [{title}]({fname})" for cid, title, fname in cross_refs)

    return f"""# Operational Checklist: {topic}

**Category:** Operational Checklist  
**Company:** {COMPANY}  
**Date:** {date_str}  

## Purpose

This checklist ensures that all required tasks are completed for {topic.lower()}. Each item must be verified and signed off by the responsible team member.

## Checklist Items

### System Health

- [ ] All critical services are showing healthy status in Helios.
- [ ] No unacknowledged critical alerts in {PRODUCT}.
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

{ref_lines}
"""


# ── Renderers ──────────────────────────────────────────────────────────────

def render_md(spec, content):
    return content


def render_txt(spec, content):
    """Strip markdown formatting for plain text files."""
    import re
    txt = content
    txt = re.sub(r"^#+\s*", "", txt, flags=re.MULTILINE)
    txt = re.sub(r"\*\*([^*]+)\*\*", r"\1", txt)
    txt = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", txt)
    txt = re.sub(r"^\s*[-*]\s*", "  - ", txt, flags=re.MULTILINE)
    txt = re.sub(r"^\|\s*.*\s*\|", "", txt, flags=re.MULTILINE)
    txt = re.sub(r"\n{3,}", "\n\n", txt)
    txt = re.sub(r"```.*?\n", "", txt, flags=re.DOTALL)
    return txt.strip()


def render_docx(spec, content, filepath):
    """Render content as a formatted DOCX file."""
    import re
    doc = Document()

    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    lines = content.split("\n")
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line.startswith("# "):
            p = doc.add_heading(line[2:], level=1)
        elif line.startswith("## "):
            p = doc.add_heading(line[3:], level=2)
        elif line.startswith("### "):
            p = doc.add_heading(line[4:], level=3)
        elif line.startswith("- [") or line.startswith("- ["):
            p = doc.add_paragraph(line, style="List Bullet")
        elif line.startswith("| "):
            continue
        elif line.startswith("```"):
            continue
        elif re.match(r"^\d+\.\s", line):
            p = doc.add_paragraph(line, style="List Number")
        else:
            # Strip leftover markdown formatting
            clean = re.sub(r"\*\*([^*]+)\*\*", r"\1", line)
            clean = re.sub(r"__([^_]+)__", r"\1", clean)
            doc.add_paragraph(clean)

    doc.save(filepath)


# ── Generation ─────────────────────────────────────────────────────────────

CATEGORY_TO_FUNC = {
    "SOPs": sop_content,
    "Incident reports": incident_content,
    "Deployment runbooks": runbook_content,
    "Onboarding guides": onboarding_content,
    "Meeting notes": meeting_content,
    "Architecture notes": arch_content,
    "Troubleshooting guides": troubleshoot_content,
    "Data pipeline documentation": datapipeline_content,
    "Backup and recovery procedures": backup_content,
    "Operational checklists": checklist_content,
}

CATEGORY_EXT_COUNTS = {
    "SOPs": (100, 50, 25),
    "Incident reports": (100, 50, 25),
    "Deployment runbooks": (100, 50, 25),
    "Onboarding guides": (100, 50, 25),
    "Meeting notes": (100, 50, 25),
    "Architecture notes": (100, 50, 25),
    "Troubleshooting guides": (100, 50, 25),
    "Data pipeline documentation": (100, 50, 25),
    "Backup and recovery procedures": (100, 50, 25),
    "Operational checklists": (100, 50, 25),
}

MD_COUNTS = {
    "SOPs": 15, "Incident reports": 15, "Deployment runbooks": 12,
    "Onboarding guides": 10, "Meeting notes": 10, "Architecture notes": 10,
    "Troubleshooting guides": 10, "Data pipeline documentation": 8,
    "Backup and recovery procedures": 5, "Operational checklists": 5,
}

TXT_COUNTS = {
    "SOPs": 5, "Incident reports": 10, "Deployment runbooks": 5,
    "Onboarding guides": 5, "Meeting notes": 5, "Architecture notes": 3,
    "Troubleshooting guides": 5, "Data pipeline documentation": 5,
    "Backup and recovery procedures": 4, "Operational checklists": 3,
}

DOCX_COUNTS = {
    "SOPs": 3, "Incident reports": 5, "Deployment runbooks": 3,
    "Onboarding guides": 2, "Meeting notes": 3, "Architecture notes": 2,
    "Troubleshooting guides": 3, "Data pipeline documentation": 2,
    "Backup and recovery procedures": 1, "Operational checklists": 1,
}


def slugify(s):
    return s.lower().replace(" ", "-").replace("/", "-").replace("--", "-")


def generate():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw_dir = os.path.join(base_dir, "data", "raw")

    specs = build_specs()

    # ── Assign formats per spec ──────────────────────────────────────────
    # Scale MD/TXT/DOCX quotas proportionally to the actual number of
    # specs available per category.
    cat_specs = {}
    for spec in specs:
        cat_specs.setdefault(spec["category"], []).append(spec)

    for cat, cat_spec_list in cat_specs.items():
        n = len(cat_spec_list)
        target_total = MD_COUNTS[cat] + TXT_COUNTS[cat] + DOCX_COUNTS[cat]
        # Proportional allocation
        md_n = max(1, round(MD_COUNTS[cat] / target_total * n))
        txt_n = max(1, round(TXT_COUNTS[cat] / target_total * n))
        docx_n = n - md_n - txt_n
        if docx_n < 0:
            # Scale md_n and txt_n back to make room
            excess = -docx_n
            md_n = max(1, md_n - (excess * md_n) // (md_n + txt_n))
            txt_n = max(1, n - md_n)
            docx_n = 0

        pool = (["md"] * md_n + ["txt"] * txt_n + ["docx"] * docx_n)
        random.shuffle(pool)
        for i, spec in enumerate(cat_spec_list):
            spec["format"] = pool[i]

    # ── Register all documents for cross-referencing ─────────────────────
    cat_counter = {c: 0 for c in CAT_SHORT}

    for spec in specs:
        cat = spec["category"]
        cat_counter[cat] += 1
        idx = cat_counter[cat]
        short = CAT_SHORT[cat]
        date_str = random_date()
        ver = spec["version"]
        topic_slug = slugify(spec["topic"])
        ext = spec["format"]
        fname = make_filename(short, date_str, ver, topic_slug, ext)
        docid = doc_id(short, idx)
        register_doc(docid, spec["topic"], cat, fname)
        spec["docid"] = docid
        spec["filename"] = fname
        spec["date"] = date_str

    # ── Generate files ───────────────────────────────────────────────────
    generated = {"md": 0, "txt": 0, "docx": 0}
    errors = []

    for spec in specs:
        cat = spec["category"]
        fmt = spec["format"]
        content_fn = CATEGORY_TO_FUNC[cat]
        date_str = spec["date"]

        # Resolve cross-references
        refs = []
        for ref_cat in spec["cross_ref_cats"]:
            refs.extend(find_refs(ref_cat, count=2))
        # Deduplicate refs by docid
        seen_ids = set()
        deduped_refs = []
        for cid, title in refs:
            if cid not in seen_ids:
                seen_ids.add(cid)
                fname = _doc_registry[cid]["filename"]
                deduped_refs.append((cid, title, fname))

        content = content_fn(spec["topic"], date_str, deduped_refs)

        subdir = {"md": "md", "txt": "txt", "docx": "docx"}[fmt]
        out_dir = os.path.join(raw_dir, subdir)
        out_path = os.path.join(out_dir, spec["filename"])

        try:
            if fmt == "docx":
                render_docx(spec, content, out_path)
            else:
                rendered = render_md(spec, content)
                if fmt == "txt":
                    rendered = render_txt(spec, content)
                with open(out_path, "w") as f:
                    f.write(rendered)
            generated[fmt] += 1
        except Exception as e:
            errors.append(f"{spec['filename']}: {e}")

    return generated, errors


def main():
    print("=" * 60)
    print(f"{COMPANY} — Enterprise Knowledge Corpus Generator")
    print("=" * 60)

    generated, errors = generate()

    print(f"\nFiles generated:")
    print(f"  MD:   {generated['md']}")
    print(f"  TXT:  {generated['txt']}")
    print(f"  DOCX: {generated['docx']}")
    print(f"  Total: {sum(generated.values())}")

    if errors:
        print(f"\nErrors ({len(errors)}):")
        for err in errors:
            print(f"  - {err}")

    expected = sum(MD_COUNTS.values()) + sum(TXT_COUNTS.values()) + sum(DOCX_COUNTS.values())
    if sum(generated.values()) == expected:
        print(f"\n✓ Expected {expected} files — all generated successfully.")
    else:
        print(f"\n⚠ Expected {expected} files, got {sum(generated.values())}.")

    print()

    # Print file list summary
    for subdir in ["md", "txt", "docx"]:
        d = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                         "data", "raw", subdir)
        files = sorted(os.listdir(d))
        print(f"\n{subdir.upper()}/ ({len(files)} files):")
        for f in files[:5]:
            print(f"  {f}")
        if len(files) > 5:
            print(f"  ... and {len(files) - 5} more")


if __name__ == "__main__":
    main()
