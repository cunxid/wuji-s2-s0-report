# Latest update · 2026-12-14T08:19:29.067605+00:00

m8 completed one five-seed fit and remains sealed, inactive and unqualified. Its map range permits rejection scores, but calibration diagnostics remain weak (AUROC 0.64; rejection accuracy 33.3% over six decisions). No independent qualification was run.

B07 completed once: 57/58 nominal tracking references passed. The 307-reference development set is fully accounted for; all 165 qualification references remain untouched. Delivery/contact metrics are separate from labels; no new task certificate is claimed. The long-cylinder ±90° requests delivered 86.8–93.9° at the endpoint; ±120° delivered 118.7–123.8°. The batch adds no pickup failures.

t06 p13: The fresh planner returned NO_PLAN because the shared paired-turn interface allowed at most 480 degrees, while the public objective asks for 1,080 degrees and 3 mm axial feed. Standard p13 completed once; audit passed, with no search, S0 rehearsal or task-scene execution. This is a representation refusal, not evidence that S0 cannot perform the task. A general multi-turn fix is being validated.

No-S0 grasp observation: 554 ticks, zero S0 work. The original location was visible, but current hand visibility was zero; held remains unknown. No hold or set-down ran.

Current no-S0 observation recovery: the corrected strict rise (435 ticks) still hid the target; clear_view (489 ticks) recovered one fresh object. Original slide effect remains unknown, zero S0 work, no new verified contact skill. [Three-attempt readout](s0_overnight_assets/link64_20261214/scripted_recovery/SUMMARY.md) · [Camera observations](s0_overnight_assets/link64_20261214/scripted_recovery/observations.png).

[Open p15’s four-stage 3D page and full recorded S0 video](daily50_run/t01_hammer_nail_p15/index.html). Candidate1/copy0; all15metrics retained. Actual hammer mesh and21covers. Failed rehearsal; no task-scene video.

Current update 2026-12-14T07:57:55.496862+00:00

The standard p16 pass completed once on task version 8 with frozen Link64/r16. A fresh planner tried four 22.5° turn increments. Candidates 1 and 2 acquired the hammer and entered the turn in all ten nominal copies, then lost orientation tracking during the declared turn window, rows 441–941. Their first-loss rows were 542–598 and 547–655. Candidate 3 lost position at row 155 before acquisition. All 15 copies failed the maintained-contact turn; no scene execution or certified task success. Audit passed. These are same-seed nominal copies, not independent robustness trials. Three current-checkpoint t01 attempts are now retained; the calendar cube pickup preflight was blocked; the screwdriver preflight is now running.

[Detailed p16 page](search_harness/t01_hammer_nail_p16.html) · [Public measurements](s0_overnight_assets/link64_20261214/t01_p16_public_readout.json).

# Overnight S0 harness work

Updated 2026-12-14T07:33:53.080109+00:00. **Active: r16 is installed and fresh nominal no-S0 controls passed; F remains unvalidated.** S0 and benchmark requirements remain unchanged. [Previous report snapshot](s0_overnight_assets/link64_20261214/history/s0_overnight_20261214T065515.html).

## Current runtime: r16 activated

**`r16_link64_coverplan` is active; S0 remains frozen. F is still unknown.** Offline clearance C and the scene planner now use the same immutable hand model with **21 training cover geometries**. The release has 443 pinned files and 97 mesh files. Current runtime identity: `92910591758e7a057a7143a354772c87b0f0893e6c2c66a691338f9db38fd6cb`.

**E = C × I × F:** C screens collision clearance, I screens arm and trajectory feasibility, and F estimates S0 reference-tracking feasibility. The corrected geometry and C/I integration have been revalidated by software checks; every proposed motion still needs its own geometry, reach, limits, timing, support, contact and real-rehearsal checks. This does not turn unknown F into a pass. **Current-identity F probing, fitting and calibration have completed. The sealed m7 candidate cannot satisfy the unchanged rejection-decision gate, even before qualification.** It stays unqualified and inactive, so active F remains unknown; all 165 holdouts are preserved unmeasured. No counted Daily50 success is claimed.

The earlier bare-model coverage gap of **7.994 mm** was a **zero-step point witness**, not a rollout collision bound or a safety margin. The planner now receives the covered model itself; that witness cannot certify any new trajectory.

