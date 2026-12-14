> Report display derivative of the [exact installed draft 0.3 source](s0_overnight_assets/link64_20261214/harness_plan_03/S0_AGENT_HARNESS_PLAN.source.txt), installed at 2026-12-14 19:48:44.924483 UTC. Only Markdown link targets are adapted below; repository paths in inline code retain their source meaning. The pending-native press text is a pre-run snapshot. See the [completed press evidence](s0_overnight.html#press-stay-recorded) and [closed t28 loop](s0_overnight.html#t28-loop-closed) for current measurements. [Installation receipt](s0_overnight_assets/link64_20261214/harness_plan_03/installation_receipt.json) · [Archived draft 0.2](s0_harness_plan_draft_0.2.md) · [Archived draft 0.1](s0_harness_plan.html).

# S0 agent harness implementation plan — draft 0.3

Status snapshot: 2026-12-14. This section is the current plan; [draft 0.2](s0_harness_plan_draft_0.2.md) is archived byte-for-byte, and draft 0.1 below is retained as history. Live status and changing totals belong in `../STATUS` and the canonical inspection page, https://cunxid.github.io/wuji-s2-s0-report/index.html. The latest checkpoint stays frozen; production V21 training recipes are unchanged.

## What the checkpoint change required, and what happened

**Yes: current-policy probing and F training had to be redone. E itself is C × I × F, a ranking heuristic, not a separately trained model.** C and I need current geometry, observations and runtime checks rather than neural retraining. Reusing an old reference is useful; treating its old outcome as a new-policy label is not.

The selected Link64 V25 checkpoint is the sole active S0 weight file. The current qualified base runtime is `r16_link64_coverplan`, with the trained covered hand and matched stepping. Numerical/deployment parity and reference videos passed. A full task certificate remains a separate requirement.

Fresh predictor development and qualification were completed. The new m9 predictor **failed** its predeclared qualification: AUROC 0.356 against a 0.85 gate, with other acceptance/calibration gates also failing. It is not promoted. F remains explicitly unknown, and eligible candidates need measured rehearsal. The 165 qualification references and their family allocations are spent evidence; do not refit, recalibrate, reseed or select a replacement on those outcomes.

**Skills without S0 are a separate development track.** Current-runtime tests proved an unbound backend with zero S0 use, empty-hand motion and a measured push. Nominal slide, press and grasp/place trials already ran; backend validity did not establish their physical effects. Loaded retention, carrying, supported placement and pressing remain unqualified. See `../gap/link64_scripted_qualification/README.md`; do not advertise those skills from a normal process exit or a torque-guard counter.

## Immediate work, in order

1. **Use the completed observation repair.** Fresh explicit32 LOOK preparation now uses normal launch settings, initial poses from the same run's approved public snapshots, body-local meshes, public joints, and immutable observation/world receipts. Old LOOKs remain historical and unvalidated for current search/execution. The [t26 projection](s0_overnight_assets/link64_20261214/t26_current_observation_projection/public_readout.json) completed same-run geometry/joints preparation; the [t28 source seal](s0_overnight_assets/link64_20261214/t28_current_source_seal/public_readout.json) qualified the normal dry-world source. Its planner refusal is preserved: source qualification is not proof that a trajectory is executable or that analytic clearance matches physical contact.
2. **Complete real-service perception validation.** The shared depth/ownership fallback passed 17 focused regressions with checked source imports and runtime guards ([17-test receipt](s0_overnight_assets/link64_20261214/depth_recovery_owner_regressions_v2/RESULT.json)). It remains staged. Captured-observation replay with the real segmentation service is still pending; qualify a new immutable derivative before using the change. Do not add a task-specific mask or planner hint.
3. **Continue bounded task breadth with fresh blind planners.** t26/t28 current-source preparation has replaced the stale-observation prerequisite. Use the standard once-only runner, measured rehearsals and independent verification. The [t28 p6 public receipt](s0_overnight_assets/link64_20261214/t28_p6/public_readout.json) found no executable candidate and ran neither rehearsal nor scene; this is not an S0 tracking failure or proof of impossibility. F remained unknown. Previously exhausted loops remain closed; see the board for the current loop and totals. A bench tracking result, runner-solid flag or judge word alone cannot establish an independently certified task.
4. **Develop no-S0 skills from measured failures.** Keep the matched unbound runtime and explicit policy counters. The [press-stay source-test receipt](s0_overnight_assets/link64_20261214/scripted_press_stay_source/public_readout.json) passed, but its native 0.5-second press-and-stay diagnostic remains pending. Its checked row boundary and observation-only status do not qualify physical pressing; any later contact projection must use the mapped dwell and retain sampled-contact limits. Diagnose retention before carry/place composition, and keep public mechanism effect distinct from contact or a guard stop. Reuse existing guarded skills and public feedback; do not repeat already-run nominal controls as unfinished work.
5. **Revisit F only with a new justified protocol and unused qualification evidence.** The direct-measurement agent loop can continue while F is unknown. Collect informative phase outcomes and bench-to-scene disagreement; avoid another bulk training run without a reason the new features/data should address the measured failure.

## Evidence and stop rules

Keep code validation, rehearsal tracking, scene effect and task certification distinct on the board. Preserve failures and actual-controller videos alongside intended-motion illustrations. The t27 p7 actual-controller replay is complete in the canonical report; its audited outcome remains FAIL. Replay completion is evidence presentation, not a new scene execution or task certificate. Geometry-observer moving-unbound checks passed, but bound integration and six analytic distance discrepancies remain unresolved; that observer is not active.

Only the report repository may be committed/pushed. Main workspace changes, benchmark data and training data stay local. Frozen releases remain untouched; replacements need new identities. Use one heavy job under the chain lock, the existing RAM/GPU reserves, bounded task loops, and fresh planners without scoring access. Never alter the benchmark or admission thresholds to turn a controller failure into success.

## Archived draft 0.1 — before overnight implementation

The following records the original design and then-current r15/d6 state. Its pending-work statements and final no-execution note are historical, superseded by the execution state above.

The owner accepted the architecture review and asked for a concrete plan, a verification of what must be reprobed/retrained after the S0 checkpoint replacement, and an explicit development track for skills without S0.

## Decisions and scope

Keep the released Link64 policy frozen, its native observation/action code, covered hand and matched stepping. Keep mocap references, real object geometry, arm planning, public observations, evidence recording and independent verification. Improve the existing harness incrementally. Do not change benchmark objectives to accommodate a controller failure.

The target agent loop is: observe → propose coordinated wrist/object motion or choose a scripted skill → check → measure when uncertain → execute a meaningful stage → inspect and revise. Low-level control continues at its native rate. An agent stage boundary must preserve state and reference continuity; it must not teleport an object, reset a grasp, or silently restart S0.

This plan concerns the harness and its feasibility predictor. It does not propose retraining S0 or changing the production V21 training recipes. The earlier overnight queue remains stopped.

## What must be redone for E

E is currently a product, C × I × F. It is a ranking heuristic, not one independently trained model or a calibrated probability of task completion.

| Component | Current implementation | Work after the checkpoint change |
|---|---|---|
| C: clearance/admission | Deterministic planner and scene geometry | Revalidate with the current release, covered hand, geometry, contact policy and fresh scene observations. Refresh incompatible caches; no neural retraining. |
| I: arm feasibility | Deterministic inverse kinematics and joint-limit/speed/conditioning margins | Revalidate on the actual arm model and new wrist paths; measure dynamic tracking under current stepping/servos. No neural retraining. |
| F: S0 tracking | Learned ensemble; current d6 labels describe retired S0 SHA 039315c2… | Collect new Link64 outcomes and train/calibrate a new F generation. Old labels are not current-policy ground truth. |
| E: combined ordering | Product of the above; action/through cases substitute P_hold | Evaluate the complete ranking on fresh candidates and scene trials. Do not infer task efficacy or maintained grasp from E alone. |
| Capability cards | Measured grasp, speed, turn, release and posture recipes | Reprobe each card before advertising it as current. New hand geometry/physics also require requalification of scripted skills. |

Current policy: `s0/checkpoints/s0_link64_v25/model_39999.pt`, SHA256 `cb14ed966d6046d2d2a6deeaaf3c914dbf3560147d6e2d6eb8fa5dd9a8856b8e`, scene release `r15_link64`.

Reuse the meshes, reference trajectories, probe generators, recorder, model architecture and training code where suitable. Historical trajectories can be replayed to obtain new labels. Preserve old outcomes and model generations under their original identities. Do not delete the useful dataset or silently relabel it.

## Verified prerequisites and gaps

- The active d6 model card identifies the retired checkpoint. `search/tn.py` still uses its F in candidate ranking; `runner/steps.py:571–581` requires a model, so merely switching F off is not a complete fix.
- `model/assemble_v2.py:68` admits finished object-mode ground-truth runs and records their checkpoint hash; that admission condition does not require the selected checkpoint hash. `tn_data.Store` collects metadata, while `tn_train.py:312,327` publishes only the first shard's metadata. Add explicit identity checks before collecting a new training cohort. This is a code-path finding, not a claim that a mixed-policy model has already been trained.
- `api.py` contains `grasp_scripted`, `push`, `slide`, `guarded_press`, `stroke`, `set_down`, `release_in_place`, `hold`, `wrist_reorient`, and `orbit`, with reusable arm planning and verification. `grasp_scripted` explicitly does not bind S0. Tool-use skills can depend on the existing grasp and must be qualified for that grasp backend.
- The historical `baseline_free/profile.json` forbids the capability-layer skills, not just S0. It selects `r14` and `S0_PHYSICS=train`. Preserve it as a historical minimal-interface baseline; add a separately named, matched current-runtime comparison for a capable no-S0 agent.
- Tracknet's plan-only push/press route is not a reliable synonym for no S0: the executor can obtain push/press postures from S0 and run press bench jobs. Backend identity must be explicit.
- `firm` can use a captured joint posture without a bound policy, or modify S0 targets when a policy is bound. A hand-mode string alone cannot prove that an episode ran without S0. The current bridge evaluates S0 on every tick once bound, even when another hand command supplies the final targets.
- Existing scripted-skill unit suite: **25 passed in 1.42 seconds**, with `CAP_RUN_COSIM=0`. These use fake planning/feedback and establish software contracts, not physical skill performance.

## Milestone 0 — Make identity and unknown capability explicit

Deliver a common experiment identity: controller/backend, checkpoint where applicable, source/release digest, hand geometry, stepping/contact settings, object asset, observation source, reference hash, command mode and measurement protocol.

Mark the retired predictor and capability cards as historical in the active interface. Permit deterministic screening plus an explicit `unvalidated` F state that routes eligible candidates to actual measurement. It must not become F=0 (automatic failure) or F=1 (invented confidence). Existing collision, kinematic and evidence gates remain enforced.

Enforce selected identity at dataset import, store/training entry and model promotion. Use a separate Link64 data cohort. Fail clearly on mixed checkpoint/mode/physics/protocol metadata rather than copying the first shard's description.

Reach: `search/tn.py`, `runner/steps.py`, `runner/hooks.py`, `runner/lib.py`, `runner/audit.py`, `runner/feedback.py`, planner/verifier briefs; `model/assemble_v2.py`, `tn_data.py`, `tn_train.py`, `promote.py`, and their callers/caches.

Acceptance: mismatched identity cannot be promoted or presented as current; an unvalidated candidate can reach a labelled rehearsal without weakening C/I or support gates; existing valid bundles retain reproducible rows. Add focused fixtures for mixed shards, missing identity and unknown-F admission.

## Milestone 1 — Qualify both execution backends on the current scene runtime

S0 path: extend existing numerical/idle checks to a bound current-runtime scene control, comparing measured state, reference timing, action decoding, cover geometry and recorder output. Keep scene results distinct from the already completed floating-hand reference videos.

No-S0 path: reuse existing scripted posture, guarded motion and verification code. Start with reach/retreat, open/hold/release, push/slide and guarded press; then qualify scripted grasp + lift/carry and supported placement. Add held-tool operations only after their grasp is measured. New scripts should use the same hand, arm, scene, physics and observation access as the S0 path.

A no-S0 qualification episode must start unbound and show zero policy builds/binds/inference calls and no policy references. Preserve guards and object/scene checks. A mixed episode must label which controller supplies each phase; disabling S0 output is not the same claim as never running S0.

Reach: `s0/deployment/v25.py`, `handson_bridge/{cosim.py,skill_server.py}`, capability `api.py`, `contracts.py`, `agent/card.py`, registry/tool exposure, `adapters/cosim.py`, and a new versioned no-S0 experiment profile built from existing baseline plumbing. Preserve frozen releases; qualify a new snapshot when needed.

Acceptance: actual recorded S0 and unbound-scripted controls use matched settings; no-S0 proof includes runtime counters, not just mocked tests; failures and unknown visibility are reported correctly. Each skill returns preconditions, expected effect, measured result and failure reason.

## Milestone 2 — Generalize paired wrist/object references

Reuse the existing dense pose arrays and mocap grasp retrieval. Represent synchronized wrist and object poses, phase boundaries, contact intent and timing throughout the motion. Allow the object-to-palm transform to change during reorientation, rather than restricting all change to a still-wrist exception.

Support engagement-point/pivot constraints and axial feed for threaded tools. Keep object-only as the initial S0 scene mode; trusted mocap finger references may motivate a separately qualified Full-mode extension later. Preserve the native future-reference horizon, quaternion/frame conventions and action history when replacing a future segment. Do not ask the LLM to invent finger-joint trajectories.

Reach: `runner/S2_TASK.md`, `runner/S2_PLAN.md`, `search/tn.py`, `gen/offline_build.py`, `motion/scene_turn.py`, bundle validation/audit, reference writer and scene executor. Extract shared builders as ordinary imports when touched; verify old supported trajectories remain identical.

Acceptance: wrist and object keypoints, timing and transforms survive densification; reference transitions are continuous; unchanged old plans reproduce their rows; paired motion passes deterministic checks before native measurement. A valid reference is not yet an executable skill.

## Milestone 3 — Collect a small, informative Link64 probe cohort

Freeze an initial manifest before collecting results. Cover a cube control, the actual hammer, screwdriver/rod-like handles, and one less regular held object. A sphere is an explicit capability test, not an assumed positive control. Select actual library assets and references through public geometry and permitted mocap sources.

Measure phases separately and then compose them:

1. Acquisition: approach, contact, lift and settled hold.
2. Reorientation: axis and sign, requested angle, speed, initial grip and relative translation.
3. Coordinated motion: moving wrist while the object changes pose within the grasp.
4. Release: supported placement, last contact, withdrawal and final stability.
5. Tool work: engagement, load/contact and the resulting public scene motion.

Use one nominal control plus declared pose/support perturbations through the existing `spread` machinery. Report full-window retention, palm-relative rotation, wrist/object tracking, collisions/penetration, actual task-relevant effect and runtime. A failed candidate or exhausted search does not prove impossibility.

Keep nominal tracking labels separate from robustness/scene labels. The existing assembler deliberately excludes perturbed copies; changing that requires an explicit target distribution or initial-condition features. Do not pool their outcomes under an unexplained nominal trajectory label.

Collect in bounded batches; inspect a batch before scheduling the next. Retain failures and all attempted configurations. Native runs use the absolute chain lock, one heavy job, at least 14 GiB available RAM and 4 GiB GPU reserve. The default five copies alone do not count as five distinct robustness conditions.

Acceptance: phase labels are reproducible from allowed record channels, acquisition is not confused with initialized-grasp tests, and the cohort has both successes and informative failures. Every advertised skill has an explicit tested domain.

## Milestone 4 — Train and qualify a new F generation

Reuse the existing predictor architecture first. Train on fresh Link64 labels; keep endpoint tracking, hold and rotation delivery meanings explicit. Add new outputs only when required by measured failure cases. S0's own weights stay frozen.

Split by object mesh and source recording/sweep family before sampling variants so related trajectories cannot leak across train/calibration/test. Keep a final untouched qualification set. Retain relevant existing promotion metrics, but predeclare their application to the new cohort before evaluation; do not tune thresholds on the qualification results.

Report calibration, false acceptance/rejection, top-1/top-k measured tracking, coverage of unknown cases and performance by motion family. Compare against simple geometric/ranking baselines and the historical F on the same fresh candidate set. Measure bench-to-scene disagreement separately. Success on held rotation is not proof that a tool performs its job under load.

Acceptance: correct runtime identity, no split leakage, completed predeclared evaluation and demonstrated useful candidate selection. Until those gates pass, keep new F advisory/unknown outside its measured domain and continue direct rehearsals. Do not blindly rerun the old bulk training/promote command on `data/v2`.

## Milestone 5 — Agent execution and skill composition

Expose a compact interface built on the existing observation, motion builder, checker, rehearsal, execution and feedback operations. The agent may choose a qualified scripted skill for an empty-hand press and S0 for held reorientation. Shared guards, perception and evidence rules apply to both.

Use t01 as the first continuous scene demonstration: acquire the real hammer → verify retention → turn it within the grasp → verify the relative pose → strike → inspect the nail's public motion → release. The planning agent remains blind to scoring. Keep one continuous record, phase views and a final actual-controller video; separate diagnostic initialization from a complete solution.

Acceptance: real transitions between phases and controllers, fresh permitted observations, honest unknown outcomes, no hidden reset, no task-specific correctness patch, independent verification of any task-pass claim. General utilities must also pass their regression/probe cohort.

## Milestone 6 — Compare and expand

Compare three clearly named configurations on identical task versions, runtime, observations, budgets and episode initialization:

- Generic interface without S0: preserve the historical baseline definition; a new matched-runtime profile is a new cohort.
- Qualified scripted skills without S0: tests the value of a reusable no-S0 library.
- Qualified scripted skills plus S0: tests the added value of learned in-hand control.

Keep redesigned in-hand requirements unchanged. No-S0 may fail tasks requiring maintained-grasp reorientation; this does not make the library useless for approach, pressing, placement or recovery. Report complete-task success separately from subskill coverage, robustness, latency and failure category. Maintain matched skill availability when comparing the second and third configurations.

Promote only measured skills, with controller/runtime identity, initial-state range, object/grasp, parameters, evidence and failure modes. Expand to other chores only after the first continuous solution and matched controls are understood.

## Order, deliverables and limits

Order: identity/unknown handling first; qualify S0 and no-S0 paths; generalize references and collect the targeted cohort; train F once labels are suitable; integrate staged execution and compare. The no-S0 skill work does not need to wait for F training. A direct-measurement agent loop can be developed while F remains advisory.

Deliverables: this versioned plan; identity-safe admission/data handling; one matched execution interface; a qualified initial scripted-skill set; a versioned probe manifest and records; a new predictor with honest validation; one continuous task demonstration; and an inspection board separating proposed, tested, physical and task-verified states.

Verification for this draft: source tracing plus `PYTHONDONTWRITEBYTECODE=1 CAP_RUN_COSIM=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 pixi run python -m pytest -q -p no:cacheprovider s2/dexharness/cap/tests/test_scripted_skills.py` → 25 passed in 1.42 s. No new policy rollout, scene run, predictor training or benchmark change was performed. Physical no-S0 skill performance under r15_link64 remains unverified.
