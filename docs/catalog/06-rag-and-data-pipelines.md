# 06 — RAG and Data Pipelines

Document parsers, OCR tools, chunking engines, web crawlers, GraphRAG toolkits, and structured extraction libraries.

> **Catalog Status**: 22 unique entries (8 independently verified, 14 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

## What Problem This Layer Solves

Turning messy PDFs, Office files, tables, scans, and web pages into clean, citation-linked chunks that an agent can ground answers on.

## When to Use It (and When to Skip It)

Essential whenever agents answer questions over private or domain documents. Most RAG accuracy problems originate in parsing, table extraction, and chunking rather than the LLM.

## Architecture Overview

```mermaid
flowchart LR
  Docs["PDF / DOCX / HTML"] --> Parse["Layout-Aware Parser & OCR"]
  Parse --> Chunk["Structure-Aware Chunker + Metadata"]
  Chunk --> Index["Hybrid Index"]
  Index --> Synth["Citation-Checked Synthesis"]
  Synth -->|Insufficient Evidence| Refuse["Explicit Refusal"]
```

*Text alternative:* Flowchart showing documents parsed with layout awareness and OCR, chunked with metadata, indexed, and synthesized with citation checks or explicit refusal when evidence is insufficient.

## Catalog Comparison Table

| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |
|---|---|---|---|---|---|---|
| **Airbyte** (`airbyte`) | Data ingestion | Java, Python | Elastic License 2.0 (ELv2) (source available) | unknown | Verified (2026-12-21) | [Project](https://github.com/airbytehq/airbyte) |
| **Crawl4AI** (`crawl4ai`) | Web ingestion | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/unclecode/crawl4ai) |
| **Docling** (`docling`) | Parsing | Python | MIT (open source) | yes | Verified (2026-12-21) | [Project](https://github.com/docling-project/docling) |
| **Firecrawl** (`firecrawl`) | Web ingestion | TypeScript | AGPL-3.0 (core) + MIT (SDKs) (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/firecrawl/firecrawl) |
| **LlamaIndex** (`llamaindex`) | Framework | Python, TypeScript | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/run-llama/llama_index) |
| **Marker** (`marker`) | Parsing | Python | Apache-2.0 (code) + modified AI Pubs OpenRAIL-M (weights) (open weight) | unknown | Verified (2026-12-21) | [Project](https://github.com/datalab-to/marker) |
| **RAGFlow** (`ragflow`) | Platform | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/infiniflow/ragflow) |
| **Surya** (`surya`) | OCR | Python | Apache-2.0 (code) + modified AI Pubs OpenRAIL-M (weights) (open weight) | unknown | Verified (2026-12-21) | [Project](https://github.com/datalab-to/surya) |
| **Chonkie** (`chonkie`) | Chunking | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/feyninc/chonkie) |
| **Cognita** (`cognita`) | Platform | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/truefoundry/cognita) |
| **ColPali** (`colpali`) | Visual retrieval | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/illuin-tech/colpali) |
| **GraphRAG** (`graphrag`) | Graph RAG | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/microsoft/graphrag) |
| **Instructor** (`instructor`) | Structured output | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/567-labs/instructor) |
| **LightRAG** (`lightrag`) | Graph RAG | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/HKUDS/LightRAG) |
| **MarkItDown** (`markitdown`) | Parsing | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/microsoft/markitdown) |
| **Outlines** (`outlines`) | Structured output | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/dottxt-ai/outlines) |
| **PaddleOCR** (`paddleocr`) | OCR | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/PaddlePaddle/PaddleOCR) |
| **R2R** (`r2r`) | Platform | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/ehl-markets/R2R) |
| **Scrapy** (`scrapy`) | Web ingestion | Python | BSD-3 (open source) | unknown | Pending | [Project](https://github.com/scrapy/scrapy) |
| **Semantic Router** (`semantic-router`) | Routing | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/aurelio-labs/semantic-router) |
| **Unstructured** (`unstructured`) | Parsing | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/Unstructured-IO/unstructured) |
| **Verba** (`verba`) | Application | Python | BSD-3 (open source) | unknown | Pending | [Project](https://github.com/weaviate/Verba) |

## Verified Entry Notes & Tradeoffs

### Airbyte (`airbyte`)

- **Summary**: Data ingestion component in the rag and data pipelines layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating data ingestion capabilities within the rag and data pipelines layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Elastic License 2.0 (ELv2)` ([license source](https://github.com/airbytehq/airbyte/blob/master/LICENSE), checked 2026-12-21)

### Crawl4AI (`crawl4ai`)

- **Summary**: Web ingestion component in the rag and data pipelines layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating web ingestion capabilities within the rag and data pipelines layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/unclecode/crawl4ai/blob/main/LICENSE), checked 2026-12-21)

### Docling (`docling`)

- **Summary**: Layout-aware document parsing library converting PDF, DOCX, PPTX, and HTML files into structured Markdown and JSON while preserving tables and reading order.
- **Best for**: Enterprise RAG ingestion pipelines dealing with complex multi-column PDFs and structured tables.
- **Tradeoffs**: Heavier compute footprint than plain text extractors when OCR and layout models are enabled.
- **Verified license**: `MIT` ([license source](https://github.com/docling-project/docling/blob/main/LICENSE), checked 2026-12-21)
- **Related IDs**: `qdrant`, `llamaindex`

### Firecrawl (`firecrawl`)

- **Summary**: Web ingestion component in the rag and data pipelines layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating web ingestion capabilities within the rag and data pipelines layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `AGPL-3.0 (core) + MIT (SDKs)` ([license source](https://github.com/firecrawl/firecrawl/blob/main/LICENSE), checked 2026-12-21)

### LlamaIndex (`llamaindex`)

- **Summary**: Framework component in the rag and data pipelines layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating framework capabilities within the rag and data pipelines layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/run-llama/llama_index/blob/main/LICENSE), checked 2026-12-21)

### Marker (`marker`)

- **Summary**: Parsing component in the rag and data pipelines layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating parsing capabilities within the rag and data pipelines layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0 (code) + modified AI Pubs OpenRAIL-M (weights)` ([license source](https://github.com/datalab-to/marker/blob/master/LICENSE), checked 2026-12-21)

### RAGFlow (`ragflow`)

- **Summary**: Platform component in the rag and data pipelines layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating platform capabilities within the rag and data pipelines layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/infiniflow/ragflow), checked 2026-12-21)

### Surya (`surya`)

- **Summary**: OCR component in the rag and data pipelines layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating ocr capabilities within the rag and data pipelines layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0 (code) + modified AI Pubs OpenRAIL-M (weights)` ([license source](https://github.com/datalab-to/surya), checked 2026-12-21)

## Constraint-Based Decision Guide

- **Complex multi-column PDFs and tables**: Use layout-aware parsers such as Docling or RAGFlow.
- **Fast lightweight Markdown conversion**: Use MarkItDown when table geometry is simple.
- **End-to-end document ingestion orchestration**: Evaluate LlamaIndex or Unstructured.

## Common Pitfalls and Mitigations

- **Silent OCR failures**: Inspect extracted text on scanned tables before indexing.
- **Missing refusal paths**: Without an explicit insufficient-evidence branch, models fabricate answers from weakly matched chunks.

## Related Categories

- [`05-vector-and-retrieval`](05-vector-and-retrieval.md)
- [`09-observability-and-evaluation`](09-observability-and-evaluation.md)
- [`10-guardrails-and-security`](10-guardrails-and-security.md)

## Corrections & Verification

Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.