| Current r16 check | Result | Scope |
|---|---|---|
| Covered geometry / planner integration | **8 passed** | Installed CPU checks; 4.33 s |
| Release transition, model, perception, resume and resource checks | **90 passed + 52 subtests** | Installed CPU checks; 6.76 s |
| Native no-S0 controls | **Two nominal episodes completed** | Empty hand and one cube push; measurements below |
| B05 native probes | **15 executed; 12/15 full-reference tracking checks passed** | Continuous readout complete; all 15 excluded from F qualification |
| New F and counted Daily50 results | **m7 fit sealed; mathematical prequalification failure** | No promotion; 165 holdouts unmeasured; active F unknown; no counted task success |

[Activation receipt](s0_overnight_assets/link64_20261214/r16_activation.json) · [Current evidence and identities](s0_overnight.json). The activation receipt is preserved as written; its native-controls-pending field describes activation time, before the two controls below completed.

## Fresh blind planning and executor maintenance

The standard p15 pass completed once on task version 8 with frozen Link64/r16. All three candidates passed clearance and arm screening. Candidates 1 and 2 acquired the hammer and entered the 90° turn in all ten nominal copies, with 102.54–104.83 mm lift; they first lost orientation tracking during the turn (rows 533–572 and 544–609, within window 441–841). Candidate 3 lost position at row 155 before acquisition. No candidate delivered the maintained-contact turn: 0/15 reached the end or held through release. The runner refused scene execution; audit passed. These are three sets of five same-seed copies, not independent robustness trials. This establishes failure of these references, not task impossibility.

[Detailed p15 page](search_harness/t01_hammer_nail_p15.html) · [All candidates and source hashes](s0_overnight_assets/link64_20261214/t01_p15_public_readout.json). P16 has completed; p15 recorded playback is linked above.

Previous p14: The standard p14 pass on version 8 completed once under Link64/r16: one candidate passed clearance and arm screening, then all five nominal S0 copies lost position tracking at row 151, before the first strike or turn. No finger-object contact was detected on rows 1–151. Wrist error stayed below 0.916 mm / 0.226°, while the object remained within 0.436 mm of its initial position. The runner refused scene execution; audit passed and no task success is claimed. These are same-seed copies, not five independent robustness trials. The evidence identifies missing acquisition for this reference; its cause is unresolved.

[Detailed p14 page](search_harness/t01_hammer_nail_p14.html) · [Public native readout and hashes](s0_overnight_assets/link64_20261214/t01_p14_public_readout.json). The four-stage view and recorded controller video are being prepared; no task-scene video exists.

A separate antipodal-rotation fix changed two mutable executor program files and added regression coverage; **15 tests passed**. The frozen r16 release, physics/native payload and sealed m7 model are unchanged. [Installed executor-fix receipt](s0_overnight_assets/link64_20261214/r16_executor_antipodal_installed.json).

## Current pickup infrastructure check

The implicit historical r11 fallback in the pickup selector is fixed; **13 focused tests plus 12 subtests passed**. The fresh r16 t01 pickup diagnostic now finds two clear, reachable candidates from two recordings across all four existing forms. Its status remains **UNVALIDATED**: actual S0 hold is unknown and requires a real rehearsal. No native rollout or task success is claimed by this check. Earlier unknown artifacts remain archived unchanged.

[Public infrastructure summary](s0_overnight_assets/link64_20261214/r16_pickup_summary.json) · [Installed diagnostic receipt](s0_overnight_assets/link64_20261214/r16_pickup_receipt.json)

## Fresh r16 no-S0 controls

Both episodes loaded the frozen `r16_link64_coverplan` modules and covered robot model (`ab16a255f6cd69b68b2d34674b19f0a921a2bd39ce47254ce2c03362f6a6221f`). They used **4 × 5 ms training stepping**, table contact, and all **21 covers**. The policy engine and binding were absent; builds, binds, inference calls, reference writes/rows and policy-driven ticks were all **zero**. This qualifies the recorded nominal scripted controls separately from S0 and F.

| Episode | Measured result | Limit |
|---|---|---|
| `r16_empty_hand_01` | **166 ticks / 3.32 s**; all four stages completed; 3 cm retreat error **0.133 mm**, return error **0.112 mm** | Empty-hand opening/posture only; no loaded hold or release/landing claim |
| `r16_push_pa04_01` | **395 ticks / 7.90 s**; 30 mm commanded stroke; **15.633 mm API progress**, above the 10 mm verification threshold; no torque-guard stop | One nominal cube push; no general reliability or force envelope |

