# LongMemOS 公开基准审计包（5 项基准 · 6 个集合 · 10,957 题）

[![离线复算](https://img.shields.io/badge/离线复算-10%2C957%20题全量验真-brightgreen)](#快速离线一键复算零第三方依赖)
[![零写入费](https://img.shields.io/badge/写入期%20LLM-0%20次调用%20%28￥0%29-blue)](#架构概要与双层透明验真体系)
[![冻结版内存](https://img.shields.io/badge/常驻内存-~75%20MB%20%28千万字峰值%20195%20MB%29-informational)](#架构概要与双层透明验真体系)
[![代码许可](https://img.shields.io/badge/代码许可-Apache--2.0-lightgrey)](./LICENSE-CODE)
[![数据许可](https://img.shields.io/badge/审计数据-CC--BY--4.0-lightgrey)](./LICENSE-DATA)
[![arXiv](https://img.shields.io/badge/arXiv-2612.04831-b31b1b.svg)](https://arxiv.org/abs/2612.04831)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24623205.svg)](https://doi.org/10.5281/zenodo.24623205)

[English](./README.md) | **简体中文** | [日本語](./README.ja.md) | [免登录只读沙盒](https://sandbox.longmemos.com) | [UAMP v1.0.0](https://github.com/LongmemOS/uamp-spec) | [arXiv:2612.04831](https://arxiv.org/abs/2612.04831) | [技术报告 (Zenodo DOI)](https://doi.org/10.5281/zenodo.24623205) | [Project Aoba 50Q 日语实测](./examples/sakura-project-aoba-50q/) | [申请第三方黑盒盲测复验](./VERIFICATION_REQUEST.md)

本仓库公开 LongMemOS 在 5 项长程记忆基准、6 个集合上的逐题脱敏预测、评分与运行记录，共 10,957 题。评测统一使用冻结版本 `6fe5dc92`（SHA-256 为 `6fe5dc92554adaad94128f44d566c826a95f0dedc332d929e6d3e09f3ab6baba`）。写入阶段不调用大模型或学习型嵌入模型，未按单项基准调参。

> **审计包逐字节完整性承诺**：[`public-audit-kit/`](./public-audit-kit/) 子目录完整保留经双人交叉安全终审封箱的 19 个原始公开文件，一字节未改（`SHA256SUMS.txt` 指纹：`faa2b703d59569971b297b7f49b1950cc6066922f728cd05425d11c05c59cb1f`；发布归档包 SHA-256：`3b4f04f7713e4af4c982f04935d75924f6e402b8af804fee3065abba6c64dcd5`）。

---

## 五榜六集终审成绩总览（10,957 题）

下表沿用 [arXiv:2612.04831v1 Table 1](https://arxiv.org/abs/2612.04831) 的冻结结果。技术报告归档于 [Zenodo](https://doi.org/10.5281/zenodo.24623205)，DOI 为 `10.5281/zenodo.24623205`。

- **作答模型**　LongMemEval-S 和 LongMemEval-M 使用 `deepseek-v4-1-flash-261017`。LoCoMo、BEAM、PersonaMem-v2 和 MemoryAgentBench 使用 `deepseek-v4.1-flash-1017`。
- **评分方法**　`gpt-4o-2024-08-06` 评判 9,286 题，MemoryAgentBench 中另有 1,671 题使用确定性指标。冻结版 CR-MH 的 SubEM 成绩为 **10/100**。

| 国际权威基准 | 评测集合与口径 | 题量 | 终审审计成绩 | 核心亮点与严格同口径对照说明 |
| :--- | :--- | ---: | :--- | :--- |
| **LongMemEval-M** | 官方全量（150 万 Token） | 500 | **`92.40%`**（`462/500`） | **全量 150 万 Token 端到端公开成绩**（与 MemStrata `427/500` 相差 +35 题，与 Open Agentic Brain `415/500` 相差 +47 题）。 |
| **PersonaMem-v2** | 官方 128k 开放式全量（剥离全部 200 个 `role=system` 画像头） | 5,000 | 均分 **`75.9200%`**<br>通过率（`>=0.5`）**`80.3600%`**（`4,018/5,000`）<br>高分段（`>=0.9`）**`65.4200%`**（`3,271/5,000`） | **公开可核验全量实测成绩**（作答：`deepseek-v4.1-flash-1017`；裁判：`gpt-4o-2024-08-06`；本次评测日志观察到 11 档 `0.0–1.0` 连续评分，严格满分 `1.0` 占 `35.1000%`、`0.9` 占 `30.3200%`，`0.5` 临界及格仅占 `4.8800%`）。**`96k+` 超远距 `76.10%`**；偏好更新 `updated=True` **`80.27%`**（相对静态题 `+5.50` 分）；主动遗忘 `80.26%`。 |
| **MemoryAgentBench** | 官方规范全集（14 子源 / 130 上下文） | 2,071 | 全量微平均 **`75.9210%`**（通过率 `76.24%`）<br>四能力按题加权 **`66.9565%`**<br>14 源等权 **`70.4529%`**<br>论文分组 R@10 **`64.7529%`**<br>**严对齐 R@5 `63.6383%`** | **单轮召回、0-LLM 写入**。**严格口径披露**：在 `recsys_redial_full` 严对齐表 1 的 `Recall@5`（`14.0833%`）下，综合分为 `63.64%`（距写入重 LLM + 7 轮 Agentic 的 Infini Memory-A `64.70%` 差 `-1.06` 分，**不宣称同口径超过 Infini**），高于 GPT-5-mini 全上下文（`60.6%`）与同模型全量 Raw-RAG（`53.41%`）。**单跳冲突消解 `CR-SH 91.00%`**（EM `90%`，达 Mem0 `18%` 的 5.1 倍，高于 GPT-4o `60%` 与 Infini `81%`）；**多跳冲突 `CR-MH 10.00%`**（多跳级联冲突仍有较大改进空间）；`AR 86.80%`、`TTL 71.86%`、`LRU 58.67%`（`detective_qa 94.37%`）。 |
| **LongMemEval-S** | 官方全量 | 500 | **`95.40%`**（`477/500`） | **配对检验结果**（精确 McNemar 检验与 Loom/Synap 无统计显著差异；高于 Mem0 `467/452` 及 MemMachine 论文 `93.0%` / 第三方复测 `63.6%`）。 |
| **LoCoMo** | 常规四类（Cat 1–4）<br>（含 Cat 5 全量） | 1,540<br>（1,986） | 常规四类 **`92.86%`**（`1,430/1,540`）<br>五类全量 **`1,720/1,986`** | 常规四类比 Loom（`1,380/1,540`）多答对 50 题。**诚实短板披露**：Cat 5 对抗拒答为 `290/446 (65.02%)`，已列为 v2.1 重点优化项。 |
| **BEAM** | 官方 1M–10M 千万字全量 | 900 | 总通过率 **`71.22%`**（`641/900`）<br>1M `73.86%` · 10M `62.00%`<br>10M 要点均分 **`57.13%`** | **千万字压测峰值内存仅 ~195 MB**。10M 要点均分高于 MemMachine（`51.90%`）与 Mem0（`43.33%`）。 |

### PersonaMem-v2（128k 全量 5,000 题）得分分布（本次评测日志观察到 11 档）

开放式裁判在本次评测日志观察到步长 `0.1` 的 11 档连续评分（`0.0` 至 `1.0`）。全量 5,000 题精确分布如下（可直接用本仓库 JSONL 复算）：

* **`>= 0.9` 高分段**：**`3,271 / 5,000`（`65.4200%`）** —— 其中严格 `1.0` 为 `1,755` 题（`35.1000%`），`0.9` 为 `1,516` 题（`30.3200%`）；
* **`0.6–0.8` 中高分段**：`503 / 5,000`（`10.0600%`）—— `0.8` 占 `212` 题、`0.7` 占 `160` 题、`0.6` 占 `131` 题；
* **`0.5` 及格临界**：仅 `244 / 5,000`（`4.8800%`）—— 总通过率（`>= 0.5`）**`4,018 / 5,000`（`80.3600%`）**；
* **`0.0–0.4` 未通过**：`982 / 5,000`（`19.6400%`）—— `0.4` 占 `91` 题、`0.3` 占 `309` 题、`0.2` 占 `316` 题、`0.1` 占 `21` 题、`0.0` 占 `245` 题。

---

## 商用版本演进（Commercial Release Evolution）

以下数据来自商用版发行测试。CR-MH 的两组比较各有自己的起点，分别为 23 题和 64 题。论文 Table 1 的结果保持原样。

| 发行版 | 测试项 | 结果 |
|---|---|---|
| LongMemOS Enterprise v2.6.0 GA | CR-MH，紧窗 12 KiB | **23 → 83/100**，非正文开销变化 **-36.14%** |
| v2.6.0 GA | CR-MH，宽窗 | **64 → 92/100** |
| v2.6.0 GA | BEAM-10M 峰值内存 | **66.58 MiB** |
| LongMemOS Enterprise v2.6.1 GA | [UAMP v1.0.0](https://github.com/LongmemOS/uamp-spec/tree/v1.0.0) HTTP 黑盒一致性验收 | 通过 **44/44** 项 |

在 [Trust Center v6](https://longmemos.com/trust) 核验签章制品。接入 [ZeroOS v2.2.0-GA](https://zeroosai.com/) 等客户端时，可查阅[英文集成指南](https://longmemos.com/integrate)或[日文集成指南](https://longmemos.com/ja/integrate)。

---

## 快速离线一键复算（零第三方依赖）

获取仓库后，可用 Python 3.10 及以上版本的标准库离线复算 **10,957 题**，并校验审计包内的 SHA-256 摘要。

```bash
git clone https://github.com/LongmemOS/longmemos-benchmarks.git
cd longmemos-benchmarks/public-audit-kit
python3 -I verify_public_kit.py
```

预期终端精确输出：

```text
Verified 10957 records and all package digests.
```

---

## 体验公开沙盒

打开[只读沙盒](https://sandbox.longmemos.com)即可查看示例结果和原文证据，无需登录。

**可选的 API 写入练习**需要单独的密钥和授权范围。

1. 在沙盒中通过 GitHub 登录，使用系统分配的密钥和作用域替换下方示例中的占位符。请勿公开密钥。
2. `curl` 写入与召回验证：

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

3. 零第三方依赖标准 Python 3（写入 -> 召回 -> UTF-8 SHA-256 验真）：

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

## 架构概要与双层透明验真体系

* **证据核验**　可以按原文的 UTF-8 字节范围核对 SHA-256 摘要，并通过 `supersedes` 查看规则的版本替代关系。
* **冻结版内存与启动时间**　普通 PC 常驻约 `75 MB`，记录下界为 `47.1 MiB`，冷启动为 `0.167 s`，千万字压测峰值为 `~195 MB`。
* **商用边界**　LongMemOS 是闭源商用软件。公开资料包括 [UAMP 协议及 SDK](https://github.com/LongmemOS/uamp-spec) 和本仓库的审计包。
  1. **离线复算**　使用审计包中的逐题结果和脚本核验得分。
  2. **独立盲测**　如需使用自有题集评估，请查阅[申请说明](./VERIFICATION_REQUEST.md)。

---

## 脱敏说明与诚实局限性披露

* **脱敏覆盖透明度**：公开发布前已通过双层独立安全终审。全量 `10,957` 条记录中共有 **`719` 行（累计 `1,347` 处）** 对 `prediction` 文本做了保守词法 `[redacted]` 局部掩码（`longmemeval` 9 行、`locomo` 23 行、`beam` 78 行、`personamem-v2` 594 行、`memoryagentbench` 15 行），**`item_id`、`judge_score`、`judge_verdict` 与 `judge_model` 均保留原值**。
* **冻结版已知局限**
  1. **对抗拒答（`LoCoMo Cat 5: 65.02%`）**：面对高相似度干扰项且真值缺失时存在过度作答倾向；
  2. **多跳级联冲突（`MAB CR-MH: 10.00%`）**：单轮确定性检索在多跳级联冲突与状态更新上仍有较大改进空间；
  3. **长篇叙事摘要（`MAB infbench_sum: 33.32%`）**：细粒度片段召回流畅度得分为满分，但连续长文覆盖率（`Recall 35.91%`）低于邻域窗口扩展方案。

---

## 按场景分流文档与固定发布版本

* **arXiv 技术预印本 (`cs.AI`)**: https://arxiv.org/abs/2612.04831 （PDF: https://arxiv.org/pdf/2612.04831 · DOI: https://doi.org/10.48550/arXiv.2612.04831）
* **さくらインターネット AI Engine 日语 50 题实测（Project Aoba，Zennfes Autumn 2026）**: [`examples/sakura-project-aoba-50q/`](./examples/sakura-project-aoba-50q/) （50 题日语合成数据集、全量误答日志与复现脚本；配套 Zenn 参赛文：https://zenn.dev/longmemos/articles/25849c4cb92301）
* **公开分数复算工具包 固定发布版本 (`v2.0.5-audit-20261127`)**: https://github.com/LongmemOS/longmemos-benchmarks/releases/tag/v2.0.5-audit-20261127
* [UAMP v1.0.0 协议与 SDK](https://github.com/LongmemOS/uamp-spec/tree/v1.0.0)
* **英文基准复盘与对抗拒答拆解（EN 官网落地页）**: https://longmemos.com/adversarial-abstention-byte-span-provenance-agentic-memory-os-20261202
* **日文规程改定与 UTF-8 字节偏移溯源（JA 官网落地页）**: https://longmemos.com/ja/rag-limits-temporal-rule-audit-longmemeval-2026 | https://longmemos.com/ja/byte-offset-sha256-evidence-chain-onprem-llm-memory-20261202
* [LongMemOS 官网](https://longmemos.com) · [日语版](https://longmemos.com/ja) · [ZeroOS 官网](https://zeroosai.com/)

## 开源许可与引用

* **脚本与协议规范**：[Apache-2.0](./LICENSE-CODE)
* **脱敏评测数据与报告**：[CC-BY-4.0](./LICENSE-DATA)（上游题库版权归属详见 [`NOTICE`](./NOTICE)）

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
