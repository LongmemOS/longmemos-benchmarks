# Zennfes Autumn 2026 — Sanitized GEO-SEO Handoff Package

- **Challenge**: さくらインターネット AI Engine Evaluation (`Project Aoba` 50-question Japanese ERP spec-evolution corpus)
- **Boundary**: Local memory ingest, encrypted indexing, and cryptographic UTF-8 byte-span SHA-256 verification run locally on loopback (`0` Chat / `0` Embeddings calls on ingest & recall), reserving 100% of Sakura's 3,000 free monthly Chat quota for final answer generation.

## Deliverables Included

- `sakura_eval_summary.json`: Full metrics with strictly separated `chat_reqs` vs `embed_reqs`, dual quota projections (`3,000` Chat/mo vs `10,000` Embeddings/mo), latencies, and circuit-breaker audit (`274 / 300`).
- `sakura_comparison_table.md`: Markdown summary tables (Chat and Embeddings strictly separated across all phases and monthly quotas).
- `sha256_evidence_ledger.json`: Per-question UTF-8 byte-span & dual SHA-256 cryptographic proof ledger (`50/50` verified).
- `failure_cases.md`: Honest failure & edge-case log across Group A, Group B, and Group B2.
- `repro_minimal_sakura_longmemos.py`: Minimal reproducible Python snippet reading tokens exclusively from environment variables (`0` hardcoded secrets).
- `data/project_aoba_jp_50q.json`: Synthetic 50-question Japanese benchmark dataset (12 sessions, 168 JST-timestamped turns).
- `ZERO_LEAK_REPORT.json`: Automated security audit confirming `0` hits across secrets, member IDs, tokens, host paths, LAN IPs, legacy names, and banned terms.