The push's separate perceived target translation was **14.571 mm**, with reported components **[14.1, 3.5, −0.6] mm**. This is a different measurement from the API progress above. These episodes do not qualify slide, press, scripted grasp, loaded carry or supported placement, and do not establish an S0 in-hand turn or a task success.

[Fresh empty-hand receipt](s0_overnight_assets/link64_20261214/r16_empty_hand_01.json) · [Fresh push receipt](s0_overnight_assets/link64_20261214/r16_push_pa04_01.json). The replay below remains the earlier r15 recording; no r16 replay is claimed.

## Current r16 contact controls

Three further no-S0 controls completed once: slide 403 ticks, press 151, grasp 310. All 864 ticks used the immutable covered runtime with zero policy work. None added a verified contact skill. Slide verification was occluded; the press registered zero guard touches and no verified change; the grasp had load but insufficient visibility to verify that the target was held. The gate withheld holding and set-down. The earlier empty-hand and cube-push results remain separate.

[Exact outcomes and provenance](s0_overnight_assets/link64_20261214/r16_contact_controls.json) · [Readout and limits](s0_overnight_assets/link64_20261214/r16_contact_controls.md).

## B06: development evidence and frozen F split

**249 current-r16 development references have been measured and imported: 174 training-role references plus 75 calibration references.** The reviewed matrix is **`core_plus_reserve`**. Its labels measure nominal whole-reference tracking to the end, not successful delivery of an intended turn or a completed task.

| Frozen role | References / source groups | Current native evidence |
|---|---|---|
| Fit | 116 / 4 | 67 passes, 49 failures; no unknown labels |
| Early stopping | 58 / 2 | 32 passes, 26 failures; no unknown labels |
| Calibration | 75 / 3 | 52 passes, 23 failures; no unknown labels |
| Untouched qualification | 165 / 5 | No outcomes or imports; remains untouched |

The **414-reference split is frozen**, SHA256 `adc38ca20bb71e006ec1e6ac97f5e03eca38953583a0c60445424054bc6f32f2`. Selection used only training-role outcomes. The core fit-turn negatives numbered 13, below the predeclared floor of 16, so the entire 24-reference training reserve was measured and retained. Calibration was measured only after this matrix and exact split were frozen; its outcomes cannot change selection.

The import validation confirms exact frozen development coverage, with no unknown or skipped shards and **zero qualification references imported**. These native-label counts do not establish calibrated prediction, delivered-turn qualification or task success. **The later sealed m7 fit cannot meet the unchanged rejection gate; it is unqualified and inactive, and qualification remains unmeasured.** The source records retain their earlier at-selection, pre-fit or import-time status.

[Training-role public readout](s0_overnight_assets/link64_20261214/b06_train_public_readout.json) · [Calibration public readout](s0_overnight_assets/link64_20261214/b06_calibration_public_readout.json) · [Exact development import validation](s0_overnight_assets/link64_20261214/b06_development_import.json) · [Train-only selection decision](s0_overnight_assets/link64_20261214/b06_train_only_decision.json) · [Selected matrix](s0_overnight_assets/link64_20261214/b06_selection.json) · [Successful freeze receipt](s0_overnight_assets/link64_20261214/b06_freeze_receipt.json) · [Frozen 414-reference declaration](s0_overnight_assets/link64_20261214/b06_frozen_split.json)

### m7 cannot meet the existing rejection gate

**The five-member m7 F candidate is trained and sealed, but fails a mathematical prequalification check. It remains exploratory, unqualified and inactive; active F remains unknown.** One declared fit completed in 125.89 seconds using the 249 development references, with no extra fit or reseed. Candidate model SHA256: `00edbcee923579604b225b4082d10f8ffe325fc3efe61701288a4bd62c4e186e`.

The five sealed endpoint-map minima imply **every finite ensemble F ≥ 107/280 = 0.382142857**. The unchanged “will fail” rule requires **F < 0.3**. Therefore m7 can produce at most **zero rejection decisions**, while the existing gate requires **at least 20**. This obstruction holds independently of holdout labels; the bound remains above 0.3 after the checked numerical margin, and NaN does not satisfy the strict comparison.

