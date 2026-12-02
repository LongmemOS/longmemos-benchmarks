# ブラックボックス・ブラインド評価 ＆ 第三者検証申請ガイド（日本語）

> **言語:** [English](./VERIFICATION_REQUEST.md) | 日本語（本ドキュメント）

LongMemOS の商用クローズドソース Rust カーネル（`mb-server`）の知的財産を保護しつつ厳格な再現性を担保するため、外部評価者・情報システム部門（情シス）・SIパートナー向けに **3 段階の独立検証チャネル** を提供しています。

## Tier 1：即時オフライン監査（事前申請不要）

本リポジトリをクローンすることで、公開済みの **全 10,957 問の検証レコード** と SHA-256 チェックサムを外部依存ゼロのローカル環境で即座に再計算・検証できます。

```bash
cd public-audit-kit
python3 -I verify_public_kit.py
```

また、[`public-audit-kit/`](./public-audit-kit/) 配下の任意の `predictions_and_judgments.sanitized.jsonl` に対し、検証者ご自身の LLM Judge スクリプトで独自に再採点することも可能です。

---

## Tier 2：72時間隔離サンドボックスによるブラックボックス評価

**主な対象者：**
* 公開ベンチマーク・リーダーボードの運営者（Agent Memory Leaderboard、LongMemEval、PersonaMem、MemoryAgentBench、BEAM、LoCoMo、OmniMemEval 等）
* 学術論文査読者および独立評価ラボ
* 企業の情報システム部門（情シス）・SIer・セキュリティ技術評価チーム

**ご提供内容：**
* **[UAMP v0.2 公開仕様](https://github.com/LongmemOS/uamp-spec)** に厳密準拠したテナント隔離 HTTPS エンドポイント（凍結済み `mb-server` バイナリ SHA-256: `6fe5dc92554adaad94128f44d566c826a95f0dedc332d929e6d3e09f3ab6baba` がバックエンドで稼働）
* **72時間期限付き・クォータ分離 API キー**（東京リージョンの隔離クラウドサンドボックスにオンデマンド展開。TTL 期限到達または手動失効時に一時テナントデータはディスクから `0` バイトへ完全消去）
* すべての検索応答（recall）に付与される UTF-8 バイト範囲プロベナンスおよび二重 SHA-256 検証レシート
* 自己完結型 10問プロトコル検証フィクスチャ対応のステップ別実機手順（独自データセット用 `--fixture <path>` オプション対応）：
  * [72時間隔離ブラックボックス評価ガイド（日本語）](https://github.com/LongmemOS/uamp-spec/blob/main/docs/EVAL_72H_GUIDE.ja.md) | [English Guide](https://github.com/LongmemOS/uamp-spec/blob/main/docs/EVAL_72H_GUIDE.md) | [简体中文实操指南](https://github.com/LongmemOS/uamp-spec/blob/main/docs/EVAL_72H_GUIDE.zh-CN.md)
* **データ送信先と機密 `--fixture` に関するご注意：** 検証者の LLM API キー（`READER_API_KEY` / `JUDGE_API_KEY`）、生成回答、参照正解、および判定スコアは `eval.longmemos.com` へ一切送信されません。エンドツーエンド実行時は次の 3 つの送信先へ通信します：**（1）Stage-S**（`eval.longmemos.com` 東京ゲートウェイ：投入対話ターン・検索クエリ・verify ハッシュ）、**（2）Stage-A**（`READER_BASE_URL`：設問＋最大 20 件の検索結果抜粋と根拠 ID）、**（3）Stage-J**（`JUDGE_BASE_URL`：設問・生成回答・回答可能設問の参照正解）。既定の Reader / Judge エンドポイントは環境変数で自社準拠エンドポイントやローカルモデルへ切替可能です。既定ウォークスルーは合成サンプル `Project Horizon` を使用します。`--fixture <path>` で社内データ・機密データを投入される場合は、上記 3 つの送信先のコンプライアンスを事前にご確認いただくか、`eval@longmemos.com` より **Tier 3 の NDA オフライン完全閉域（エアギャップ）バイナリ検証環境** をご申請ください。

**申請方法（日本語での申請・やり取りに対応）：**
件名を `[LongMemOS Blind Eval Request] <組織名 / プロジェクト名>` とし、**`eval@longmemos.com`** 宛てにメールをお送りいただくか（または [https://longmemos.com/ja#inquiryForm](https://longmemos.com/ja#inquiryForm) よりご送信）、以下の 4 項目をご連絡ください：
1. ご担当者様氏名、ご所属（法人・研究機関等）、公式ドメインメールアドレスまたは GitHub アカウント名
2. 検証対象となるベンチマークまたは非公開評価データの規模感（想定セッション数・クエリ件数）
3. ご希望の 72時間検証実施時間帯（UTC または JST 表記）
4. 本エンドポイントを評価目的のみに利用し、自動リバースエンジニアリングや無許可の高負荷フラッディングを行わない旨のご確認

通常 **1〜2 営業日以内** に評価キーと接続情報をご案内いたします。

---

## Tier 3：オンプレミス／閉域網（エアギャップ）エンタープライズ PoC（NDA 締結下）

金融機関・医療機関・精密製造業・国内 SIer 等において、社内プライベート環境（Linux x86_64、Windows 11、または RK3588 ARM64 エッジノード）での完全閉域・オフライン実機検証が必要な場合は、**`eval@longmemos.com`** または [https://longmemos.com/ja#inquiryForm](https://longmemos.com/ja#inquiryForm) までお問い合わせください。
