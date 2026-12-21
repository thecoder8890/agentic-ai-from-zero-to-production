# 14 — Deployment and Infrastructure

Containers, cluster orchestration, durable workflow engines, job queues, GPU scheduling, and infrastructure monitoring.

> **Catalog Status**: 22 unique entries (4 independently verified, 18 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

## What Problem This Layer Solves

Packaging, scaling, queuing, monitoring, and securing agent services reliably in production.

## When to Use It (and When to Skip It)

Start with Docker Compose for local and small-team deployments; adopt Kubernetes, durable execution (Temporal), and distributed queues when concurrency, SLA, or multi-tenant isolation demands it.

## Architecture Overview

```mermaid
flowchart LR
  API["API Gateway (Auth & Rate Limit)"] --> Queue["Job Queue / Durable Engine"]
  Queue --> Workers["Stateless Agent Workers"]
  Workers --> Store["Postgres / Vector Store / Redis"]
  Workers --> Model["Model Gateway / GPU Pool"]
```

*Text alternative:* Flowchart showing an API gateway feeding a job queue or durable engine, processed by stateless agent workers backed by databases and a separate model gateway or GPU pool.

## Catalog Comparison Table

| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |
|---|---|---|---|---|---|---|
| **KubeRay** (`kuberay`) | Operator | Go | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/kuberay-project/kuberay) |
| **Prefect** (`prefect`) | Orchestration | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/PrefectHQ/prefect) |
| **Ray** (`ray`) | Distributed compute | Python, C++ | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/ray-project/ray) |
| **Temporal** (`temporal`) | Durable execution | Go, Java | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/temporalio/temporal) |
| **Apache Airflow** (`apache-airflow`) | Orchestration | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/apache/airflow) |
| **Apache Kafka** (`apache-kafka`) | Streaming | Java, Scala | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/apache/kafka) |
| **Celery** (`celery`) | Task queue | Python | BSD-3 (open source) | unknown | Pending | [Project](https://github.com/celery/celery) |
| **Coolify** (`coolify`) | PaaS | PHP | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/coollabsio/coolify) |
| **Dagster** (`dagster`) | Orchestration | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/dagster-io/dagster) |
| **Docker** (`docker`) | Containers | Go | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/moby/moby) |
| **Dokploy** (`dokploy`) | PaaS | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/Dokploy/dokploy) |
| **Grafana** (`grafana`) | Dashboards | TypeScript, Go | AGPL-3.0 (open source) | unknown | Pending | [Project](https://github.com/grafana/grafana) |
| **Helm** (`helm`) | Packaging | Go | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/helm/helm) |
| **Keycloak** (`keycloak`) | Identity | Java | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/keycloak/keycloak) |
| **Kong** (`kong`) | API gateway | Lua, Go | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/Kong/kong) |
| **Kubernetes** (`kubernetes`) | Orchestration | Go | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/kubernetes/kubernetes) |
| **MinIO** (`minio`) | Object storage | Go | AGPL-3.0 (open source) | unknown | Pending | [Project](https://github.com/minio/minio) |
| **NATS** (`nats`) | Messaging | Go | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/nats-io/nats-server) |
| **OpenTelemetry Collector** (`opentelemetry-collector`) | Telemetry | Go | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/open-telemetry/opentelemetry-collector) |
| **OpenTofu** (`opentofu`) | Infrastructure | Go | MPL-2.0 (open source) | unknown | Pending | [Project](https://github.com/opentofu/opentofu) |
| **Prometheus** (`prometheus`) | Metrics | Go | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/prometheus/prometheus) |
| **Supabase** (`supabase`) | Backend | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/supabase/supabase) |

## Verified Entry Notes & Tradeoffs

### KubeRay (`kuberay`)

- **Summary**: Operator component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating operator capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/ray-project/kuberay), checked 2026-12-21)

### Prefect (`prefect`)

- **Summary**: Orchestration component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating orchestration capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/PrefectHQ/prefect/blob/main/LICENSE), checked 2026-12-21)

### Ray (`ray`)

- **Summary**: Distributed compute component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating distributed compute capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/ray-project/ray/blob/master/LICENSE), checked 2026-12-21)

### Temporal (`temporal`)

- **Summary**: Durable execution component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating durable execution capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/temporalio/temporal/blob/main/LICENSE), checked 2026-12-21)

## Constraint-Based Decision Guide

- **First production deployment**: Containerize with Docker Compose; keep agent workers CPU-only and call models over HTTP.
- **Long-running durable tasks**: Add Temporal or a Redis-backed worker queue with idempotency keys.
- **Multi-service enterprise scale**: Deploy on Kubernetes with Helm charts and separate GPU node pools for inference.

## Common Pitfalls and Mitigations

- **Putting GPUs on agent web servers**: Most agent services are I/O-bound and need only CPU; isolate GPU inference behind a serving layer.
- **Missing idempotency**: Retried agent jobs can duplicate side effects (emails, charges, tickets) unless tool actions are idempotent.

## Related Categories

- [`03-inference-and-serving`](03-inference-and-serving.md)
- [`09-observability-and-evaluation`](09-observability-and-evaluation.md)
- [`10-guardrails-and-security`](10-guardrails-and-security.md)

## Corrections & Verification

Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.
