# LongMemOS 公開ベンチマーク監査キット（10,957問・オフライン再現検証）

[![arXiv](https://img.shields.io/badge/arXiv-2612.04831-b31b1b.svg)](https://arxiv.org/abs/2612.04831)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24623205.svg)](https://doi.org/10.5281/zenodo.24623205)

[English](./README.md) | [简体中文](./README_ZH.md) | **日本語** | [読み取り専用サンドボックス](https://sandbox.longmemos.com) | [UAMP v1.0.0](https://github.com/LongmemOS/uamp-spec/tree/v1.0.0) | [arXiv:2612.04831](https://arxiv.org/abs/2612.04831) | [Technical Report (Zenodo DOI)](https://doi.org/10.5281/zenodo.24623205) | [Project Aoba 50Q (さくらAI Engine実測)](./examples/sakura-project-aoba-50q/) | [公式サイト (JA)](https://longmemos.com/ja) | [ブラインド評価の申し込み](./VERIFICATION_REQUEST.ja.md)

本リポジトリは、AI エージェント向け決定論的長期記憶 OS **LongMemOS** の公開ベンチマーク監査パッケージ（`public-audit-kit`）を収録しています。

ヘッドラインのスコア表だけを提示するのではなく、**5 つの公開ベンチマーク（計 10,957 問）** における設問単位のログと SHA-256 ダイジェストを公開し、第三者が外部 API キーやネットワーク接続なしでローカル検証できる構成としています。

## 検証条件と公開範囲

| 項目 | 設計仕様（検証条件） |
|---|---|
| 実行形態 | オフラインで動作する商用のクローズドソース製品 |
| 書き込み時の LLM 呼び出し | **0 回**（要約生成を行わず、原文レコードを決定論的に保存） |
| 常駐メモリ消費量 | 約 **75 MB**（社内検証環境での観測値） |
| 証跡・改ざん検知 | レコード単位の **SHA-256 プロベナンス（来歴証明）** |
| 公開資料 | [UAMP 仕様と SDK](https://github.com/LongmemOS/uamp-spec) および本監査キット |

## 公開ベンチマーク検証サマリー

[arXiv:2612.04831v1 Table 1](https://arxiv.org/abs/2612.04831) は、評価時のビルド `6fe5dc92` に固定した結果です。技術報告書は [Zenodo](https://doi.org/10.5281/zenodo.24623205) に DOI `10.5281/zenodo.24623205` で収録されています。

- **回答モデル**　LongMemEval-S（95.40%）と LongMemEval-M（92.40%）には `deepseek-v4-1-flash-261017` を、LoCoMo、BEAM、PersonaMem-v2、MemoryAgentBench には `deepseek-v4.1-flash-1017` を使用しました。
- **採点方法**　`gpt-4o-2024-08-06` が 9,286 問を採点し、残る 1,671 問はすべて MemoryAgentBench の設問で、決定論的な評価指標を使いました。CR-MH の成績は **10/100**（SubEM）です。

- **検証対象**: 5 公開ベンチマーク・計 **10,957 問**（19 ファイル構成の監査パッケージ）
- **ゼロショット LoCoMo（全 1,986 問・コード変更なし）**:
  - カテゴリ 1–4 合計: **92.86%**
  - カテゴリ 5（回答を控えるべき設問）では **65.02%**
  - 全 5 カテゴリ合計: **86.61%**
- **LongMemEval-M およびマルチセッション想起**: 時間経過に伴う仕様変更・知識更新・嗜好変化を含む長期対話データセットを対象に、プロンプト水増しや部分抽出を行わず全件を記録しています。

## 商用版の更新履歴（Commercial Release Evolution）

以下は商用版のリリース試験の結果です。CR-MH の比較には、回答に使える資料の容量に応じて別々の基準値を用いました。論文の Table 1 は変更していません。

| リリース | 測定項目 | 結果 |
|---|---|---|
| LongMemOS Enterprise v2.6.0 GA | CR-MH（12 KiB 制限） | **23 → 83/100**。本文以外のオーバーヘッドの変化率は **-36.14%** |
| v2.6.0 GA | CR-MH（容量の上限を拡大） | **64 → 92/100** |
| v2.6.0 GA | BEAM-10M のピークメモリ使用量 | **66.58 MiB** |
| LongMemOS Enterprise v2.6.1 GA | [UAMP v1.0.0](https://github.com/LongmemOS/uamp-spec/tree/v1.0.0) の HTTP ブラックボックス適合試験 | 全項目に合格（**44/44**） |

署名済みの配布物は [Trust Center v6](https://longmemos.com/trust) で確認できます。[ZeroOS v2.2.0-GA](https://zeroosai.com/) などの連携手順は [日本語版](https://longmemos.com/ja/integrate) と [英語版](https://longmemos.com/integrate) をご覧ください。

## ローカルでのオフライン検証

リポジトリを取得した後は、Python 3.10 以降の標準ライブラリだけでオフライン検証ができます。

```bash
git clone https://github.com/LongmemOS/longmemos-benchmarks
cd longmemos-benchmarks/public-audit-kit
python3 -I verify_public_kit.py
```

正常に検証が完了すると、以下の出力が得られます。

```text
Verified 10957 records and all package digests.
```

### 検証スクリプトが確認する項目
1. `public-audit-kit` のファイル構成と、マニフェストに記載された 18 ファイルの SHA-256 ハッシュ
2. 全 10,957 件の監査レコードの構造整合性および欠損チェック
3. 公開済みの回答と判定結果を使ったスコアの再計算

## サンドボックスで試す

[読み取り専用サンドボックス](https://sandbox.longmemos.com) では、ログインせずに検索結果の例と根拠となる原文を確認できます。

**API で書き込みを試す場合** は、専用のキーとスコープが必要です。

1. サンドボックスで GitHub にログインし、発行されたキーとスコープを下の例に設定してください。キーは公開しないでください。
2. `curl` で書き込みと検索を試します。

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

3. Python 3 の標準ライブラリを使って、書き込み、検索、UTF-8 バイト範囲の SHA-256 照合を行います。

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

## 関連リンク（シナリオ別）

- **arXiv 技術プレプリント (`cs.AI`)**: https://arxiv.org/abs/2612.04831 （PDF: https://arxiv.org/pdf/2612.04831 · DOI: https://doi.org/10.48550/arXiv.2612.04831）
- **さくらインターネット AI Engine 日本語50問ベンチマーク（Project Aoba / Zennfes Autumn 2026）**: [`examples/sakura-project-aoba-50q/`](./examples/sakura-project-aoba-50q/) （合成50問データセット・全誤答ログ・再現用スクリプト / 解説 Zenn 記事: https://zenn.dev/longmemos/articles/25849c4cb92301）
- **規程改定・時系列監査と RAG 精度限界の実装解説（JA ランディングページ）**: https://longmemos.com/ja/rag-limits-temporal-rule-audit-longmemeval-2026
- **UTF-8 バイトオフセット・SHA-256 整合性検証（JA ランディングページ）**: https://longmemos.com/ja/byte-offset-sha256-evidence-chain-onprem-llm-memory-20261202
- **公開スコアの再計算キット 固定リリース (`v2.0.5-audit-20261127`)**: https://github.com/LongmemOS/longmemos-benchmarks/releases/tag/v2.0.5-audit-20261127
- [UAMP v1.0.0 の仕様と SDK](https://github.com/LongmemOS/uamp-spec/tree/v1.0.0)
- **Hugging Face データセット**: https://huggingface.co/datasets/LongmemOS/longmemos-benchmarks
- **技術レポート (Zenodo DOI)**: https://doi.org/10.5281/zenodo.24623205
- **公式サイトトップ / PoC お問い合わせ (JA)**: https://longmemos.com/ja | [評価相談フォーム](https://longmemos.com/ja#inquiryForm)

## 引用 (Citation)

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
