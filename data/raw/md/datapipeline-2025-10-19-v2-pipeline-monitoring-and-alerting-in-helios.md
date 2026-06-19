# Data Pipeline Documentation: Pipeline Monitoring and Alerting in Helios

**Category:** Data Pipeline Documentation  
**Company:** NexusCore Technologies  
**System:** Mercury  
**Date:** 2025-10-19  

## Overview

This document describes pipeline monitoring and alerting in helios in the Mercury data pipeline at NexusCore Technologies. Mercury is the backbone of our data infrastructure, handling over 1 million events per minute across all production systems.

## Architecture Context

Mercury processes data from PulseWatch monitoring agents, application logs, infrastructure metrics, and business event streams. The pipeline is built on Kafka for message brokering and DuckDB for analytical metadata storage.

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

  - [Kafka Event Bus Architecture](arch-2025-10-26-v1-kafka-event-bus-architecture.md)
  - [Postgres Replication and Sharding Strategy](arch-2025-12-13-v2-postgres-replication-and-sharding-strategy.md)
  - [Managing Kubernetes Node Health](sop-2025-09-23-v2-final-managing-kubernetes-node-health.md)
  - [Performing User Access Audits in Aegis](sop-2026-01-15-v2-final-performing-user-access-audits-in-aegis.md)