**All 165 qualification references remain unmeasured.** No qualification score or claim was created, no model inference or native run was needed for this proof, and no thresholds, maps or weights changed. The original candidate seal and fit readout retain their dated, earlier “await qualification” status. This mathematical rejection is not an observed holdout result or a task failure.

The fitted calibration set had AUROC **0.653**, correct “will track” decisions **81.5% over 27 decisions**, **zero “will fail” decisions**, top-1 **66.7% across three groups**, ECE **0.061**, and maximum bin gap **0.105**. These remain **in-sample diagnostics of the fitted calibration maps**, not untouched qualification or evidence of useful turn prediction.

[Exact prequalification bound](s0_overnight_assets/link64_20261214/b06_m7_prequalification_bound.json) · [Proof explanation and limits](s0_overnight_assets/link64_20261214/b06_m7_PREQUALIFICATION_BOUND.md) · [Original sealed candidate receipt](s0_overnight_assets/link64_20261214/b06_m7_candidate_seal.json) · [Original sealed fit readout](s0_overnight_assets/link64_20261214/b06_m7_SEALED_READOUT.md)

## B05: continuous acquisition and turn readout

**The fresh r16 B05 batch completed 12/15 whole-reference tracking checks.** All 15 references started from the ground and reached their intended pre-turn anchor before any sticky tracking loss. Acquisition, turn and terminal hold stayed in one continuous native run, with no held-state reset or controller restart at the turn. Every intended anchor and all 150 rows of motion plus final hold were observed.

The three failures remain visible: cube still −30° first failed during commanded motion (row 243); screw hold and screw still +30° failed in the final hold (rows 378 and 408). The cube's eventual +112.44° reading occurred after loss, with contact on only 65/150 motion-plus-hold rows; it is not a successful positive turn. Both failed screw cases retained detected contact, with final full relative orientation errors of 49.34° and 52.17°. Contact alone did not prevent drift. Screw still −30° passed the native rule but ended at only −10.87°, with 41.93° full relative orientation error.

These hammer records were selected before rendering to include a hold control and both turn signs. Each is one nominal observation of the actual hammer mesh:

| Hammer reference | Native full-reference check | Signed turn at motion end / final hold | Final full relative orientation error | Motion + hold contact |
|---|---|---|---|---|
| Hold (target 0°) | Passed | −4.69° / −4.35° drift | 10.00° | 150/150 observed rows |
| Still wrist +30° | Passed | +30.43° / +32.26° | 2.65° | 150/150 observed rows |
| Ratchet wrist −30° | Passed | −31.32° / −33.16° | 5.81° | 150/150 observed rows |

### Current r16: commanded reference versus measured motion

Three preselected hammerL bench diagnostic records show a hold control and both turn signs. The t01 task uses hammerS; these clips do not demonstrate a task-scene solution. Each comparison includes **all 484 rows** from initial acquisition through final hold: 50 fps, 9.68 s of encoded video, with native row timestamps from 0 to 9.66 s. The left panel shows the declared object/wrist reference; the right shows measured native object, palm and finger poses. Both use the actual hammer mesh, the selected source covered-hand XML with all 21 training covers, and one shared camera.

These are kinematic replays of existing B05 records, with **zero new physics steps**. The source floating-hand XML is recorded separately from the immutable full-scene r16 robot XML. Reference fingers are a recorded visualization guide, not an object-mode S0 input. Row 0 has observed poses but no scored tracking/contact metrics; captions begin those metrics at row 1.

#### Hold control

<video controls preload="metadata" playsinline poster="s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_hold.jpg" aria-label="Actual hammer Hold control: reference and measured native pose comparison"><source src="s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_hold.mp4" type="video/mp4">Download the comparison using the link below.</video>

[Download MP4](s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_hold.mp4) · [Four-phase contact sheet](s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_hold.contact.png) · [Time-stamped paired poses and public metrics](s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_hold.npz)

#### Still wrist +30 degrees

<video controls preload="metadata" playsinline poster="s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_still_plus30.jpg" aria-label="Actual hammer Still wrist +30 degrees: reference and measured native pose comparison"><source src="s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_still_plus30.mp4" type="video/mp4">Download the comparison using the link below.</video>

