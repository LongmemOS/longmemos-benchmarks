# Black-Box Blind Evaluation & Third-Party Verification Request

> **Languages:** English (this file) | [日本語版申請ガイド](./VERIFICATION_REQUEST.ja.md)

To uphold strict reproducibility while protecting LongMemOS's commercial closed-source Rust kernel (`mb-server`), we provide **three tiers of independent verification**:

## Tier 1: Immediate Offline Audit (No Approval Required)

Clone this repository and verify all **10,957 published records** and SHA-256 checksums locally with zero external dependencies:

```bash
cd public-audit-kit
python3 -I verify_public_kit.py
```

You may also re-run your own LLM judge against any `predictions_and_judgments.sanitized.jsonl` file in [`public-audit-kit/`](./public-audit-kit/).

---

## Tier 2: Sandboxed Black-Box Blind Evaluation (`uamp-eval-gateway`)

**Eligible Requesters:**
* Official benchmark / leaderboard maintainers (e.g., Agent Memory Leaderboard, LongMemEval, PersonaMem, MemoryAgentBench, BEAM, LoCoMo, OmniMemEval)
* Academic reviewers and independent evaluation labs
* Enterprise engineering & security due-diligence teams

**What You Receive:**
* A dedicated, tenant-isolated HTTPS endpoint conforming strictly to the open **[UAMP v0.1 Specification](https://github.com/LongmemOS/uamp-spec)** (backed directly by the live frozen `mb-server` binary `6fe5dc92554adaad94128f44d566c826a95f0dedc332d929e6d3e09f3ab6baba`)
* A **72-hour time-limited, quota-scoped API key** (default on-demand deployment in an isolated Tokyo cloud sandbox; ephemeral tenant data is automatically purged upon TTL expiry)
* Verifiable UTF-8 byte-span provenance and SHA-256 evidence receipts on every recall response
* Step-by-step runnable 10-question protocol walkthrough & self-contained fixture (supports `--fixture <path>`): [72-Hour Black-Box Eval Guide (EN)](https://github.com/LongmemOS/uamp-spec/blob/main/docs/EVAL_72H_GUIDE.md) | [日本語ガイド](https://github.com/LongmemOS/uamp-spec/blob/main/docs/EVAL_72H_GUIDE.ja.md) | [简体中文实操指南](https://github.com/LongmemOS/uamp-spec/blob/main/docs/EVAL_72H_GUIDE.zh-CN.md)
* **Data Destinations & Confidential `--fixture` Policy:** Verifier LLM API keys (`READER_API_KEY` / `JUDGE_API_KEY`), generated answers, reference answers, and judge scores are never sent to `eval.longmemos.com`. The walkthrough routes data to three explicit destinations: **(1) Stage-S** (`eval.longmemos.com` Tokyo gateway: ingested turns, recall queries, verify spans/hashes), **(2) Stage-A** (`READER_BASE_URL`: question + up to 20 recalled plain-text excerpts and evidence IDs), and **(3) Stage-J** (`JUDGE_BASE_URL`: question + generated answer + reference answer for answerable items). Default Reader and Judge endpoints can be switched via env vars to your own compliant endpoints or local models. The bundled walkthrough uses the synthetic fictional sample `Project Horizon`; if passing internal or confidential data via `--fixture <path>`, confirm compliance across all three destinations first or request a **Tier 3 NDA offline air-gapped binary environment** via `eval@longmemos.com`.

**How to Request Access:**
Send an email to **`eval@longmemos.com`** (or submit via `https://longmemos.com/#inquiryForm`) with the subject `[LongMemOS Blind Eval Request] <Organization / Leaderboard>` including:
1. Your name, affiliation, and official domain email or GitHub handle
2. Target benchmark or blind evaluation scope (estimated session count and query volume)
3. Preferred 72-hour UTC testing window
4. Confirmation that the endpoint will be used strictly for evaluation (no automated reverse-engineering or unauthorized stress flooding)

We typically respond within **1–2 business days**.

---

## Tier 3: On-Premise / Air-Gapped Enterprise PoC (Under NDA)

For financial institutions, healthcare providers, precision manufacturers, and SI partners requiring full air-gapped verification inside private infrastructure (Linux x86_64, Windows 11, or RK3588 ARM64 edge nodes), please contact **`eval@longmemos.com`** or submit a technical inquiry at `https://longmemos.com/#inquiryForm`.
