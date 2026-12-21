# Catalog Methodology, Licensing Rules, and Attribution

## 1. Separation of Facts vs. Editorial Judgments

Every record in `data/catalog/*.json` separates verifiable upstream facts from maintainer opinions:

- **Factual fields**: `name`, `project_url`, `repository_url`, `license`, `license_url`, `license_status`, `openness`, `status`, `verified_at`, and `sources`.
- **Editorial fields**: `summary`, `best_for`, `tradeoffs`, `difficulty`, and `tags`.

We deliberately omit volatile vanity metrics (such as raw GitHub star snapshots) from the core catalog because star counts do not measure production reliability, license compatibility, or maintenance health.

## 2. Openness & License Classification

| Openness Value | Meaning |
|---|---|
| `open_source` | OSI-approved open-source license (e.g., MIT, Apache-2.0, BSD-2/3, GPL/AGPL, PostgreSQL). |
| `open_weight` | Downloadable model weights; terms vary by checkpoint and may include acceptable-use or revenue restrictions. |
| `open_core` | Permissive core codebase paired with commercially licensed enterprise directories/modules (e.g., Langfuse `ee/`, LiteLLM `enterprise/`). |
| `source_available` | Source code is readable, but custom restrictions (e.g., branding clauses, user caps, or SaaS bans) apply. |
| `unclear` | Upstream license file has not yet been independently audited. |

## 3. Verification Status Rules

- **Verified (`verified_at: YYYY-MM-DD`)**: Upstream repository or model card and applicable license terms were directly inspected, with primary URLs recorded in `sources`.
- **Pending (`verified_at: null`, `license_status: "uncertain"`)**: Entry has been normalized into the catalog schema with neutral placeholder text and is queued for upstream license/lifecycle inspection. Never treat `pending` entries as audited for commercial compliance.

## 4. Difficulty Rubric

- **Beginner**: Usable in a single afternoon with standard Python/TypeScript tooling and minimal infrastructure.
- **Intermediate**: Requires configuring databases, containers, tracing, or multi-step orchestration concepts.
- **Advanced**: Requires distributed systems, GPU serving/quantization, Kubernetes, or security engineering experience.

## 5. Source Attribution & Reuse Boundaries

Initial taxonomy and 2026 discovery coverage were inspired by *Open Source Toolkit for Building AI Agents 2026* by **Let's Code** ([lets-code.co.in](https://lets-code.co.in/), credited to Avinash Singh, August 2026). Because publicly accessible terms on `lets-code.co.in` do not publish an open redistribution license for the source spreadsheet, the original `.xlsx` file is kept private and untracked (`.gitignore`), and all public descriptions, guides, diagrams, and code in this repository are independently authored.