[Download MP4](s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_still_plus30.mp4) · [Four-phase contact sheet](s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_still_plus30.contact.png) · [Time-stamped paired poses and public metrics](s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_still_plus30.npz)

#### Ratchet wrist -30 degrees

<video controls preload="metadata" playsinline poster="s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_ratchet_minus30.jpg" aria-label="Actual hammer Ratchet wrist -30 degrees: reference and measured native pose comparison"><source src="s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_ratchet_minus30.mp4" type="video/mp4">Download the comparison using the link below.</video>

[Download MP4](s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_ratchet_minus30.mp4) · [Four-phase contact sheet](s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_ratchet_minus30.contact.png) · [Time-stamped paired poses and public metrics](s0_overnight_assets/link64_20261214/b05_comparisons/l64_b05_hammerL_ratchet_minus30.npz)

[Input whitelist and hashes](s0_overnight_assets/link64_20261214/b05_comparisons/preparation.json) · [Pose-render receipt](s0_overnight_assets/link64_20261214/b05_comparisons/original_render_receipt.json) · [Caption correction and final video hashes](s0_overnight_assets/link64_20261214/b05_comparisons/composition_receipt.json) · [Frame and visual verification](s0_overnight_assets/link64_20261214/b05_comparisons/verification.json). Original compositions are retained; the corrected versions change only presentation of unavailable initial metrics. No new rollout or task success is claimed.

Fourteen references retained detected contact on every motion-plus-hold row. All six ratchet cases passed the native 50 mm / 45° rule, but their final full relative orientation errors ranged from 2.85° to 19.09°. Initial measured grasps differ and S0 sees future reference rows, so the paired counts do not isolate a causal benefit of ratcheting. A ±30° request can also pass a 45° tracking bound despite poor delivery. **All 15 are excluded F diagnostics; there is no qualified skill, robustness, resisting-load or task-success claim.**

[All 15 public outcomes](s0_overnight_assets/link64_20261214/b05_PUBLIC_READOUT.md) · [Continuous readout and limits](s0_overnight_assets/link64_20261214/b05_READOUT.md) · [Exact measurements and provenance](s0_overnight_assets/link64_20261214/b05_public_readout.json)

## Historical r15 evidence

The pilot, B02 follow-ups, earlier no-S0 episodes and replay below retain their **r15 historical geometry identity**. Their values and source records are preserved; they are not r16 measurements or current F qualification. The transport-only B04 declaration also predates this activation and contains no native outcomes. The previous work queue is retained as a dated record, not the current queue. The following historical sections also preserve their pre-fit statements; current m7 status is above.

## Earlier software changes

The retired F predictor remains inactive. Search reports F as **unknown**, uses deterministic clearance and arm checks, and requires an actual S0 rehearsal. The accepted grouped-split and qualification plan is now installed: mesh, source and sweep families stay in their declared partitions; data-readiness and promotion checks refuse an insufficient or mismatched cohort. **No new F has been fitted or promoted.** Historical weights, labels and evidence retain their original identities.

Turn verification now checks contact throughout the sampled turn window: regained contact at the end cannot erase an earlier loss. Pickup checks with unknown F remain **UNVALIDATED** and require rehearsal; known collision and arm-feasibility refusals still apply. These are software gate fixes, not new physical skill results.

## Historical r15 no-S0 controls

Two separate native episodes used the trained covered hand (**21 active cover geometries**) and **4 × 5 ms stepping**, with no policy engine or binding and **zero policy builds, binds, inference calls, reference writes/rows or policy-driven ticks**. These historical episodes used instrumented live runtime derived from r15_link64, not an unchanged frozen release.

| Episode / stage | Recorded result | Scope |
|---|---|---|
| empty_hand_02 | 166 ticks / 3.32 s | Nominal empty-hand control |
| Open hand in place | Hand open | No held object; release/landing unknown |
| Hold posture | Targets held | Empty hand; no retention claim |
| Retreat 3 cm | Verified; 0.133 mm endpoint error | One nominal start posture |
| Return reach | Verified; 0.112 mm endpoint error | One return path |
| push_pa04_01 | 395 ticks / 7.90 s; **15.63 mm measured progress** after a 30 mm commanded stroke | One cube push; 10 mm verification threshold, no torque-guard stop |

