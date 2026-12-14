# Overnight S0 harness work

Updated 2026-12-14T07:14:04.428280+00:00. **Active: r16 is installed and fresh nominal no-S0 controls passed; F remains unvalidated.** S0 and benchmark requirements remain unchanged. [Previous report snapshot](s0_overnight_assets/link64_20261214/history/s0_overnight_20261214T065515.html).

## Current runtime: r16 activated

**`r16_link64_coverplan` is active; S0 remains frozen. F is still unknown.** Offline clearance C and the scene planner now use the same immutable hand model with **21 training cover geometries**. The release has 443 pinned files and 97 mesh files. Current runtime identity: `92910591758e7a057a7143a354772c87b0f0893e6c2c66a691338f9db38fd6cb`.

**E = C × I × F:** C screens collision clearance, I screens arm and trajectory feasibility, and F estimates S0 reference-tracking feasibility. The corrected geometry and C/I integration have been revalidated by software checks; every proposed motion still needs its own geometry, reach, limits, timing, support, contact and real-rehearsal checks. This does not turn unknown F into a pass. **Fresh F probing, training, calibration and untouched qualification are still required under the current identity.** No new F has been fitted or promoted, and no counted Daily50 success is claimed.

The earlier bare-model coverage gap of **7.994 mm** was a **zero-step point witness**, not a rollout collision bound or a safety margin. The planner now receives the covered model itself; that witness cannot certify any new trajectory.

| Current r16 check | Result | Scope |
|---|---|---|
| Covered geometry / planner integration | **8 passed** | Installed CPU checks; 4.33 s |
| Release transition, model, perception, resume and resource checks | **90 passed + 52 subtests** | Installed CPU checks; 6.76 s |
| Native no-S0 controls | **Two nominal episodes completed** | Empty hand and one cube push; measurements below |
| B05 native probes | **15 executed; 12/15 full-reference tracking checks passed** | Continuous-delivery readout pending; no qualified-turn claim |
| New F and counted Daily50 results | **None** | No new trained/qualified predictor or counted task success |

[Activation receipt](s0_overnight_assets/link64_20261214/r16_activation.json) · [Current evidence and identities](s0_overnight.json). The activation receipt is preserved as written; its native-controls-pending field describes activation time, before the two controls below completed.

## Fresh r16 no-S0 controls

Both episodes loaded the frozen `r16_link64_coverplan` modules and covered robot model (`ab16a255f6cd69b68b2d34674b19f0a921a2bd39ce47254ce2c03362f6a6221f`). They used **4 × 5 ms training stepping**, table contact, and all **21 covers**. The policy engine and binding were absent; builds, binds, inference calls, reference writes/rows and policy-driven ticks were all **zero**. This qualifies the recorded nominal scripted controls separately from S0 and F.

| Episode | Measured result | Limit |
|---|---|---|
| `r16_empty_hand_01` | **166 ticks / 3.32 s**; all four stages completed; 3 cm retreat error **0.133 mm**, return error **0.112 mm** | Empty-hand opening/posture only; no loaded hold or release/landing claim |
| `r16_push_pa04_01` | **395 ticks / 7.90 s**; 30 mm commanded stroke; **15.633 mm API progress**, above the 10 mm verification threshold; no torque-guard stop | One nominal cube push; no general reliability or force envelope |

The push's separate perceived target translation was **14.571 mm**, with reported components **[14.1, 3.5, −0.6] mm**. This is a different measurement from the API progress above. These episodes do not qualify slide, press, scripted grasp, loaded carry or supported placement, and do not establish an S0 in-hand turn or a task success.

[Fresh empty-hand receipt](s0_overnight_assets/link64_20261214/r16_empty_hand_01.json) · [Fresh push receipt](s0_overnight_assets/link64_20261214/r16_push_pa04_01.json). The replay below remains the earlier r15 recording; no r16 replay is claimed.

## Historical r15 evidence

The pilot, B02 follow-ups, earlier no-S0 episodes and replay below retain their **r15 historical geometry identity**. Their values and source records are preserved; they are not r16 measurements or current F qualification. The transport-only B04 declaration also predates this activation and contains no native outcomes. The previous work queue is retained as a dated record, not the current queue.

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
