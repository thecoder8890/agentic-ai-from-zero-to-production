# 05 — Vector and Retrieval

Vector databases, relational vector extensions, hybrid search engines, and dense/sparse embedding infrastructure.

> **Catalog Status**: 19 unique entries (19 independently verified, 0 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

## What Problem This Layer Solves

Storing dense and sparse embeddings to retrieve semantically and lexically relevant context with metadata filtering at low latency.

## When to Use It (and When to Skip It)

Add vector retrieval when knowledge exceeds prompt context or changes frequently. Skip a dedicated vector database if your corpus is small enough for PostgreSQL (`pgvector`) or embedded storage.

## Architecture Overview

```mermaid
flowchart LR
  Query["User Query"] --> Dense["Dense Embedding"]
  Query --> Sparse["BM25 / Sparse Terms"]
  Dense --> Index["Filtered Hybrid Index"]
  Sparse --> Index
  Index --> Rerank["Cross-Encoder Reranker"]
  Rerank --> TopK["Top-K Grounded Chunks"]
```

*Text alternative:* Flowchart showing a query split into dense embedding and sparse lexical terms, merged in a filtered hybrid index, refined by a reranker, and returning top-K grounded chunks.

## Catalog Comparison Table

| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |
|---|---|---|---|---|---|---|
| **Chroma** (`chroma`) | Vector database | Python, Rust | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/chroma-core/chroma) |
| **Elasticsearch** (`elasticsearch`) | Search engine | Java | AGPL-3.0 / SSPL-1.0 / Elastic License 2.0 (+ ELv2 x-pack) (open core) | unknown | Verified (2026-12-21) | [Project](https://github.com/elastic/elasticsearch) |
| **FAISS** (`faiss`) | Library | C++, Python | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/facebookresearch/faiss) |
| **FastEmbed** (`fastembed`) | Library | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/qdrant/fastembed) |
| **FlagEmbedding** (`flagembedding`) | Models and rerank | Python | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/FlagOpen/FlagEmbedding) |
| **Infinity** (`infinity`) | Database | C++ | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/infiniflow/infinity) |
| **LanceDB** (`lancedb`) | Embedded database | Rust | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/lancedb/lancedb) |
| **Milvus** (`milvus`) | Vector database | Go, C++ | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/milvus-io/milvus) |
| **Neo4j** (`neo4j`) | Graph database | Java | GPL-3.0 (Community) + Commercial (Enterprise) (open core) | unknown | Verified (2026-12-21) | [Project](https://github.com/neo4j/neo4j) |
| **OpenSearch** (`opensearch`) | Search engine | Java | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/opensearch-project/OpenSearch) |
| **pgvector** (`pgvector`) | Postgres extension | C | PostgreSQL (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/pgvector/pgvector) |
| **Qdrant** (`qdrant`) | Vector database | Rust, Python, TypeScript, Go, Java | Apache-2.0 (open source) | yes | Verified (2026-12-21) | [Project](https://github.com/qdrant/qdrant) |
| **RediSearch** (`redisearch`) | In-memory | C | RSALv2 / SSPLv1 / AGPLv3 (Redis 8+) (source available) | unknown | Verified (2026-12-21) | [Project](https://github.com/RediSearch/RediSearch) |
| **sqlite-vec** (`sqlite-vec`) | Embedded | C | Apache-2.0 OR MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/asg017/sqlite-vec) |
| **txtai** (`txtai`) | Toolkit | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/neuml/txtai) |
| **Typesense** (`typesense`) | Search engine | C++ | GPL-3.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/typesense/typesense) |
| **USearch** (`usearch`) | Library | C++ | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/unum-cloud/usearch) |
| **Vespa** (`vespa`) | Search engine | Java, C++ | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/vespa-engine/vespa) |
| **Weaviate** (`weaviate`) | Vector database | Go | BSD-3-Clause + Weaviate License (wl/) (open core) | unknown | Verified (2026-12-21) | [Project](https://github.com/weaviate/weaviate) |

## Verified Entry Notes & Tradeoffs

### Chroma (`chroma`)

- **Summary**: Vector database component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating vector database capabilities within the vector and retrieval layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/chroma-core/chroma/blob/main/LICENSE), checked 2026-12-21)

### Elasticsearch (`elasticsearch`)

- **Summary**: Search engine component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating search engine capabilities within the vector and retrieval layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `AGPL-3.0 / SSPL-1.0 / Elastic License 2.0 (+ ELv2 x-pack)` ([license source](https://github.com/elastic/elasticsearch/blob/main/LICENSE.txt), checked 2026-12-21)

### FAISS (`faiss`)

- **Summary**: Library component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating library capabilities within the vector and retrieval layer.
- **Tradeoffs**: MIT (Meta Platforms).
- **Verified license**: `MIT` ([license source](https://github.com/facebookresearch/faiss/blob/main/LICENSE), checked 2026-12-22)

### FastEmbed (`fastembed`)

- **Summary**: Library component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating library capabilities within the vector and retrieval layer.
- **Tradeoffs**: Library Apache-2.0; NOTICE flags some downloadable models (Jina/Gemma) have restricted weight licenses.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/qdrant/fastembed/blob/main/NOTICE), checked 2026-12-22)

### FlagEmbedding (`flagembedding`)

- **Summary**: Models and rerank component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating models and rerank capabilities within the vector and retrieval layer.
- **Tradeoffs**: MIT License.
- **Verified license**: `MIT` ([license source](https://github.com/FlagOpen/FlagEmbedding/blob/master/LICENSE), checked 2026-12-22)

### Infinity (`infinity`)

- **Summary**: Database component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating database capabilities within the vector and retrieval layer.
- **Tradeoffs**: Apache-2.0.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/infiniflow/infinity/blob/main/vcpkg.json), checked 2026-12-22)

### LanceDB (`lancedb`)

- **Summary**: Embedded database component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating embedded database capabilities within the vector and retrieval layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/lancedb/lancedb/blob/main/LICENSE), checked 2026-12-21)

