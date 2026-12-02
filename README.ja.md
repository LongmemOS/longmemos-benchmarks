# LongMemOS 公開ベンチマーク監査キット（10,957問・オフライン再現検証）

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24623205.svg)](https://doi.org/10.5281/zenodo.24623205)

[English](./README.md) | [简体中文](./README_ZH.md) | **日本語** | [UAMP v0.2.0 Open Protocol](https://github.com/LongmemOS/uamp-spec/releases/tag/v0.2.0) | [Technical Report (DOI)](https://doi.org/10.5281/zenodo.24623205) | [公式サイト (JA)](https://longmemos.com/ja) | [Request Black-Box Blind Eval](./VERIFICATION_REQUEST.md)

本リポジトリは、AI エージェント向け決定論的長期記憶 OS **LongMemOS** の公開ベンチマーク監査パッケージ（`public-audit-kit`）を収録しています。

ヘッドラインのスコア表だけを提示するのではなく、**5つの公開ベンチマーク（計 10,957 問）** における設問単位のログと SHA-256 ダイジェストを公開し、第三者が外部 API キーやネットワーク接続なしでローカル検証できる構成としています。

## LongMemOS のアーキテクチャ前提

| 項目 | 設計仕様（検証条件） |
|---|---|
| 実行形態 | 単一 Rust バイナリ（オフラインファースト・閉域網動作対応） |
| 書き込み時の LLM 呼び出し | **0 回**（要約生成を行わず、原文レコードを決定論的に保存） |
| 常駐メモリ消費量 | 約 **75 MB**（社内検証環境での観測値） |
| 証跡・改ざん検知 | レコード単位の **SHA-256 プロベナンス（来歴証明）** |
| オープン仕様 | [**UAMP v0.2.0**](https://github.com/LongmemOS/uamp-spec/releases/tag/v0.2.0)（Universal Auditable Memory Protocol）準拠 |

## 公開ベンチマーク検証サマリー

- **検証対象**: 5 公開ベンチマーク・計 **10,957 問**（19 ファイル構成の監査パッケージ）
- **ゼロショット LoCoMo（全 1,986 問・コード変更なし）**:
  - カテゴリ 1–4 合計: **92.86%**
  - 全 5 カテゴリ合計: **86.61%**
- **LongMemEval-M およびマルチセッション想起**: 時間経過に伴う仕様変更・知識更新・嗜好変化を含む長期対話データセットを対象に、プロンプト水増しや部分抽出を行わず全件を記録しています。

## 10 秒で完了するローカルオフライン検証

Python 3 標準ライブラリのみで動作し、外部パッケージのインストールやクラウド通信は一切発生しません。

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
1. `public-audit-kit` 内全 19 ファイルの SHA-256 ハッシュ整合性
2. 全 10,957 件の監査レコードの構造整合性および欠損チェック
3. 外部エンドポイントへの通信に依存しない完全ローカル再現性

## 関連リンク（シナリオ別）

- **規程改定・時系列監査と RAG 精度限界の実装解説（JA ランディングページ）**: https://longmemos.com/ja/rag-limits-temporal-rule-audit-longmemeval-2026
- **UTF-8 バイトオフセット・SHA-256 整合性検証（JA ランディングページ）**: https://longmemos.com/ja/byte-offset-sha256-evidence-chain-onprem-llm-memory-20261202
- **公開スコアの再計算キット 固定リリース (`v2.0.5-audit-20261127`)**: https://github.com/LongmemOS/longmemos-benchmarks/releases/tag/v2.0.5-audit-20261127
- **UAMP v0.2.0 仕様・SDK 固定リリース**: https://github.com/LongmemOS/uamp-spec/releases/tag/v0.2.0
- **Hugging Face データセット**: https://huggingface.co/datasets/LongmemOS/longmemos-benchmarks
- **技術レポート (Zenodo DOI)**: https://doi.org/10.5281/zenodo.24623205
- **公式サイトトップ / PoC お問い合わせ (JA)**: https://longmemos.com/ja | [評価相談フォーム](https://longmemos.com/ja#inquiryForm)

## 引用 (Citation)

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
