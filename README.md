# LongMemOS Public Benchmark Audit Kit (5 Benchmarks · 6 Splits · 10,957 Questions)

[![Verification](https://img.shields.io/badge/Offline%20Audit-10%2C957%20Records%20Verified-brightgreen)](#quick-offline-verification-zero-external-dependencies)
[![Ingestion](https://img.shields.io/badge/Write--Time%20LLM-0%20Calls%20%28%240%29-blue)](#architecture-summary--two-layer-open-verification-model)
[![Memory](https://img.shields.io/badge/Idle%20RAM-~75%20MB%20%28195%20MB%20%40%2010M%29-informational)](#architecture-summary--two-layer-open-verification-model)
[![Code License](https://img.shields.io/badge/Code-Apache--2.0-lightgrey)](./LICENSE-CODE)
[![Data License](https://img.shields.io/badge/Audit%20Data-CC--BY--4.0-lightgrey)](./LICENSE-DATA)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24623205.svg)](https://doi.org/10.5281/zenodo.24623205)

**English** | [简体中文](./README_ZH.md) | [日本語](./README.ja.md) | [UAMP Open Protocol](https://github.com/LongmemOS/uamp-spec) | [Technical Report (DOI)](https://doi.org/10.5281/zenodo.24623205) | [Request Black-Box Blind Eval](./VERIFICATION_REQUEST.md)

This repository publishes the complete, sanitized, per-question prediction and judgment artifacts for **LongMemOS** across **five major public long-term memory benchmarks (six splits, 10,957 total questions)** evaluated on a single frozen, deterministic Rust kernel (`mb-server`, SHA-256: `6fe5dc92554adaad94128f44d566c826a95f0dedc332d929e6d3e09f3ab6baba`) with **zero write-time LLM calls**, **zero learned embeddings during ingestion**, and **zero per-benchmark tuning**.

> **Package Integrity Guarantee:** The [`public-audit-kit/`](./public-audit-kit/) subdirectory is preserved bit-for-bit untouched from the double-audited release seal (`SHA256SUMS.txt` digest: `faa2b703d59569971b297b7f49b1950cc6066922f728cd05425d11c05c59cb1f`; tarball SHA-256: `3b4f04f7713e4af4c982f04935d75924f6e402b8af804fee3065abba6c64dcd5`).

---

## Canonical Benchmark Matrix (10,957 Questions)

| Benchmark | Split / Scope | Questions | Audited Score | Key Verified Highlights & Strict Comparability Notes |
| :--- | :--- | ---: | :--- | :--- |
| **LongMemEval-M** | Official Full (1.5M tokens) | 500 | **`92.40%`** (`462/500`) | **Publicly verifiable SOTA** on full 1.5M-token end-to-end QA (+35 questions over MemStrata `427/500`, +47 over Open Agentic Brain `415/500`). |
| **PersonaMem-v2** | Official 128k Open-Ended (all 200 `role=system` profiles stripped) | 5,000 | Mean **`75.9200%`**<br>Pass (`>=0.5`) **`80.3600%`** (`4,018/5,000`)<br>High (`>=0.9`) **`65.4200%`** (`3,271/5,000`) | **System-Level SOTA** (Reader: `deepseek-v4.1-flash-1017`, Judge: `gpt-4o-2024-08-06`, 11-tier continuous rubric `0.0–1.0` in `0.1` steps; exact `1.0`: `1,755/5,000 = 35.1000%`, `0.9`: `1,516/5,000 = 30.3200%`, borderline `0.5`: only `244/5,000 = 4.8800%`). Leads PreCoMem 128k (`67.84%`) by `+8.08 pp`, Reglos (`61.30%`) by `+14.62 pp`, and Alibaba Bailian (`56.82%`) by `+19.10 pp`. **`96k+` distance: `76.10%` (zero decay)**; `updated=True`: **`80.27%`** (+5.50 pp over static `74.77%`); `ask_to_forget`: `80.26%`; `who=others`: `76.00%`. |
| **MemoryAgentBench** | Canonical Full (14 sources, 130 contexts) | 2,071 | Micro **`75.9210%`** (Pass `76.24%`)<br>4-Cap Weighted **`66.9565%`**<br>4-Cap Equal **`70.4529%`**<br>Paper Group R@10 **`64.7529%`**<br>**Strict Aligned R@5 `63.6383%`** | **Single-turn, 0-LLM-write benchmark**. **Strict Disclosure:** Under exact Table-1 R@5 alignment on `recsys_redial_full` (`14.0833%`), overall is `63.64%` (`-1.06 pp` behind 7-turn `gpt-5-mini` agentic Infini Memory-A `64.70%`), while beating GPT-5-mini full-context (`60.6%`) and same-model full Raw-RAG (`53.41%`). **`CR-SH 91.00%`** (EM `90%`, 5.1x Mem0 `18%`, vs. GPT-4o `60%` / Infini `81%`); **`CR-MH 10.00%`** (above original 22-system ceiling `<=7%`); `AR 86.80%`; `TTL 71.86%`; `LRU 58.67%` (`detective_qa 94.37%`). |
| **LongMemEval-S** | Official Full | 500 | **`95.40%`** (`477/500`) | **Statistically tied Tier-1** (no significant difference vs. Loom/Synap under exact McNemar test; +17 questions over Loom under fixed GPT-5; outperforms Mem0 `467/452` and MemMachine `93.0%` paper / `63.6%` third-party re-eval). |
| **LoCoMo** | Cat 1–4 Standard<br>(Full 5 Categories) | 1,540<br>(1,986) | Cat 1–4 **`92.86%`** (`1,430/1,540`)<br>Full **`1,720/1,986`** | +50 questions over Loom (`1,380/1,540`) on standard Cat 1–4. **Honest Limitation:** Cat 5 adversarial abstention is `290/446 (65.02%)` (targeted in v2.1). |
| **BEAM** | Official 1M–10M Scale | 900 | Full **`71.22%`** (`641/900`)<br>1M `73.86%` · 10M `62.00%`<br>10M Rubric Mean **`57.13%`** | **10M-token peak RAM ~195 MB**. 10M rubric mean outperforms MemMachine (`51.90%`) and Mem0 (`43.33%`). |

### PersonaMem-v2 (5,000 Questions @ 128k) Exact 11-Tier Score Distribution

To eliminate any ambiguity about partial-credit inflation under the official continuous judge (`0.0` to `1.0`, step `0.1`), below is the exact audited histogram across all 5,000 questions (directly verifiable from `public-audit-kit/personamem-v2/predictions_and_judgments.sanitized.jsonl`):

| `judge_score` | Questions | Share | Band Summary |
| ---: | ---: | ---: | :--- |
| **`1.0`** | **1,755** | **35.1000%** | Strict full score (Pass) |
| **`0.9`** | **1,516** | **30.3200%** | High-score band (`>= 0.9` combined: **3,271 / 5,000 = 65.4200%**) |
| `0.8` | 212 | 4.2400% | `>= 0.8` combined: 3,483 / 5,000 (69.6600%) |
| `0.7` | 160 | 3.2000% | Partial pass |
| `0.6` | 131 | 2.6200% | Partial pass |
| **`0.5`** | **244** | **4.8800%** | Borderline pass (`>= 0.5` total Pass: **4,018 / 5,000 = 80.3600%**) |
| `0.4` | 91 | 1.8200% | Fail |
| `0.3` | 309 | 6.1800% | Fail |
| `0.2` | 316 | 6.3200% | Fail |
| `0.1` | 21 | 0.4200% | Fail |
| **`0.0`** | **245** | **4.9000%** | Zero score (total Fail: 982 / 5,000 = 19.6400%) |

---

## Quick Offline Verification (Zero External Dependencies)

Verify all **10,957 records**, recompute every published metric from the sanitized per-question predictions/judgments, and validate SHA-256 package integrity locally in under 10 seconds using standard Python 3 (stdlib only, no `pip install`, works completely offline):

```bash
git clone https://github.com/LongmemOS/longmemos-benchmarks.git
cd longmemos-benchmarks/public-audit-kit
python3 -I verify_public_kit.py
```

Expected output:

```text
Verified 10957 records and all package digests.
```

You can also independently re-score any benchmark subset by feeding the `predictions_and_judgments.sanitized.jsonl` files into your own official judge script.

---

## Architecture Summary & Two-Layer Open Verification Model

* **Deterministic, Zero-Write-Tax Kernel:** Single-binary Rust engine (`mb-server`) backed by an immutable SQLite truth store and an in-process embedded Kuzu graph index (zero external vector database, zero external sidecar runtimes). Ingestion performs **0 LLM calls and 0 learned embedding calls** (`$0` write-time model cost), anchoring every record to immutable UTF-8 byte offsets with dual SHA-256 verification and deterministic `supersedes` version chains.
* **Physical Footprint:** `~75 MB` typical resident RAM (`47.1 MiB` observed floor), `0.167 s` cold start, and `~195 MB` peak RAM at 10M-token BEAM scale.
* **Commercial Boundary & Reproducibility:** `mb-server` is commercial closed-source software. To guarantee rigorous scientific verifiability without exposing proprietary retrieval weights, ranking formulas, or private prompts, we operate a **two-layer verification model**:
  1. **Public Audit Kit (This Repository):** Complete per-question outputs, judge scores, run locks, and zero-dependency offline recomputation scripts across all 10,957 questions.
  2. **Black-Box Blind Evaluation Gateway (`uamp-eval-gateway`):** For leaderboard maintainers, academic reviewers, and enterprise technical due diligence, we issue time-limited, sandboxed HTTPS API keys conforming to the open [UAMP Specification](https://github.com/LongmemOS/uamp-spec) so third parties can execute private blind test sets against the live frozen engine. See [`VERIFICATION_REQUEST.md`](./VERIFICATION_REQUEST.md).

---

## Sanitization & Redaction Disclosure

Before public release, all 19 audit files passed independent double-party security and leak auditing (0 credentials, 0 internal paths/hostnames, 0 Rust crate/table/weight/prompt identifiers). A conservative lexical redaction pass replaced sensitive tokens exclusively inside free-text `prediction` strings with `[redacted]` while preserving 100% of `item_id`, `judge_score`, `judge_verdict`, and `judge_model` fields verbatim:

| Benchmark | Redacted Rows | `[redacted]` Spans | Notes |
| :--- | ---: | ---: | :--- |
| `longmemeval` | 9 | 14 | Prediction text only; scores untouched |
| `locomo` | 23 | 38 | Prediction text only; scores untouched |
| `beam` | 78 | 204 | Prediction text only; scores untouched |
| `personamem-v2` | 594 | 1,072 | Includes conservative lexical matches (e.g., movie titles / yarn terms) |
| `memoryagentbench` | 15 | 19 | Prediction text only; scores untouched |
| **Total (10,957 rows)** | **719** | **1,347** | **6.56% of rows touched; 0 scores or verdicts altered** |

---

## Known Limitations (Transparent Disclosure)

We explicitly disclose three empirical weaknesses of the frozen `6fe5dc92` kernel currently targeted for our upcoming v2.1 deterministic release:

1. **Adversarial Abstention (`LoCoMo Cat 5: 65.02%`):** Over-answering under high-similarity distractors when ground-truth evidence is absent.
2. **Multi-Hop Conflict Resolution (`MAB CR-MH: 10.00%`):** While surpassing the original 22-system ceiling (`<=7%`), single-turn deterministic retrieval still leaves substantial headroom on cascading multi-hop state updates.
3. **Long-Form Summarization (`MAB infbench_sum: 33.32%`):** Fine-grained snippet recall achieves `100%` fluency but loses contiguous narrative coverage (`Recall 35.91%`) compared to neighborhood-expanded windows.

---

## FAQ & Comparability Notes

* **Q1: Why are there multiple MemoryAgentBench summary numbers (`75.92%`, `66.96%`, `64.75%`, `63.64%`)?**
  Because different papers aggregate the 14 canonical sources differently. We publish all five standard formulas side-by-side. For direct Table-1 comparison against multi-turn agentic systems such as Infini Memory-A (`64.70%`), we explicitly cite our **Strict Aligned R@5 (`63.6383%`)** and never claim to exceed Infini under that metric.
* **Q2: Does PersonaMem-v2 strip all `role=system` profile headers?**
  Yes. All 200 `role=system` user-profile headers were stripped prior to ingestion following the official PersonaMem-v2 RAG protocol.
* **Q3: Were there any interruptions during the 7,071-question Run 1 + Run 2 campaign?**
  Three transient 0-byte upstream network drops occurred across 59,197 total ledger records (1 in Run 1, 2 in Run 2). Each was handled via append-only operator retry authorization with full physical trace retention, zero altered historical rows, zero `length` truncations, and 100% SHA-256 ledger continuity. Total Stage-J GPT-4o judge cost across all 7,071 questions was `USD 27.6100`.
* **Q4: How can benchmark maintainers verify LongMemOS on private/unseen test sets?**
  Submit a request via [`VERIFICATION_REQUEST.md`](./VERIFICATION_REQUEST.md) to receive a 72-hour sandboxed UAMP API key against the live frozen binary.

---

## License & Citation

* **Scripts & Protocol Specifications:** [Apache License 2.0](./LICENSE-CODE)
* **Sanitized Evaluation Logs & Reports:** [CC-BY-4.0](./LICENSE-DATA) (see [`NOTICE`](./NOTICE) for upstream benchmark copyright attributions)

```bibtex
@misc{wang2026longmemos_report,
  author    = {Wang, Yi},
  title     = {{LongMemOS: Zero-LLM-Write Deterministic Long-Term Memory for Enterprise AI Agents}},
  year      = {2026},
  month     = nov,
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24623205},
  url       = {https://doi.org/10.5281/zenodo.24623205}
}

@misc{longmemos2026benchmarks,
  title  = {LongMemOS: Deterministic Zero-Write-Tax Long-Term Memory Evaluated Across 10,957 Public Benchmark Questions},
  author = {Wang, Yi (Derek) and Fidwell Technology},
  year   = {2026},
  url    = {https://github.com/LongmemOS/longmemos-benchmarks}
}
```
