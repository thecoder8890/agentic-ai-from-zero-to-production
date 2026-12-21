# 14 — Deployment and Infrastructure

Containers, cluster orchestration, durable workflow engines, job queues, GPU scheduling, and infrastructure monitoring.

> **Catalog Status**: 22 unique entries (22 independently verified, 0 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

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
| **Apache Airflow** (`apache-airflow`) | Orchestration | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/apache/airflow) |
| **Apache Kafka** (`apache-kafka`) | Streaming | Java, Scala | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/apache/kafka) |
| **Celery** (`celery`) | Task queue | Python | BSD-3-Clause (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/celery/celery) |
| **Coolify** (`coolify`) | PaaS | PHP | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/coollabsio/coolify) |
| **Dagster** (`dagster`) | Orchestration | Python | Apache-2.0 (core) + Dagster+ (commercial) (open core) | unknown | Verified (2026-12-22) | [Project](https://github.com/dagster-io/dagster) |
| **Docker** (`docker`) | Containers | Go | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/moby/moby) |
| **Dokploy** (`dokploy`) | PaaS | TypeScript | Apache-2.0 (core) + Proprietary (/proprietary) (open core) | unknown | Verified (2026-12-22) | [Project](https://github.com/Dokploy/dokploy) |
| **Grafana** (`grafana`) | Dashboards | TypeScript, Go | AGPL-3.0 (OSS) + Commercial (Enterprise) (open core) | unknown | Verified (2026-12-22) | [Project](https://github.com/grafana/grafana) |
| **Helm** (`helm`) | Packaging | Go | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/helm/helm) |
| **Keycloak** (`keycloak`) | Identity | Java | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/keycloak/keycloak) |
| **Kong** (`kong`) | API gateway | Lua, Go | Apache-2.0 (core) + Commercial (Enterprise) (open core) | unknown | Verified (2026-12-22) | [Project](https://github.com/Kong/kong) |
| **KubeRay** (`kuberay`) | Operator | Go | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/kuberay-project/kuberay) |
| **Kubernetes** (`kubernetes`) | Orchestration | Go | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/kubernetes/kubernetes) |
| **MinIO** (`minio`) | Object storage | Go | AGPL-3.0 (archived community) (open core) | unknown | Verified (2026-12-22) | [Project](https://github.com/minio/minio) |
| **NATS** (`nats`) | Messaging | Go | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/nats-io/nats-server) |
| **OpenTelemetry Collector** (`opentelemetry-collector`) | Telemetry | Go | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/open-telemetry/opentelemetry-collector) |
| **OpenTofu** (`opentofu`) | Infrastructure | Go | MPL-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/opentofu/opentofu) |
| **Prefect** (`prefect`) | Orchestration | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/PrefectHQ/prefect) |
| **Prometheus** (`prometheus`) | Metrics | Go | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/prometheus/prometheus) |
| **Ray** (`ray`) | Distributed compute | Python, C++ | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/ray-project/ray) |
| **Supabase** (`supabase`) | Backend | TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/supabase/supabase) |
| **Temporal** (`temporal`) | Durable execution | Go, Java | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/temporalio/temporal) |

## Verified Entry Notes & Tradeoffs

### Apache Airflow (`apache-airflow`)

- **Summary**: Orchestration component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating orchestration capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Apache-2.0 (ASF).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/apache/airflow/blob/main/LICENSE), checked 2026-12-22)

### Apache Kafka (`apache-kafka`)

- **Summary**: Streaming component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating streaming capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Apache-2.0 (ASF).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/apache/kafka/blob/trunk/LICENSE), checked 2026-12-22)

### Celery (`celery`)

- **Summary**: Task queue component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating task queue capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: BSD-3-Clause.
- **Verified license**: `BSD-3-Clause` ([license source](https://github.com/celery/celery/blob/master/LICENSE), checked 2026-12-22)

### Coolify (`coolify`)

- **Summary**: PaaS component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating paas capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Apache-2.0 self-hostable PaaS.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/coollabsio/coolify/blob/main/LICENSE), checked 2026-12-22)

### Dagster (`dagster`)

