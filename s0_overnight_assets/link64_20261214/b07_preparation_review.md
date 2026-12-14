B07 attempt02 is prepared for review: 58 new reference payloads, zero generation refusals, no native outcomes. The selected families are `cyl50_yuanke` and `cyl30x200z50_local_mocap`, with all 29 declared variants per family. The rejected penta60 attempt remains preserved.

The full raw inventory is 256 references in nine unchanged shards: 249 B06 plus seven legacy rehearsal references. Every raw row appears exactly once in `admission_proposal.json`, keyed by original shard SHA256 and row. The proposal includes 249 and explicitly excludes seven, pending root approval. No exclusion or snapshot creation has been applied.

| Proposed exclusion | References | Reason |
|---|---:|---|
| `pass_t01_p14_9ed10bc2/c1` | 1 | Ground-start initialization cannot be established from the retained hash-bound metadata. |
| `pass_t01_p15_1b0dee46/c1`, `/c2`, `/c3` | 3 | Same missing initialization contract. |
| `pass_t01_p16_57519703/c1`, `/c2`, `/c3` | 3 | Same legacy metadata gap; these bundles predate the provenance installation. |

All seven current reference files match their bundle `files.bench_sha256`. Both public source recordings and the mesh match independent earlier catalog and geometry-attempt hashes. Their worker hashes match the installed bench, whose captured startup contract starts at reference row0 and continues to its end. These facts recover source identity and native playback origin. They do not establish that the generated reference preserves a ground-start acquisition prefix: old bundles have no initialization certificate or complete generator-prefix binding; old jobs/shards also did not capture the reference digest. Positive attach rows and a hash of the underlying skill alone do not close that gap. This is a provenance/domain exclusion proposal, not a finding that any observed motion was invalid. No task-reference poses, task plans, task geometry or labels were read.

The source proofs in `rehearsal_linkage.json` are:

| Public recording | References | Source SHA256 |
|---|---:|---|
| `hammerS_20261023_204056_56s` | 3 | `c5a7ca85591cbae2b68b82b26dcc266f94adc909d55aeb13089db3e73df8bb8b` |
| `hammerS_20261023_210635_60s` | 4 | `9dadab256c6d63c08fbf601d3f6a71f54db9bf462fe369bb1f825613fcad96c3` |

Both use mesh SHA256 `dca3dd85ee1cf8440e65b244319bc0be00d46d080023c2061464590ed666df8f`. All seven connect only to the existing hammerS fit group; they would add no independent family. Their initialization remains unknown. The proposal does not invent partition/eligibility fields for them.

The installed `grouped_items(..., inherited=parent, new_train_role="fit")` successfully checks the complete proposed metadata set. Every one of the 414 inherited identities, group digests and roles is identical to B06; thresholds are unchanged.

| Role | B06 refs/groups | Proposed B07 refs/groups |
|---|---:|---:|
| Fit | 116/4 | 174/6 |
| Stop | 58/2 | 58/2 |
| Calibration | 75/3 | 75/3 |
| Qualification | 165/5 | 165/5 |

The proposed final declaration contains 472 references: 307 development after all 58 B07 outcomes are collected, plus 165 untouched qualification references. No qualification outcome was read or generated. At present only the 249 old development references have labels; B07 remains unmeasured. No class-balance yield or predictor improvement is claimed.

`snapshot_copy_plan.json` maps all nine original shard paths/hashes to an auditable raw archive and the six approved B06 shard copies to snapshot `data/`. After explicit approval, originals remain byte-identical; excluded rows remain in the archive and admission ledger. The future three B07 shards are imported completely with the existing assembler. Strict `Store` reads the entire snapshot `data/` directory with current identity and train/calibration partitions, followed by `split_records`; a separate assertion requires its 307 reference hashes to equal the explicit admission 249 plus all 58 B07. No `sources`, `files`, `max-train` or row mask bypass is used. Missing B07 labels keep training blocked.

`review_commands.json` contains exact native/import/declaration/strict-coverage argv and the snapshot creation sequence. The declaration uses the three unchanged B06 chosen manifests plus the new B07 all-manifest, `--extend-frozen` the original declaration, and `--new-train-role fit`. It deliberately has no fabricated rehearsal manifest. Snapshot creation/freezing and every future native/import/fit operation remain unexecuted and require root review/reservation. Before snapshot creation, the complete current raw path/hash map must still match this inventory; any added rehearsal shard requires a refreshed decision inventory.

Generation ran with one CPU worker and threads 1 under the absolute lock. Launch preflight: 2026-12-14T07:58:01.279045Z; child completion/lock released by 07:58:05.272240Z. These bound lock ownership; exact flock acquisition/release instants were not instrumented. Elapsed 3.993s, peak child RSS 97,732KiB, exit 0. All 58 hashes, finiteness and quaternion checks passed, along with 26 exact continuation-prefix checks and both basis/acquisition-prefix checks. All 60 generation events, including two bases, are retained. No further lock was acquired during metadata review.

`FUTURE_INITIALIZATION_CAPTURE.md` stages the minimal future producer contract so new task rehearsals need not remain perpetually unknown. It is a proposal only; no live patch is included or installed. The same-turn failure ledger records the legacy p16 provenance addendum. Current S0 and all live source files remain unchanged by this work.
