# LongMemOS Public Benchmark Audit Kit (5 Benchmarks · 6 Splits · 10,957 Questions)

[![Verification](https://img.shields.io/badge/Offline%20Audit-10%2C957%20Records%20Verified-brightgreen)](#quick-offline-verification-zero-external-dependencies)
[![Ingestion](https://img.shields.io/badge/Write--Time%20LLM-0%20Calls%20%28%240%29-blue)](#architecture-summary--two-layer-open-verification-model)
[![Memory](https://img.shields.io/badge/Idle%20RAM-~75%20MB%20%28195%20MB%20%40%2010M%29-informational)](#architecture-summary--two-layer-open-verification-model)
[![Code License](https://img.shields.io/badge/Code-Apache--2.0-lightgrey)](./LICENSE-CODE)
[![Data License](https://img.shields.io/badge/Audit%20Data-CC--BY--4.0-lightgrey)](./LICENSE-DATA)
[![arXiv](https://img.shields.io/badge/arXiv-2612.04831-b31b1b.svg)](https://arxiv.org/abs/2612.04831)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24623205.svg)](https://doi.org/10.5281/zenodo.24623205)

**English** | [简体中文](./README_ZH.md) | [日本語](./README.ja.md) | [30s Live Sandbox](https://sandbox.longmemos.com) | [UAMP Open Protocol](https://github.com/LongmemOS/uamp-spec) | [arXiv:2612.04831](https://arxiv.org/abs/2612.04831) | [Technical Report (Zenodo DOI)](https://doi.org/10.5281/zenodo.24623205) | [Project Aoba 50Q (JA/Sakura)](./examples/sakura-project-aoba-50q/) | [Request Black-Box Blind Eval](./VERIFICATION_REQUEST.md) ([日本語申請](./VERIFICATION_REQUEST.ja.md))

> **72-Hour Black-Box Blind Eval Walkthrough (10-Question Protocol Fixture):** [English Guide](https://github.com/LongmemOS/uamp-spec/blob/main/docs/EVAL_72H_GUIDE.md) | [日本語ガイド](https://github.com/LongmemOS/uamp-spec/blob/main/docs/EVAL_72H_GUIDE.ja.md) | [简体中文实操指南](https://github.com/LongmemOS/uamp-spec/blob/main/docs/EVAL_72H_GUIDE.zh-CN.md) · **Request 72h Key:** [EN](./VERIFICATION_REQUEST.md) | [日本語](./VERIFICATION_REQUEST.ja.md)

This repository publishes the complete, sanitized, per-question prediction and judgment artifacts for **LongMemOS** across **five major public long-term memory benchmarks (six splits, 10,957 total questions)** evaluated on a single frozen, deterministic Rust kernel (`mb-server`, SHA-256: `6fe5dc92554adaad94128f44d566c826a95f0dedc332d929e6d3e09f3ab6baba`) with **zero write-time LLM calls**, **zero learned embeddings during ingestion**, and **zero per-benchmark tuning**.

> **Package Integrity Guarantee:** The [`public-audit-kit/`](./public-audit-kit/) subdirectory is preserved bit-for-bit untouched from the double-audited release seal (`SHA256SUMS.txt` digest: `faa2b703d59569971b297b7f49b1950cc6066922f728cd05425d11c05c59cb1f`; tarball SHA-256: `3b4f04f7713e4af4c982f04935d75924f6e402b8af804fee3065abba6c64dcd5`).

> **Proprietary Commercial Software & Verification Boundary**
> - **Closed-Source Core**: LongMemOS Core (`mb-server`) is proprietary commercial software. Only the UAMP protocol/thin SDKs (`uamp-spec`) and this first-party public audit kit (`longmemos-benchmarks`) are published publicly. We do **not** publish core source code, reproducible builds, bare downloadable binaries, or proprietary runtime internals (including internal retrieval pagination, candidate-budget windows, and context-packing parameters).
> - **Write vs. Read Scope**: Our zero-LLM / zero-learned-embedding / zero-network claim applies strictly to the deterministic write and local indexing path. Downstream Reader LLM inference, optional asynchronous consolidation, and host infrastructure are separate from the deterministic write path.
> - **Independent Verification Path**: This repository is a verifiable **first-party public audit kit** (not a third-party audit), and both [`arXiv:2612.04831`](https://arxiv.org/abs/2612.04831) (`https://doi.org/10.48550/arXiv.2612.04831`) and the linked Zenodo DOI (`10.5281/zenodo.24623205`) are technical preprints (not peer-reviewed). Third-party evaluators, benchmark maintainers, or enterprise teams wishing to independently measure end-to-end token usage, latency, memory footprint, and blind-set recall may request access to our **72-hour isolated black-box gateway** (`eval@longmemos.com`, via `uamp-spec v0.2.0`) or schedule an NDA air-gapped live evaluation.

---

## Canonical Benchmark Matrix (10,957 Questions)

| Benchmark | Split / Scope | Questions | Audited Score | Key Verified Highlights & Strict Comparability Notes |
| :--- | :--- | ---: | :--- | :--- |
| **LongMemEval-M** | Official Full (1.5M tokens) | 500 | **`92.40%`** (`462/500`) | **Publicly verifiable leading score** on full 1.5M-token end-to-end QA (+35 questions over MemStrata `427/500`, +47 over Open Agentic Brain `415/500`). |
| **PersonaMem-v2** | Official 128k Open-Ended (all 200 `role=system` profiles stripped) | 5,000 | Mean **`75.9200%`**<br>Pass (`>=0.5`) **`80.3600%`** (`4,018/5,000`)<br>High (`>=0.9`) **`65.4200%`** (`3,271/5,000`) | **Publicly verifiable full-set audit** (Reader: `deepseek-v4.1-flash-1017`, Judge: `gpt-4o-2024-08-06`, 11 score levels observed in our evaluation logs `0.0–1.0` in `0.1` steps; exact `1.0`: `1,755/5,000 = 35.1000%`, `0.9`: `1,516/5,000 = 30.3200%`, borderline `0.5`: only `244/5,000 = 4.8800%`). **`96k+` distance: `76.10%` (zero decay)**; `updated=True`: **`80.27%`** (+5.50 pp over static `74.77%`); `ask_to_forget`: `80.26%`; `who=others`: `76.00%`. |
| **MemoryAgentBench** | Canonical Full (14 sources, 130 contexts) | 2,071 | Micro **`75.9210%`** (Pass `76.24%`)<br>4-Cap Weighted **`66.9565%`**<br>4-Cap Equal **`70.4529%`**<br>Paper Group R@10 **`64.7529%`**<br>**Strict Aligned R@5 `63.6383%`** | **Single-turn, 0-LLM-write benchmark**. **Strict Disclosure:** Under exact Table-1 R@5 alignment on `recsys_redial_full` (`14.0833%`), overall is `63.64%` (`-1.06 pp` behind 7-turn `gpt-5-mini` agentic Infini Memory-A `64.70%`), while beating GPT-5-mini full-context (`60.6%`) and same-model full Raw-RAG (`53.41%`). **`CR-SH 91.00%`** (EM `90%`, 5.1x Mem0 `18%`, vs. GPT-4o `60%` / Infini `81%`); **`CR-MH 10.00%`** (cascading multi-hop conflict resolution remains an open area for improvement); `AR 86.80%`; `TTL 71.86%`; `LRU 58.67%` (`detective_qa 94.37%`). |
| **LongMemEval-S** | Official Full | 500 | **`95.40%`** (`477/500`) | **Statistically tied Tier-1** (no significant difference vs. Loom/Synap under exact McNemar test; outperforms Mem0 `467/452` and MemMachine `93.0%` paper / `63.6%` third-party re-eval). |
| **LoCoMo** | Cat 1–4 Standard<br>(Full 5 Categories) | 1,540<br>(1,986) | Cat 1–4 **`92.86%`** (`1,430/1,540`)<br>Full **`1,720/1,986`** | +50 questions over Loom (`1,380/1,540`) on standard Cat 1–4. **Honest Limitation:** Cat 5 adversarial abstention is `290/446 (65.02%)` (targeted in v2.1). |
| **BEAM** | Official 1M–10M Scale | 900 | Full **`71.22%`** (`641/900`)<br>1M `73.86%` · 10M `62.00%`<br>10M Rubric Mean **`57.13%`** | **10M-token peak RAM ~195 MB**. 10M rubric mean outperforms MemMachine (`51.90%`) and Mem0 (`43.33%`). |

### PersonaMem-v2 (5,000 Questions @ 128k) Score Distribution (11 Score Levels Observed in Our Evaluation Logs)

To eliminate any ambiguity about partial-credit inflation across the 11 score levels observed in our evaluation logs (`0.0` to `1.0`, step `0.1`), below is the exact audited histogram across all 5,000 questions (directly verifiable from `public-audit-kit/personamem-v2/predictions_and_judgments.sanitized.jsonl`):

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

## 30-Second Live Sandbox (https://sandbox.longmemos.com)

Test **LongMemOS sandbox core (zero write-time generative LLM, zero embedded models; commercial engine closed-source)** over **UAMP v0.2.0** in 30 seconds without any sales call or NDA:

1. Open <https://sandbox.longmemos.com>, pass **Cloudflare Turnstile**, and sign in with **GitHub OAuth** (`read:user` only, account age >= 7 days) to receive a one-time API key locked to `org:sandbox/user:<uid>` (`2 QPS`, max concurrency `2`, `300 req/day`, `top_k <= 10`, `8 KiB` max payload, `1,000 events / 10 MiB` cap, `14-day` inactivity shred, `0` artificial sleep; inspect usage via `GET /v2/usage`).
2. Run an immediate `ingest` -> `recall` smoke test via `curl`:

```bash
export LMOS_SANDBOX_KEY="<YOUR_SANDBOX_KEY>"
export LMOS_SCOPE="org:sandbox/user:<UID>"

curl -sS -X POST "https://sandbox.longmemos.com/v2/memories/ingest" \
  -H "Authorization: Bearer $LMOS_SANDBOX_KEY" \
  -H "Content-Type: application/json" \
  -H "X-LMOS-Consistency: strong" \
  -H "Idempotency-Key: quickstart-turn-001" \
  -d "{\"write_scope\":\"$LMOS_SCOPE\",\"classification\":\"internal\",\"raw_payload\":\"Policy v2: Maintenance window moved to Sunday 03:00 UTC.\"}"

curl -sS -X POST "https://sandbox.longmemos.com/v2/memories/recall" \
  -H "Authorization: Bearer $LMOS_SANDBOX_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query\":\"maintenance window\",\"read_scopes\":[\"$LMOS_SCOPE\"],\"top_k\":5}"
```

3. Run end-to-end **write -> recall -> UTF-8 SHA-256 verification** using zero-dependency Python 3 stdlib only:

```python
import hashlib, json, os, urllib.request

BASE = "https://sandbox.longmemos.com"
KEY = os.environ["LMOS_SANDBOX_KEY"]
SCOPE = os.environ["LMOS_SCOPE"]
TEXT = "Policy v2: Maintenance window moved to Sunday 03:00 UTC."

def call(path, payload, extra_headers=None):
    headers = {"Authorization": f"Bearer {KEY}", "Content-Type": "application/json", **(extra_headers or {})}
    req = urllib.request.Request(f"{BASE}{path}", data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))

ing = call("/v2/memories/ingest", {"write_scope": SCOPE, "classification": "internal", "raw_payload": TEXT},
           {"X-LMOS-Consistency": "strong", "Idempotency-Key": "py-verify-001"})
assert ing["payload_sha256"] == hashlib.sha256(TEXT.encode("utf-8")).hexdigest()

rec = call("/v2/memories/recall", {"query": "maintenance window", "read_scopes": [SCOPE], "top_k": 5})
item = rec["items"][0]
ver = call("/v2/memories/verify", {
    "event_id": item["event_id"],
    "expected_sha256": item["sha256_digest"],
    "utf8_byte_span": item["utf8_byte_span"],
})
assert ver["verified"] is True
assert ver["recomputed_sha256"] == hashlib.sha256(ver["raw_span_text"].encode("utf-8")).hexdigest()
print("VERIFIED:", item["event_id"], ver["recomputed_sha256"])
```

---

## Architecture Summary & Two-Layer Open Verification Model

* **Deterministic, Zero-Write-Tax Kernel:** Single-binary Rust engine (**LongMemOS Core**) backed by an immutable SQLite truth store and an in-process embedded lightweight graph index (zero external vector database, zero external sidecar runtimes). Ingestion performs **0 LLM calls and 0 learned embedding calls** (`$0` write-time model cost), anchoring every record to immutable UTF-8 byte offsets with dual SHA-256 verification and deterministic `supersedes` version chains.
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

We explicitly disclose three empirical weaknesses of the frozen `6fe5dc92554adaad94128f44d566c826a95f0dedc332d929e6d3e09f3ab6baba` kernel currently targeted for our upcoming v2.1 deterministic release:

1. **Adversarial Abstention (`LoCoMo Cat 5: 65.02%`):** Over-answering under high-similarity distractors when ground-truth evidence is absent.
2. **Multi-Hop Conflict Resolution (`MAB CR-MH: 10.00%`):** Single-turn deterministic retrieval still leaves substantial headroom for improvement on cascading multi-hop conflict resolution and state updates.
3. **Long-Form Summarization (`MAB infbench_sum: 33.32%`):** Fine-grained snippet recall achieves `100%` fluency but loses contiguous narrative coverage (`Recall 35.91%`) compared to neighborhood-expanded windows.

---

## Methodology, Boundaries & Verification FAQ

* **Q1: What are the complete cryptographic verification digests (no truncated hashes)?**
  * Frozen evaluation kernel binary (`mb-server`) full 64-char SHA-256: `6fe5dc92554adaad94128f44d566c826a95f0dedc332d929e6d3e09f3ab6baba`
  * Audited manifest (`public-audit-kit/SHA256SUMS.txt`) full 64-char SHA-256: `faa2b703d59569971b297b7f49b1950cc6066922f728cd05425d11c05c59cb1f` (covers all 19 untouched release-seal files in `public-audit-kit/`).
* **Q2: Context injection volume, Top-K policy, and Reranker disclosure**
  * All 5 benchmarks (6 splits, 10,957 questions) executed against the exact same frozen binary (`6fe5dc92554adaad94128f44d566c826a95f0dedc332d929e6d3e09f3ab6baba`) and unified default retrieval path — **zero per-benchmark hyperparameter branches, zero LLM-based rerankers, and zero external neural rerankers**.
  * **Context Injection & Commercial Boundary**: LongMemOS explicitly trades zero write-time LLM/embedding tokens for verbatim read-time evidence injection under a single frozen retrieval profile across all 5 benchmarks (no per-benchmark tuning, no external reranker). Internal pagination, candidate-budget, and context-packing parameters are proprietary commercial engine internals; third-party evaluators may directly measure end-to-end token usage, latency, and recall behavior on their own blind datasets via our 72-hour isolated black-box gateway (`eval@longmemos.com`).
* **Q3: Strict metric boundaries & non-exaggeration disclosures**
  * **First-Party & Preprint Status:** This repository is a **First-Party Public Audit Kit** (independently offline-recomputable via `verify_public_kit.py`, **not** a third-party audit). The accompanying technical report is published on arXiv ([`arXiv:2612.04831`](https://arxiv.org/abs/2612.04831), DOI: [`10.48550/arXiv.2612.04831`](https://doi.org/10.48550/arXiv.2612.04831)) and archived on Zenodo (`10.5281/zenodo.24623205`; technical preprint, not yet peer-reviewed).
  * **LoCoMo 3-Way Split Reporting:** We explicitly distinguish **Categories 1–4 standard (`92.86%`, `1,430/1,540`, aligned with 4-category industry convention)**, **Category 5 adversarial abstention (`65.02%`, `290/446`, disclosed weakness)**, and the **Full 5-Category total (`86.61%`, `1,720/1,986`)**.
  * **MemoryAgentBench Strict Alignment & Pairwise Test:** Different papers aggregate the 14 canonical sources differently, so we publish all 5 standard formulas side-by-side. Under strict Table-1 R@5 alignment (`63.6383%` / `63.64%`) against 7-turn `gpt-5-mini` agentic Infini Memory-A (`64.70%`), **we do not claim to exceed Infini** — this is reported strictly as a **System-Level** comparison, alongside our matched-input paired experiment across 225 questions (**`AB-225`**).
  * **BEAM Stress Memory vs. Typical Idle RAM:** **BEAM 1M (`73.86%`)** and **BEAM 10M (`62.00%`, stress-test peak RSS `~195 MB`)** represent extreme multi-million-token stress workloads and are physically distinct from typical desktop/edge idle resident RAM (`~75 MB`, `47.1 MiB` observed floor).
  * **LongMemEval-M Ingestion & Retrieval:** Conversations are ingested turn-by-turn into local deterministic storage followed by single-turn deterministic retrieval — **not** by stuffing 1.5M tokens into a single full-context prompt.
  * **PersonaMem-v2 Pre-Processing & Campaign Trace:** All 200 `role=system` user-profile headers were stripped prior to ingestion per official PersonaMem-v2 protocol. Across 59,197 ledger records in the 7,071-question Run 1 + Run 2 campaign, 3 transient 0-byte upstream network drops (1 in Run 1, 2 in Run 2) were handled via append-only operator retry authorization with full trace retention, zero altered historical rows, and total Stage-J GPT-4o judge cost `USD 27.6100`.
* **Q4: How does Zero-LLM-Write perform memory management and compliant deletion (`ask_to_forget`)?**
  * **Zero-LLM-Write != Zero Memory Operations:** Ingestion writes to an append-only immutable truth ledger where state updates and conflicts are resolved via deterministic `supersedes` version chains, absolute temporal anchoring, and an in-process embedded lightweight graph index (with optional asynchronous consolidation) — rather than dumping raw chat history into a Reader LLM to guess.
  * **Compliant Physical Deletion (`ask_to_forget`):** Enterprise deployments enforce irreversible physical deletion via **scope-level Sub-DEK Crypto-Shredding + instant hot in-memory index eviction** — once the scope Sub-DEK is shredded, underlying ciphertext can never be decrypted or recalled.
* **Q5: Commercial closed-source boundary & 72-hour black-box blind evaluation**
  * The core retrieval binary is commercial closed-source software; **we do not provide source-level reproducible builds or direct raw binary downloads**.
  * Third-party evaluators, academic reviewers, and enterprise teams can request a **72-hour isolated black-box blind evaluation gateway** API key (`eval@longmemos.com` + [UAMP Specification v0.2.0](https://github.com/LongmemOS/uamp-spec), see [`VERIFICATION_REQUEST.md`](./VERIFICATION_REQUEST.md)) to test private unseen datasets directly against the frozen binary (`6fe5dc92554adaad94128f44d566c826a95f0dedc332d929e6d3e09f3ab6baba`), or schedule an NDA air-gapped on-site blind evaluation.
---

## Scenario-Routed References & Fixed Releases

* **arXiv Technical Preprint (`cs.AI`)**: https://arxiv.org/abs/2612.04831 (PDF: https://arxiv.org/pdf/2612.04831 · DOI: https://doi.org/10.48550/arXiv.2612.04831)
* **Sakura Internet AI Engine Japanese 50Q Benchmark (Project Aoba, Zennfes Autumn 2026)**: [`examples/sakura-project-aoba-50q/`](./examples/sakura-project-aoba-50q/) (50-question synthetic JA dataset, full failure logs, minimal reproducer; companion Zenn article: https://zenn.dev/longmemos/articles/25849c4cb92301)
* **Pinned Audit Kit Release (`v2.0.5-audit-20261127`)**: https://github.com/LongmemOS/longmemos-benchmarks/releases/tag/v2.0.5-audit-20261127
* **Pinned UAMP Open Protocol Release (`v0.2.0`)**: https://github.com/LongmemOS/uamp-spec/releases/tag/v0.2.0
* **LoCoMo Cat 5 Abstention & Byte-Span Provenance (EN Technical Note)**: https://longmemos.com/adversarial-abstention-byte-span-provenance-agentic-memory-os-20261202
* **Temporal Rule Audit & UTF-8 Byte-Offset Architecture (JA Documentation)**: https://longmemos.com/ja/rag-limits-temporal-rule-audit-longmemeval-2026 | https://longmemos.com/ja/byte-offset-sha256-evidence-chain-onprem-llm-memory-20261202
* **Enterprise / Blind Evaluation Inquiries**: https://longmemos.com/#inquiryForm (JA: https://longmemos.com/ja#inquiryForm)

## License & Citation

* **Scripts & Protocol Specifications:** [Apache License 2.0](./LICENSE-CODE)
* **Sanitized Evaluation Logs & Reports:** [CC-BY-4.0](./LICENSE-DATA) (see [`NOTICE`](./NOTICE) for upstream benchmark copyright attributions)

```bibtex
@misc{wang2026longmemos,
      title={LongMemOS: Zero-LLM-Write Deterministic Long-Term Memory for Enterprise AI Agents},
      author={Yi Wang},
      year={2026},
      eprint={2612.04831},
      archivePrefix={arXiv},
      primaryClass={cs.AI},
      doi={10.48550/arXiv.2612.04831},
      url={https://arxiv.org/abs/2612.04831}
}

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