- **Summary**: Orchestration component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating orchestration capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Open-core Apache-2.0 (Prefect announced Dagster Labs acquisition Jul 2026).
- **Verified license**: `Apache-2.0 (core) + Dagster+ (commercial)` ([license source](https://github.com/dagster-io/dagster/blob/master/LICENSE), checked 2026-12-22)

### Docker (`docker`)

- **Summary**: Containers component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating containers capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Moby/Docker Engine is Apache-2.0; Docker Desktop requires paid plan for large orgs.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/moby/moby/blob/master/LICENSE), checked 2026-12-22)

### Dokploy (`dokploy`)

- **Summary**: PaaS component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating paas capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Open-core split Jan 2026: Apache-2.0 core + /proprietary EE.
- **Verified license**: `Apache-2.0 (core) + Proprietary (/proprietary)` ([license source](https://github.com/Dokploy/dokploy/blob/canary/LICENSE.MD), checked 2026-12-22)

### Grafana (`grafana`)

- **Summary**: Dashboards component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating dashboards capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Open-core: AGPL-3.0 core + paid Grafana Enterprise/Cloud.
- **Verified license**: `AGPL-3.0 (OSS) + Commercial (Enterprise)` ([license source](https://github.com/grafana/grafana/blob/main/LICENSE), checked 2026-12-22)

### Helm (`helm`)

- **Summary**: Packaging component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating packaging capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Apache-2.0 (CNCF).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/helm/helm/blob/main/LICENSE), checked 2026-12-22)

### Keycloak (`keycloak`)

- **Summary**: Identity component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating identity capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Apache-2.0.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/keycloak/keycloak/blob/main/LICENSE.txt), checked 2026-12-22)

### Kong (`kong`)

- **Summary**: API gateway component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating api gateway capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Open-core: Apache-2.0 gateway + commercial Kong Enterprise/Konnect.
- **Verified license**: `Apache-2.0 (core) + Commercial (Enterprise)` ([license source](https://github.com/Kong/kong/blob/master/LICENSE), checked 2026-12-22)

### KubeRay (`kuberay`)

- **Summary**: Operator component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating operator capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/ray-project/kuberay), checked 2026-12-21)

### Kubernetes (`kubernetes`)

- **Summary**: Orchestration component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating orchestration capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Apache-2.0 (CNCF).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/kubernetes/kubernetes/blob/master/LICENSE), checked 2026-12-22)

### MinIO (`minio`)

- **Summary**: Object storage component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating object storage capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: ARCHIVED Apr 25, 2026: community edition discontinued; succeeded by commercial AIStor.
- **Verified license**: `AGPL-3.0 (archived community)` ([license source](https://github.com/minio/minio/blob/master/LICENSE), checked 2026-12-22)

### NATS (`nats`)

- **Summary**: Messaging component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating messaging capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Apache-2.0 (CNCF).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/nats-io/nats-server/blob/main/LICENSE), checked 2026-12-22)

### OpenTelemetry Collector (`opentelemetry-collector`)

- **Summary**: Telemetry component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating telemetry capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Apache-2.0 (CNCF).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/open-telemetry/opentelemetry-collector/blob/main/LICENSE), checked 2026-12-22)

### OpenTofu (`opentofu`)

- **Summary**: Infrastructure component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating infrastructure capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: MPL-2.0 weak file-level copyleft (CNCF-adjacent Terraform fork).
- **Verified license**: `MPL-2.0` ([license source](https://github.com/opentofu/opentofu/blob/main/LICENSE), checked 2026-12-22)

### Prefect (`prefect`)

- **Summary**: Orchestration component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating orchestration capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/PrefectHQ/prefect/blob/main/LICENSE), checked 2026-12-21)

### Prometheus (`prometheus`)

- **Summary**: Metrics component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating metrics capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Apache-2.0 (CNCF).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/prometheus/prometheus/blob/main/LICENSE), checked 2026-12-22)

### Ray (`ray`)

- **Summary**: Distributed compute component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating distributed compute capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/ray-project/ray/blob/master/LICENSE), checked 2026-12-21)

### Supabase (`supabase`)

- **Summary**: Backend component in the deployment and infrastructure layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating backend capabilities within the deployment and infrastructure layer.
- **Tradeoffs**: Apache-2.0.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/supabase/supabase/blob/master/LICENSE), checked 2026-12-22)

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
