# Project Aoba（青葉製作所）日本語仕様変更ベンチマーク実測結果（さくらインターネット AI Engine）

- **Dataset**: `project_aoba_jp_50q`（12 セッション / 168 発話 / 50 問 / `top_k=8`）
- **Primary Chat Model**: `llm-jp-3.1-8x13b-instruct4`
- **Embeddings Model**: `multilingual-e5-large`
- **Model-Switch Control (Group B2)**: `gpt-oss-120b`（同一暗号化ストア再利用、`reingest_calls=0`）
- **Circuit Breaker Audit**: 実測合計 `274 / 300` リクエスト（Chat `212` + Embeddings `62`）
- **Local Memory Telemetry (`127.0.0.1:18090`)**: 書込 P50 `8.317 ms` / P95 `18.047 ms` | 検索コア P50 `0.266 ms` / P95 `0.547 ms` | SHA-256 検証 `50/50`

## Group A vs Group B 総合比較（Chat / Embeddings 厳密分離）

| Group | Model | 正答率 | SHA-256 検証 | 合計 Chat Req | 合計 Embed Req | 設問単価 (Chat / Embed) | 月間無料枠 (Chat 3,000 / Embed 10,000) 実質Q&A上限 | QA E2E P50 / P95 (ms) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `Group_A_LLM_Memory_Rerank` | `llm-jp-3.1-8x13b-instruct4` | 36/50 (72.0%) | N/A | 112 | 62 | 2 / 1 | **1494問** (Chat:1494 / Embed:9988) | 4180.636 / 6365.577 |
| `Group_B_LongMemOS_Passthrough` | `llm-jp-3.1-8x13b-instruct4` | 38/50 (76.0%) | 50/50 | 50 | 0 | 1 / 0 | **3000問** (Chat:3000 / Embed:無消費(0)) | 2089.766 / 4269.954 |
| `Group_B2_LongMemOS_ModelSwitch_120B` | `gpt-oss-120b` | 42/50 (84.0%) | 50/50 | 50 | 0 | 1 / 0 | **3000問** (Chat:3000 / Embed:無消費(0)) | 2062.851 / 4282.12 |

## フェーズ別 API リクエスト内訳（Chat / Embeddings 分離）

| Group | 書込 Chat | 書込 Embed | 検索 Chat | 検索 Embed | リランク Chat | 最終生成 Chat | 消費トークン (Prompt / Completion) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Group_A_LLM_Memory_Rerank` | 12 | 12 | 0 | 50 | 50 | 50 | 85544 / 17531 |
| `Group_B_LongMemOS_Passthrough` | 0 | 0 | 0 | 0 | 0 | 50 | 32758 / 11055 |
| `Group_B2_LongMemOS_ModelSwitch_120B` | 0 | 0 | 0 | 0 | 0 | 50 | 58392 / 19890 |

## カテゴリ別正答率

| Category | `Group_A_LLM_Memory_Rerank` | `Group_B_LongMemOS_Passthrough` | `Group_B2_LongMemOS_ModelSwitch_120B` |
|---|---:|---:|---:|
| `spec_override` | 11/12 (91.7%) | 12/12 (100.0%) | 12/12 (100.0%) |
| `precision_detail` | 8/10 (80.0%) | 10/10 (100.0%) | 8/10 (80.0%) |
| `temporal_reasoning` | 8/10 (80.0%) | 8/10 (80.0%) | 8/10 (80.0%) |
| `cross_session_constraint` | 3/8 (37.5%) | 3/8 (37.5%) | 4/8 (50.0%) |
| `negation_abstention` | 6/10 (60.0%) | 5/10 (50.0%) | 10/10 (100.0%) |
