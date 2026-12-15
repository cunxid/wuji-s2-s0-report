# Reference context at measured handoffs

The smallest safe change for this experiment is an offline reference-context guard. Keep each candidate in one native rollout from its original reset, and measure the entry condition before the turn. This preserves controller history by construction. It does not create online stage-boundary control.

## Scope and implementation

Staged `motion/reference_handoff.py::check_handoff(previous, proposed, target_cursor=..., lookahead_rows=40)` compares the complete protected prefix of object, wrist, fingers and optional interaction/link rows. It rejects missing future rows, changed channel presence/shape/dtype, nonfinite rows and any protected value change. Suffix lengths may differ. It has no controller, environment, file or mutation operations.

Use a full hold reference as `previous` and the complete turn candidate as `proposed`. At physical gate row `g`, pass `target_cursor=g+1`; protection extends through `g+41` inclusive. The caller remains responsible for validating the reference geometry and keeping the same physical rollout/controller state. Matching references alone does not certify acquisition or deterministic simulator behavior.

The current experiment's entry+49 gate therefore protects through entry+90. Its planned first turn row is entry+91, after the protected horizon. This makes the hold, profile and duration candidates share the same reference context through the measured gate, rather than only sharing a nominal pickup prefix.

Proposed installation is one new module and one test file under `tracknet/motion/`; the root-owned study builder is its first caller. No production scene-wire change or controller reset is included.

## Source audit

`s0/v25/source/src/wuji_mjlab/supermimic/future.py` defines offsets `(0, 1, 4, 16, 40)` from the next target. It also exposes validity flags and clamps out-of-range rows. Extending a clip after its previous end can therefore change an observation even when the repeated endpoint poses match. The guard requires both references to contain the entire horizon.

`s0/deployment/v25.Engine.set_reference()` allocates a new ring and calls `reset()`, clearing action and observation histories. It must not be used for a continuation presented as the same rollout.

`Engine.observe()` is also stateful: it increments the step counter and updates observation history. Stage feedback should read the existing measured state/recorder, not call this function a second time merely for diagnostics.

The existing `MotionReferenceRing.push()` appends without resetting policy history. It recomputes the old final row's wrist velocity/unwrap context. A future online implementation should preload a measured settling/hold segment, append while the cursor still has its complete protected future available, and never call `reset_history`/`set_reference` at a skill boundary. Keep a context row beyond the protected horizon when relying on append-time conversion. The current Engine allocates capacity equal to the initial frame count, so direct append also needs an explicitly reserved capacity or the existing worker `ref_open` path.

`handson_bridge/skill_server.py::_write_rows()` preserves the session but overwrites from cursor+1 and fills the tail with endpoint holds. `_ensure_lookahead()` creates available rows; it does not protect rows already seen by S0. Therefore splitting an unchanged-looking task into `execute` calls can change the acquisition context. There is no truthful online equivalence claim until this path is changed and tested. Do not patch it during the current native experiment.

The native GT bench has a read-only recorder attached to `metrics_manager.compute`, but no public stage-decision callback. Adding a callback that rewrites references would change the intervention and require new provenance and same-session continuation tests. For this iteration, label the measured gate as offline qualification, not a live abort or correction.

## Controlled comparison

Compare complete references with shared entry motion, settling window and protected future. Entry configuration, motion profile and duration remain distinct factors. Include no-turn controls at the same entry configurations, then test promising turn candidates with explicit initial-state perturbations. The existing `GT.run_manifest(..., protocol='spread')` supports a manifest `spread_table`; its first entry must be `{}`. Legal fields are `toward_palm_mm`, `sideways_mm`, `yaw_deg`, `raised_mm`, and `support_solref_s`. The entire pickup prefix runs in every world. The table repeats modulo its length if `runs` exceeds the number of entries, so document the table and count exactly.

Report native tracking, observed acquisition, delivered palm-relative turn and precision separately. A failed entry gate means the candidate is not admitted for useful turning even if native tracking passes. A successful isolated turn remains short of hammering both nails. No F training or calibration is justified by this small development study.

## Completed checks

Twelve focused tests pass, including the row+41 boundary, full-history protection, changed optional channels, missing future horizon, nonfinite values, varying suffix lengths, and absence of mutation. An AST check confirms the selected source's offsets are exactly `(0,1,4,16,40)`.

Fourteen comparisons cover the prior pickup and held-turn reference studies. As expected, preserving the source only through row112 does not preserve the complete future context of physical row72: the next-target+40 horizon includes row113. The held-turn study shares context with its hold control at state212, but its turn is already visible at state252. These are input-context findings, not reinterpretations of its native successes.

All13 new `t01_handoff_apply_20261215` references preserve the complete protected context of their entry-family hold control. Initial public object/palm/finger/contact states also match exactly between corresponding copies. The actual trajectories still differ during the protected prefix. For entry112, compared with matching hold-copy indices, maximum object separation is1.30–2.10mm, maximum attitude difference3.88–5.38°, and maximum joint difference0.121–0.179rad. Within the three hold copies the corresponding maxima are1.87mm,4.49° and0.151rad. This supports reporting numerical variability rather than promising deterministic prefix preservation. No mechanism for the residual differences was isolated here.

Receipts: `replay.json` and `new_replay.json`; scripts retain the exact input/code hashes. No simulator or policy was launched by this audit.

## Disclosure

An initial overly broad filename/text search returned one generic `s2/dexharness/scoring/verdict.py` reference-sanity snippet. No task criteria, task JSON, private judge output, record `m_*`/`hook_*` channels or `scene_hook` metadata were consumed. Subsequent reads were narrowed to explicit public controller, reference and native bench source files. This scope slip is reported to the coordinator for the same-turn failure log.