### Milvus (`milvus`)

- **Summary**: Vector database component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating vector database capabilities within the vector and retrieval layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/milvus-io/milvus/blob/master/LICENSE), checked 2026-12-21)

### Neo4j (`neo4j`)

- **Summary**: Graph database component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating graph database capabilities within the vector and retrieval layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `GPL-3.0 (Community) + Commercial (Enterprise)` ([license source](https://github.com/neo4j/neo4j/blob/release/2026.11/LICENSE.txt), checked 2026-12-21)

### OpenSearch (`opensearch`)

- **Summary**: Search engine component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating search engine capabilities within the vector and retrieval layer.
- **Tradeoffs**: Apache-2.0 (Linux Foundation OpenSearch).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/opensearch-project/OpenSearch/blob/main/LICENSE.txt), checked 2026-12-22)

### pgvector (`pgvector`)

- **Summary**: Postgres extension component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating postgres extension capabilities within the vector and retrieval layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `PostgreSQL` ([license source](https://github.com/pgvector/pgvector/blob/master/LICENSE), checked 2026-12-21)

### Qdrant (`qdrant`)

- **Summary**: Rust-based vector search engine supporting payload filtering, hybrid dense/sparse search, quantization, and an embedded edge mode.
- **Best for**: Production RAG and agent memory systems needing fast filtered similarity search with low operational overhead.
- **Tradeoffs**: Dedicated vector store adds an extra service to operate compared to pgvector when your dataset already lives in PostgreSQL.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/qdrant/qdrant/blob/master/LICENSE), checked 2026-12-21)
- **Related IDs**: `docling`, `langgraph`

### RediSearch (`redisearch`)

- **Summary**: In-memory component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating in-memory capabilities within the vector and retrieval layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `RSALv2 / SSPLv1 / AGPLv3 (Redis 8+)` ([license source](https://github.com/RediSearch), checked 2026-12-21)

### sqlite-vec (`sqlite-vec`)

- **Summary**: Embedded component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating embedded capabilities within the vector and retrieval layer.
- **Tradeoffs**: Dual-licensed Apache-2.0 or MIT.
- **Verified license**: `Apache-2.0 OR MIT` ([license source](https://github.com/asg017/sqlite-vec/blob/main/LICENSE-MIT), checked 2026-12-22)

### txtai (`txtai`)

- **Summary**: Toolkit component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating toolkit capabilities within the vector and retrieval layer.
- **Tradeoffs**: Apache-2.0.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/neuml/txtai/blob/master/LICENSE), checked 2026-12-22)

### Typesense (`typesense`)

- **Summary**: Search engine component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating search engine capabilities within the vector and retrieval layer.
- **Tradeoffs**: Strong copyleft GPL-3.0 server; client SDKs are Apache-2.0.
- **Verified license**: `GPL-3.0` ([license source](https://github.com/typesense/typesense/blob/v31/LICENSE.txt), checked 2026-12-22)

### USearch (`usearch`)

- **Summary**: Library component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating library capabilities within the vector and retrieval layer.
- **Tradeoffs**: Apache-2.0.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/unum-cloud/usearch/blob/main/CITATION.cff), checked 2026-12-22)

### Vespa (`vespa`)

- **Summary**: Search engine component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating search engine capabilities within the vector and retrieval layer.
- **Tradeoffs**: Apache-2.0.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/vespa-engine/vespa/blob/master/LICENSE), checked 2026-12-22)

### Weaviate (`weaviate`)

- **Summary**: Vector database component in the vector and retrieval layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating vector database capabilities within the vector and retrieval layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `BSD-3-Clause + Weaviate License (wl/)` ([license source](https://github.com/weaviate/weaviate/blob/main/LICENSE), checked 2026-12-21)

## Constraint-Based Decision Guide

- **Already running PostgreSQL (<5M vectors)**: Start with `pgvector` to keep business data and vectors transactional.
- **Dedicated low-latency production vector search**: Evaluate Qdrant, Weaviate, or Milvus based on scale and filtering needs.
- **Local notebooks and prototypes**: Start with embedded stores such as Chroma or `sqlite-vec`.

## Common Pitfalls and Mitigations

- **Pure vector search without lexical matching**: Exact IDs, error codes, and part numbers often fail under dense-only search; use hybrid retrieval.
- **Missing tenant filters**: Always enforce tenant/ACL metadata filters inside the retrieval query, never in post-processing prompts.

## Related Categories

- [`06-rag-and-data-pipelines`](06-rag-and-data-pipelines.md)
- [`07-memory-and-context`](07-memory-and-context.md)
- [`09-observability-and-evaluation`](09-observability-and-evaluation.md)

## Corrections & Verification

Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.