The push used the existing generic cube arena. Public head depth found exactly one object, estimated at 47.59 × 47.30 × 43.71 mm. Its estimated shift was [14.1, 3.5, −0.6] mm. The result qualifies that nominal push control; it does not establish a general success rate or force envelope. Slide, press, scripted grasp, loaded hold/carry and supported placement remain unqualified by these episodes.

[Empty-hand native measurements](s0_overnight_assets/link64_20261214/empty_hand_02.json) · [Push native measurements](s0_overnight_assets/link64_20261214/push_pa04_01.json)

The earlier **empty_hand_01** failed before movement because the new provenance field was rejected by the public wire schema. Closing it exposed a zero-tick recorder defect. Both defects were fixed and tested; the failed attempt remains preserved.

## Historical r15 actual-record replay

<video controls preload="metadata" playsinline poster="s0_overnight_assets/link64_20261214/replay_contact_sheet.png" aria-label="Recorded native empty-hand and cube-push qualification replay"><source src="s0_overnight_assets/link64_20261214/scripted_qualification_replay.mp4" type="video/mp4">Download the recorded replay using the link below.</video>

**561 recorded ticks, 50 fps, 11.22 seconds.** The two episodes are labelled separately, with captions outside the original head-camera image. This video replays the actual recorded joint/body states through the existing renderer; **it performs no new physics and makes no task-pass claim**. It uses matching public scene geometry and omits private mechanism appearance channels.

**Visibility limit:** the head camera sees little of the empty-hand motion itself, mostly its shadow. Its native joint and endpoint measurements remain the skill evidence. The push hand and cube are visible. Both replay scene hashes matched; body-position checks differed by less than 6 × 10⁻⁸ m. The push start/end image comparisons had mean RGB differences 0.6092 / 0.6474 on a 0–255 scale.

[Download MP4](s0_overnight_assets/link64_20261214/scripted_qualification_replay.mp4) · [Replay receipt and input/output hashes](s0_overnight_assets/link64_20261214/replay.json) · [Contact sheet](s0_overnight_assets/link64_20261214/replay_contact_sheet.png)

MP4 SHA256: `d02b754bfa0e0e11fdc3eff5293a0a14314e63197fac87a89594f8d0647a7aa7`.

## Historical r15 S0 pilot

The first nominal **acquisition-and-carry cohort completed 12/16 full-reference tracking checks** under the existing sticky **50 mm / 45°** rule. It used cube, actual hammer, screwdriver and bulb meshes, each with four carry variants and one nominal copy. **All four losses began after the release phase started** (three during release, one during withdrawal). Staying within the tracking thresholds until release is not independent proof of a grasp or stable placement; a later recovery does not turn a failed full-reference check into a pass.

The **separately initialized controls completed 3/4 tracking checks**. They begin at recorded grasp poses without simulating the preceding acquisition, and **all four are excluded from the ground-start F cohort**. The cube control lost the rotation threshold during carry; hammer, screwdriver and bulb completed their full references. These outcomes are not acquisition demonstrations.

All generated carries keep the object-to-wrist transform fixed. **No in-hand acquisition or rotation success is claimed.** These are nominal tracking tests, not robustness trials or Daily50 task results. Five sphere references remain reserved for untouched qualification; this pilot alone cannot qualify a new F.

The balanced follow-up **B04 declaration is frozen: 232 references across 14 source groups**. Its roles are fit 64/4 groups, early stopping 32/2, calibration 36/3, and qualification 100/5. **B04 is transport-only:** the loaded wrist and object move rigidly together. These are declared measurements only; no B04 outcomes or new F fit are available. Any model fit remains exploratory until ground-start in-hand coverage exists. [Frozen declaration](s0_overnight_assets/link64_20261214/test_frozen_b04.json).

[Acquisition summary and retained losses](s0_overnight_assets/link64_20261214/native_initial_readout.json) · [Public phase readout](s0_overnight_assets/link64_20261214/phase_readout.json) · [Initialized-control readout](s0_overnight_assets/link64_20261214/initialized_readout.json)

## Historical r15 B02 follow-ups

The release follow-up completed **3/12 native tracking checks**; all nine losses began after declared release. An unchanged bulb repeat passed after its pilot failed, so longer dwell has not established a reproducible repair. None of the bulb variants finished at rest.

