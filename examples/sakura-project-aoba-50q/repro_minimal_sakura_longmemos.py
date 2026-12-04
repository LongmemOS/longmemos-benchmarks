#!/usr/bin/env python3
"""Minimal reproducible verification script for Zennfes Autumn 2026 (Sakura AI Engine + LongMemOS).

Requirements:
  - SAKURA_AI_API_KEY: Sakura Internet AI Engine API token (read from environment only)
  - LMOS_RUNTIME_API_KEY: Local loopback LongMemOS UAMP v0.2 runtime key (read from environment only)
"""

from __future__ import annotations

import hashlib
import json
import os
import sys
import requests

SAKURA_BASE_URL = os.environ.get("SAKURA_AI_BASE_URL", "https://api.ai.sakura.ad.jp/v1").rstrip("/")
SAKURA_API_KEY = os.environ["SAKURA_AI_API_KEY"]
SAKURA_CHAT_MODEL = os.environ.get("SAKURA_CHAT_MODEL", "llm-jp-3.1-8x13b-instruct4")

LMOS_DATA_URL = os.environ.get("LMOS_DATA_URL", "http://127.0.0.1:18090").rstrip("/")
LMOS_API_KEY = os.environ["LMOS_RUNTIME_API_KEY"]
LMOS_SCOPE = os.environ.get("LMOS_SCOPE", "org:aoba/proj:erp_renewal")

MAX_TOTAL_REQUESTS = 10


def main() -> int:
    lmos_headers = {"Authorization": f"Bearer {LMOS_API_KEY}", "Content-Type": "application/json"}
    sakura_headers = {"Authorization": f"Bearer {SAKURA_API_KEY}", "Content-Type": "application/json"}

    sample_turn = "[2026-09-15T10:20:00+09:00] 経理・調達承認担当: 最終確定総予算額は税抜2,420万円です。"
    payload_sha = hashlib.sha256(sample_turn.encode("utf-8")).hexdigest()
    idem_key = hashlib.sha256(f"{LMOS_SCOPE}|repro-1|{payload_sha}".encode("utf-8")).hexdigest()

    # 1. Local UAMP v0.2 ingest (0 Sakura Chat / 0 Sakura Embeddings calls)
    ing = requests.post(
        f"{LMOS_DATA_URL}/v2/memories/ingest",
        headers={**lmos_headers, "Idempotency-Key": idem_key, "X-LMOS-Consistency": "strong"},
        json={
            "write_scope": LMOS_SCOPE,
            "classification": "internal",
            "event_kind": "user_turn",
            "effective_at": "2026-09-15T10:20:00+09:00",
            "raw_payload": sample_turn,
        },
        timeout=15,
    )
    ing.raise_for_status()
    assert ing.json()["payload_sha256"] == payload_sha

    # 2. Local UAMP v0.2 recall + dual SHA-256 verification (0 Sakura calls)
    rec = requests.post(
        f"{LMOS_DATA_URL}/v2/memories/recall",
        headers=lmos_headers,
        json={"query": "最終確定総予算額はいくらですか", "read_scopes": [LMOS_SCOPE], "top_k": 5},
        timeout=15,
    )
    rec.raise_for_status()
    items = rec.json().get("items") or []
    verified_contexts = []
    for item in items:
        ver = requests.post(
            f"{LMOS_DATA_URL}/v2/memories/verify",
            headers=lmos_headers,
            json={
                "event_id": item["event_id"],
                "expected_sha256": item["sha256_digest"],
                "utf8_byte_span": item["utf8_byte_span"],
            },
            timeout=15,
        )
        ver.raise_for_status()
        vb = ver.json()
        assert vb["verified"] is True
        local_sha = hashlib.sha256(vb["raw_span_text"].encode("utf-8")).hexdigest()
        assert local_sha == vb["recomputed_sha256"] == item["sha256_digest"]
        verified_contexts.append(item["excerpt"])

    # 3. Single Sakura Chat Completions call (100% of Sakura quota reserved for final generation)
    total_sakura_reqs = 0
    if total_sakura_reqs >= MAX_TOTAL_REQUESTS:
        raise RuntimeError("Circuit breaker tripped")
    total_sakura_reqs += 1
    chat = requests.post(
        f"{SAKURA_BASE_URL}/chat/completions",
        headers=sakura_headers,
        json={
            "model": SAKURA_CHAT_MODEL,
            "messages": [
                {"role": "system", "content": "記録の最新確定値のみに基づき日本語で簡潔に回答してください。"},
                {"role": "user", "content": "記録:\n" + "\n".join(verified_contexts) + "\n\n質問: 最終確定総予算額はいくらですか？"},
            ],
            "temperature": 0.0,
            "max_tokens": 128,
        },
        timeout=60,
    )
    chat.raise_for_status()
    body = chat.json()
    if body.get("model") != SAKURA_CHAT_MODEL:
        raise RuntimeError(f"Model mismatch: {body.get('model')}")
    print(json.dumps({
        "sakura_chat_reqs": total_sakura_reqs,
        "sakura_embed_reqs": 0,
        "verified_items": len(verified_contexts),
        "answer_preview": body["choices"][0]["message"]["content"][:120],
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
