# Project Aoba (青葉製作所) — 50-Question Japanese Enterprise Memory Benchmark (Sakura Internet AI Engine)

[![arXiv](https://img.shields.io/badge/arXiv-2612.04831-b31b1b.svg)](https://arxiv.org/abs/2612.04831)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24623205.svg)](https://doi.org/10.5281/zenodo.24623205)

This directory contains the sanitized evaluation package for **LongMemOS** evaluated on **Project Aoba**, a 50-question Japanese ERP specification-evolution corpus tested with **Sakura Internet AI Engine** (`llm-jp-3.1-8x13b-instruct4`, `multilingual-e5-large`, and `gpt-oss-120b` model-switch control) for Zennfes Autumn 2026.

- **Technical Preprint (`cs.AI`)**: [`arXiv:2612.04831`](https://arxiv.org/abs/2612.04831) (DOI: [`10.48550/arXiv.2612.04831`](https://doi.org/10.48550/arXiv.2612.04831) · Zenodo Archive: [`10.5281/zenodo.24623205`](https://doi.org/10.5281/zenodo.24623205))
- **Companion Japanese Article (Zennfes Autumn 2026)**: <https://zenn.dev/longmemos/articles/25849c4cb92301>

---

## Headline Results (`project_aoba_jp_50q`, 12 Sessions / 168 Turns / 50 Questions / `top_k=8`)

| Group | Model | Accuracy | SHA-256 Verified | Total Chat Req | Total Embed Req | Free Monthly Quota Q&A Capacity (`3,000` Chat / `10,000` Embed) | QA E2E P50 / P95 (ms) |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| `Group_A_LLM_Memory_Rerank` | `llm-jp-3.1-8x13b-instruct4` | `36/50 (72.0%)` | N/A | `112` | `62` | **1,494 Q&A** (`Chat:1494 / Embed:9988`) | `4180.636 / 6365.577` |
| `Group_B_LongMemOS_Passthrough` | `llm-jp-3.1-8x13b-instruct4` | `38/50 (76.0%)` | `50/50` | `50` | `0` | **3,000 Q&A** (`Chat:3000 / Embed:0`) | `2089.766 / 4269.954` |
| `Group_B2_LongMemOS_ModelSwitch_120B` | `gpt-oss-120b` | `42/50 (84.0%)` | `50/50` | `50` | `0` | **3,000 Q&A** (`Chat:3000 / Embed:0`) | `2062.851 / 4282.12` |

> Local memory telemetry (`127.0.0.1:18090`): ingest P50 `8.317 ms` / P95 `18.047 ms`, recall core P50 `0.266 ms` / P95 `0.547 ms`, `reingest_calls=0` on model switch (`Group B2`), circuit-breaker total `274 / 300` requests (`Chat 212 + Embeddings 62`). See [`sakura_comparison_table.md`](./sakura_comparison_table.md) and [`failure_cases.md`](./failure_cases.md) for per-category breakdowns and every incorrect/edge-case answer.

---

## Included Files

All 8 deliverables below are verbatim, SHA-256-verified copies matching [`ZERO_LEAK_REPORT.json`](./ZERO_LEAK_REPORT.json) (`passed: true`, `total_hits: 0`). This `README.md` is a repository index for browsing on GitHub.

| File | Description |
| :--- | :--- |
| [`README_HANDOFF.md`](./README_HANDOFF.md) | Package boundary and deliverable manifest |
| [`sakura_comparison_table.md`](./sakura_comparison_table.md) | Full Markdown summary tables (Chat vs. Embeddings separated) |
| [`failure_cases.md`](./failure_cases.md) | Complete error and edge-case log across Group A, Group B, and Group B2 |
| [`repro_minimal_sakura_longmemos.py`](./repro_minimal_sakura_longmemos.py) | Minimal Python reproduction script (reads API keys from env vars only) |
| [`sakura_eval_summary.json`](./sakura_eval_summary.json) | Structured evaluation metrics, latencies, and quota projections |
| [`sha256_evidence_ledger.json`](./sha256_evidence_ledger.json) | Per-question UTF-8 byte-span & dual SHA-256 proof ledger (`50/50`) |
| [`ZERO_LEAK_REPORT.json`](./ZERO_LEAK_REPORT.json) | Automated zero-leak security & PII/secret scan report (`0` hits) |
| [`data/project_aoba_jp_50q.json`](./data/project_aoba_jp_50q.json) | Synthetic 50-question Japanese corpus (12 sessions, 168 turns) |

---

## 概要（日本語）

本ディレクトリは、Zennfes Autumn 2026（さくらインターネット AI Engine 部門）向けに実施した日本語仕様変更ベンチマーク（Project Aoba・全50問）の脱敏済み実測データ、全誤答ログ（[`failure_cases.md`](./failure_cases.md)）、UTF-8 バイト範囲 SHA-256 証跡台帳、および最小再現スクリプトを収録しています。解説記事は [Zenn 記事（`25849c4cb92301`）](https://zenn.dev/longmemos/articles/25849c4cb92301)をご参照ください。

---

## Boundary, Privacy & Licensing Disclosure

- **100% Synthetic Data:** `data/project_aoba_jp_50q.json` is an entirely synthetic Japanese test corpus (zero PII, zero real customer data, zero internal host paths, zero closed-source binaries).
- **Commercial Kernel Boundary:** The LongMemOS core binary (`mb-server`) is proprietary commercial software and is not distributed in this repository.
- **License:** Reproduction script [`repro_minimal_sakura_longmemos.py`](./repro_minimal_sakura_longmemos.py) is licensed under [Apache-2.0](../../LICENSE-CODE); evaluation datasets, metrics, and failure logs follow [CC-BY-4.0](../../LICENSE-DATA).