The nine measured-state hold/turn controls completed **9/9 native checks**, but the commanded turns were only ±30°, below the native 45° failure threshold. Measured signed object-in-palm turns were cube +21.36/−24.65°, hammer +40.19/−13.86°, and screwdriver +36.90/−15.73°. The screwdriver static control drifted +15.90°. Contact was present at every measured row. **These are partial, uneven turn responses, not nine qualified turns or continuous acquisition-to-turn solutions.** They remain excluded from F.

[Diagnostic interpretation and paired controls](s0_overnight_assets/link64_20261214/b02_READOUT.md) · [Release measurements](s0_overnight_assets/link64_20261214/b02_release_readout.json) · [Held-turn measurements](s0_overnight_assets/link64_20261214/b02_held_turn_readout.json)

## Earlier software checks

| Check | Completed result | What it establishes |
|---|---|---|
| Model identity, grouped split and qualification + predictor admission | **83 passed: 76 model + 7 predictor** | Cohort/split/admission contracts; no F fit |
| Scripted backend, skills, wire and public replay evidence | **78 passed** | Counter, recording and interface behavior; separate from native outcomes |
| Full-window contact evidence | **13 passed + 4 subtests** | Earlier contact loss cannot be hidden by end contact |
| Pickup status | **10 passed** | Unknown F is not advertised as holdable; existing geometry/arm gates remain |
| Configured perception and look failure propagation | **26 passed + 17 subtests** | Compatibility routing and failures are checked; frozen historical perception files remain unchanged |
| Paired wrist/object reference and existing admission regressions | **62 passed + 27 subtests; 14 exact legacy comparisons** | Ratchet/pivot/feed reference construction and saved poses; includes overlapping contact/admission checks, not native capability |
| Look/world launchers | **2 shell syntax checks passed** | Launcher syntax only |

These are completed CPU/software checks, not extra native trials; they were not rerun to generate this page. The previous report retains its earlier check counts, including the 5/5 historical-shard compatibility check.

## Historical pre-activation work queue

The configured-perception compatibility path, look failure propagation and explicit runtime-release selection are fixed. Frozen r14/r15_link64 perception files and the historical profile contract remain unchanged. An additional overstrict status check caused a failed refresh attempt; its diagnostic is preserved, the check is fixed, and a regression was added. A **t01 zero-tick look/world refresh completed; pass 14 has not begun**. The refreshed head observation has 13 numbered objects and one recorded planner world. The dry planner accepted the rows in 6 calls with no movement. Pickup is UNVALIDATED: reachable, clear candidates still need an actual S0 rehearsal. These setup checks are not a task pass.

A further audit found **planner/physics hand geometry still differs**: physics uses the selected covered hand, while the scene and offline clearance planner compile the bare robot-only rig. The current equivalence check compares against the pre-replacement rig geometry. Conservative containment has not been established. A shared correction is being prepared; counted passes and B04 native collection wait for the resulting runtime identity.

The synchronized wrist/object reference builder is installed and tested. It can express a wrist ratchet, an object-frame pivot and axial feed while retaining existing turn/contact gates. Actual ratchet performance and millimetre-scale feed/engagement remain unvalidated.

1. Align and verify the planner hand geometry, then run a fresh blind t01 pass. Earlier passes remain preserved.
2. Continue separately labelled scripted slide, press and grasp/placement probes.
3. Use the measured release-phase losses to choose bounded S0 follow-ups; keep initialized diagnostics separate.
4. Measure true held reorientation and continuous transitions, then fit/calibrate F only when the grouped cohort is ready.
5. Attempt continuous tasks with fresh blind planners and independently verify any success.

**No new F fit and no current-checkpoint Daily50 task pass are claimed.**

[Machine-readable status and measurements](s0_overnight.json) · [Accepted implementation plan](s0_harness_plan.html) · [Latest S0 reference videos](s0_latest_tests.html) · [Task board](daily50_trials.html)


Observation recovery tooling: A separate one-shot slide visibility diagnostic stopped after the original 403-tick slide because the diagnostic constructed a public Pose without its required frame. No reveal moved, and no slide effect was certified. The failed record is preserved; the constructor and its test double are being corrected. [Preserved error record](s0_overnight_assets/link64_20261214/r16_slide_reobserve_error.json).
