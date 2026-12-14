# B06 m7 candidate sealed

The exact five-seed fit completed once in125.89s using all249 development references. Seeds0–4 stopped at6001,4001,3001,3001,3601 steps under the unchanged default budgets and declared stop partition. No extra fit, reseed, qualification or promotion.

Candidate model SHA256: `00edbcee923579604b225b4082d10f8ffe325fc3efe61701288a4bd62c4e186e`. Model weights plus endpoint/hold calibration maps, metrics, per-member predictions and model card are hashed in `candidate_seal.json` and set read-only. All five members have finite weights and finite monotonic calibration maps. Predicted arrays contain exactly116fit/58stop/75calibration references, no qualification rows. Runtime, declaration, training code, source/mesh, shard and reference hashes still match preparation.

Peak sampled GPU1,850MiB; RSS2,179MiB; minimum MemAvailable18,577MiB and GPUfree26,750MiB. No resource guard breach; reservation released.

Calibration diagnostics are in-sample to their fitted maps and are not qualification evidence: AUROC0.653, will-track81.5% (27decisions), will-fail count0, top1 66.7% across3groups, ECE0.061 and maximum bin gap0.105. These do not establish useful turn predictiveness. Await root review and explicit qualification reservation; no thresholds or matrix changes.
