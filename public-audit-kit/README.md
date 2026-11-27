# LongMemOS public benchmark audit kit

Run `python verify_public_kit.py` in this directory with Python 3.10 or later. Verification is offline and requires only the standard library. It checks the complete file inventory and SHA-256 digests, validates question identities and counts, and recomputes aggregate marks from the recorded judgments.

The LongMemEval S and M results each cover 500 questions. LoCoMo reports categories 1–4 and the full five-category population separately. BEAM reports the proportion meeting the 0.5 threshold and the mean rubric mark separately. PersonaMem-v2 reports both measures over its full 128k population. A completed MemoryAgentBench edition covers 2,071 items in 14 sources. Its report gives five aggregation conventions and the recommendation cutoff sensitivity. The native recommendation metric is Recall@10. The alternate calculation uses each recommendation item's Recall@5. Four capabilities averaged equally can yield different values when their constituent tasks have different sizes. Exact fractions preserve the recorded per-item precision.

The prediction column contains the recorded answer with private strings replaced by [redacted] where required. The original judgments, item identities, marks and verdicts are preserved. The kit replays published aggregates. It does not contact a provider or repeat model inference. The separate category distributions are views of the same items and should not be added together. The fraction marked correct is not interchangeable with a mean on a partial-credit task.

The manifest identifies this edition. Compare its SHA-256 with a separately obtained release receipt to authenticate the edition.
