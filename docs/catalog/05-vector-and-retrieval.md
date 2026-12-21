# 05 — Vector and Retrieval

Vector databases, relational vector extensions, hybrid search engines, and dense/sparse embedding infrastructure.

> **Catalog Status**: 19 unique entries (1 independently verified, 18 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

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
| **Qdrant** (`qdrant`) | Vector database | Rust, Python, TypeScript, Go, Java | Apache-2.0 (open source) | yes | Verified (2026-12-21) | [Project](https://github.com/qdrant/qdrant) |
| **Chroma** (`chroma`) | Vector database | Python, Rust | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/chroma-core/chroma) |
| **Elasticsearch** (`elasticsearch`) | Search engine | Java | Elastic and SSPL (source available) | unknown | Pending | [Project](https://github.com/elastic/elasticsearch) |
| **FAISS** (`faiss`) | Library | C++, Python | MIT (open source) | unknown | Pending | [Project](https://github.com/facebookresearch/faiss) |
| **FastEmbed** (`fastembed`) | Library | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/qdrant/fastembed) |
| **FlagEmbedding** (`flagembedding`) | Models and rerank | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/FlagOpen/FlagEmbedding) |
| **Infinity** (`infinity`) | Database | C++ | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/infiniflow/infinity) |
| **LanceDB** (`lancedb`) | Embedded database | Rust | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/lancedb/lancedb) |
| **Milvus** (`milvus`) | Vector database | Go, C++ | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/milvus-io/milvus) |
| **Neo4j** (`neo4j`) | Graph database | Java | GPL-3.0 and commercial (open source) | unknown | Pending | [Project](https://github.com/neo4j/neo4j) |
| **OpenSearch** (`opensearch`) | Search engine | Java | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/opensearch-project/OpenSearch) |
| **pgvector** (`pgvector`) | Postgres extension | C | PostgreSQL (open source) | unknown | Pending | [Project](https://github.com/pgvector/pgvector) |
| **RediSearch** (`redisearch`) | In-memory | C | RSAL (unclear) | unknown | Pending | [Project](https://github.com/RediSearch/RediSearch) |
| **sqlite-vec** (`sqlite-vec`) | Embedded | C | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/asg017/sqlite-vec) |
| **txtai** (`txtai`) | Toolkit | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/neuml/txtai) |
| **Typesense** (`typesense`) | Search engine | C++ | GPL-3.0 (open source) | unknown | Pending | [Project](https://github.com/typesense/typesense) |
| **USearch** (`usearch`) | Library | C++ | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/unum-cloud/usearch) |
| **Vespa** (`vespa`) | Search engine | Java, C++ | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/vespa-engine/vespa) |
| **Weaviate** (`weaviate`) | Vector database | Go | BSD-3 (open source) | unknown | Pending | [Project](https://github.com/weaviate/weaviate) |

## Verified Entry Notes & Tradeoffs

### Qdrant (`qdrant`)

- **Summary**: Rust-based vector search engine supporting payload filtering, hybrid dense/sparse search, quantization, and an embedded edge mode.
- **Best for**: Production RAG and agent memory systems needing fast filtered similarity search with low operational overhead.
- **Tradeoffs**: Dedicated vector store adds an extra service to operate compared to pgvector when your dataset already lives in PostgreSQL.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/qdrant/qdrant/blob/master/LICENSE), checked 2026-12-21)
- **Related IDs**: `docling`, `langgraph`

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

Spot a license change, moved repository, or stale status? Open a [Catalog Correction](../../.github/ISSUE_TEMPLATE/correction.md) with an official upstream link.
