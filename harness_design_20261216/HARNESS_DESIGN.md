# Harness design: interfaces, learning loop and evaluation

**Current implementation + proposed next changes · 16 December 2026.** This is an operator design document, not an execution receipt. The owner confirmed: **a separate development loop; no rehearsal on the task being evaluated.** No new simulation, collection or training is started by this page. The updated choice is whole-task skill composition, with S0-specific experience only for selected in-hand skills.

## 1. Responsibilities and readiness {#scope}

S2 plans the complete task and chooses an ordinary skill or an S0 in-hand skill for every stage. **S0 is the controller; in-hand reorientation is one skill that steers it.** Single-finger pressing while retaining an object is another requested S0 skill. These skills use the same frozen policy with different reference construction and command modes. **Experience is S0-control-skill-specific**, not a general memory for ordinary skills. If no S0 in-hand skill is needed, the entire task uses ordinary skills without S0, its experience, or F.

| Component | What it does | Status today |
| --- | --- | --- |
| S2 + skill library | Compose the whole task: select each stage's skill/controller, geometry-dependent parameters, expected effect and entry/exit conditions. | 17 ordinary contracts and dispatch exist. Physical reliability remains skill/setup dependent. |
| Ordinary controller | Reach, grasp, carry, rigid-grasp wrist rotation, contact work, release. | Existing implementations; does not require S0 or F. |
| Paired reference generator | Generate wrist, object and, when needed, finger references on one clock. | Existing dense representation; legacy public turn generation still forces a stop. Arbitrary overlapping keypoint motion needs interface work. |
| S0 + wrist execution adapter | S0 controls fingers; wrist/arm tracking follows the same paired reference through the execution adapter. | Current checkpoint has object and full modes. Continuous ordinary → S0 → ordinary handoff is unfinished. |
| S0 skill experience | Given the selected S0 skill and its conditions, guide reference construction, command mode, grasp, timing and known failure avoidance. | Compact S0 evidence retrieval exists; a skill-keyed hybrid interface, including finger pressing, is not wired end to end. Ordinary skills do not consume it. |
| F | Feasibility of the **S0 interval only**, conditioned on actual entry. | Held-entry F is unknown. Existing whole-reference F remains a legacy experimental predictor. |
| Verification/ledger | Measure the effect, preserve the first result and record versions. | Existing records and skill checks; unified hybrid first-attempt accounting remains unfinished. |

Keep the frozen checkpoint, matched hand/runtime, motion planning, IK, dense geometry checks, ordinary skill code, existing data and evidence. Keep `actions[].kind = strike | press | shake | turn | lever` as generation vocabulary. Those words do not select a controller: existing `turn` means rigid wrist/object rotation; existing `actions.press` means a held-tool stroke.

## 2. Execution graph: one task, one first execution {#execution}

### Step 4 chooses the complete program

S2 outputs an ordered task program covering acquisition, all requested work, placement/release and final verification. Every stage names its skill, controller, object/target, parameters, expected effect, entry/exit conditions and time budget. It is not just a pickup plan followed by a later decision about what to do next.

| Whole-task decision at step 4 | Selected program | What is skipped |
| --- | --- | --- |
| Ordinary skills suffice; no S0 in-hand skill required | Ordinary skills for **every** stage, including wrist translation/rotation, contact work and release. | S0 experience retrieval, reference generation, loading, F inference and handoff checks. |
| An S0 in-hand skill is required | A complete mixed program: ordinary stages plus selected S0 skill interval(s), each with its skill-specific experience and references. Ordinary continuation is already planned. | S0 and its experience are not applied to unrelated stages. |

For example, a simple transfer can be `grasp → lift → move → set down → release`, entirely ordinary. A two-face hammer task can be `grasp → lift → first strike → withdraw → S0 move-and-roll → second strike → set down → release`, with ordinary control everywhere except the declared move-and-roll. These are planning examples, not claims of executed task success.

Later measurements only check prerequisites and bind the frozen program's permitted parameters. They do not decide the rest of the chore or introduce an unplanned S0 stage. **The missing S0 handoff does not block an ordinary-only task.** Reorientation is not the only possible in-hand skill: pressing while holding may require its own S0 skill. That extension is currently unavailable; ordinary empty-hand pressing remains ordinary. Skill choice is based on the required behavior, not merely whether something rotates in world coordinates.

![Detailed single-execution graph](execution.svg)

**Before motion:** compose the complete task program; retrieve S0-specific experience only for selected S0 skills; generate/check each selected skill's motion; freeze code, applicable experience/model identity and the first-choice program. Ordinary stages use their own contracts and motion planning. Build paired S0 references only for selected S0 intervals. In the proposed hybrid design, that frozen program may contain deterministic parameter binding to a later measured entry. Freeze the resulting S0 reference before that interval starts; this is not candidate rollout selection. The current full-reference route freezes its entire reference before execution.

**At a boundary:** measure the condition, then proceed or stop. No reset, ideal-grasp initialization, copied acquisition or hidden trial. Missing evidence produces `unknown`; unsupported controller composition is refused before dependent motion. Predeclared bounded feedback inside a skill is permitted. It cannot silently replace a failed first attempt.

## 3. Development loop: what learns from an attempt {#development}

![Development loop across frozen versions](development.svg)

| Step | Input → output | What prevents rehearsal from hiding failure |
| --- | --- | --- |
| Diagnose | Existing reference + actual states + contacts + phase times → failure location and a scoped hypothesis. | Keep the original first result; distinguish controller error, wrong geometry, wrong entry and missing physical effect. |
| Improve | S0 failure → S0 skill construction, S0-specific experience or compatible F features/labels. Ordinary failure → ordinary implementation/verification fix. | Keep the two controller domains separate. Ordinary outcomes are not S0 training labels or S0 experience. |
| Check | Offline reference/contract checks and existing grouped data → candidate version. | Static rejection and model inference do not run S0. New native development experiments require their own authorization; collection is currently closed. |
| Freeze | Reviewed skill/experience/model + metric thresholds → versioned package. | Tuning and calibration data cannot be relabelled as independent validation. |
| Transfer | Frozen version → one first execution on a task/scenario excluded from that version's development. | The new result returns to the **next** version. No retry overwrites it. |

For S0 experience validation, compare the same S0 skill generator **with versus without its skill-specific memory** on source/task groups excluded from its construction. Track first-attempt completion, failure-mode coverage, refusal coverage and false rejection. This comparison is a proposed assessment, not a claim that it has run. Existing records can support retrospective diagnostics; they cannot supply the unexecuted counterfactual's physical outcome.

## 4. What a skill and an experience item actually contain {#formats}

### Skill = executable logic + a contract

The existing `s2_reusable_skills_v1` library records `api`, `controller`, `availability`, `F_scope`, `pre`, `contact`, and `post`. It describes required observations; it does **not** implement a generic predicate engine. Programs must perform the checks and stop when they cannot establish a prerequisite.

```json
{
  "skill": "guarded_press",
  "api": "guarded_press",
  "controller": "ordinary",
  "availability": "implemented",
  "F_scope": null,
  "pre": "Empty hand; current target surface and direction observed.",
  "contact": "Pointing finger approaches along the chosen direction with a bounded contact guard.",
  "post": "Guard/contact evidence and observed target effect; arrival alone is insufficient."
}
```

`inhand_reorient` currently has `api: null`, `availability: blocked_handoff`. Its required input includes measured grasp, poses, velocities, joints, contact evidence and compatible policy context. Adding a JSON row does not create a working skill. Version the library, implementation and router hashes together.

### S0 skill experience = guidance for steering this controller

Ordinary skill contracts are reusable code/API guidance. **S0 experience is different:** it tells the agent how to command the frozen S0 for a selected in-hand skill under particular conditions. It neither stores the whole task plan nor turns every ordinary skill into an S0 skill.

The proposed boundary is `selected S0 skill + observed geometry/entry + goal + runtime/mode → relevant S0 experience → paired reference constructor → S0 execution`. A typed `skill_id` query is still to be implemented; the current effect-based call below is the actual API.

The last explicitly selected guidance snapshot is `atlas/experience/93f89c5c…/manifest.json`, with **109 configurations** and representation `grasp_speed_heuristics_v1`. Selection is per process through `TN_EXPERIENCE_MANIFEST`; this is not a universal automatic default. Exact path and a real item are in the downloadable interface snapshot.

```text
<digest>/
  manifest.json                 # runtime identity + file hashes
  brief.md                      # compact usage instruction
  capabilities.jsonl            # mesh, effect, conditions, coarse guidance, outcomes
  conditional_failures.jsonl    # scoped failure observations
  accepted_sources.json         # provenance; retained audit payloads stay separate
```

Each capability binds a mesh hash, effect/axis, S0 command mode, support/load/initialization conditions, coarse grasp guidance, motion timing and **separate success/failure/unknown counts** for acquisition, retention, turn and sequence. The target organization is **S0 skill → applicable conditions → reference-construction guidance and measured evidence**. Reorientation experience concerns axis/pivot, relative pose, timing and coordinated wrist motion; finger-press experience must concern full-mode finger profiles, supporting contacts, contact targets and effect delivery. Coarse wrist offsets are rounded to 5 mm; they are observed configurations, not safe bounds. Copies of one configuration are not independent configurations.

<details><summary>Expand a real capability item from the selected guidance snapshot</summary>

```json
{
  "asset": "hammerS_local_mocap",
  "capability_id": "exp_836fefdae5dfa9f6",
  "conditions": {
    "command_mode": "object",
    "initialization": "reference_reset_ground",
    "load": "unloaded",
    "scene_identity_status": null,
    "support": "horizontal_table"
  },
  "configurations": 1,
  "copies": 3,
  "effect": {
    "axis_convention": "physical_handle_centerline",
    "axis_own": [
      0,
      0,
      1
    ],
    "degrees": 90,
    "effect": "face_direction",
    "parts": [
      "shaft",
      "working_face"
    ],
    "point_own_m": [
      0.0,
      0.0,
      0.0
    ]
  },
  "heuristics": {
    "grasp": {
      "frame": "S0 wrist; object mesh origin",
      "object_axis_in_wrist": [
        0.46,
        0.89,
        -0.0
      ],
      "object_offset_mm": [
        60.0,
        -5.0,
        135.0
      ],
      "wrist_distance_mm": 150
    },
    "limits": "Observed configuration, not a validated tolerance or safe-speed range. Check outcomes before treating it as positive evidence. No recording choice, pose sequence or pickup is supplied.",
    "use": "Use the approximate wrist distance, approach direction and object-axis alignment to choose a new grasp from current geometry; use the observed turn speed as a starting value."
  },
  "limits": "Conditional measured example. Copies share one source configuration. Unknown phases are not successes; command speed is not measured object speed. Different grasp, scene acquisition or loaded use remains unvalidated.",
  "mesh_sha256": "dca3dd85ee1cf8440e65b244319bc0be00d46d080023c2061464590ed666df8f",
  "motion": {
    "active_duration_s": 6.0,
    "cycles": 3,
    "mean_command_deg_s": 15.0,
    "peak_relative_command_deg_s": 67.2974,
    "profile": "strokes",
    "seconds_per_cycle": 2.0,
    "wrist": "still"
  },
  "observed": {
    "acquisition": {
      "failure": 0,
      "success": 3,
      "unknown": 0
    },
    "complete_sequence": {
      "failure": 0,
      "success": 3,
      "unknown": 0
    },
    "exit_error_deg_each": [
      15.6,
      13.8,
      14.7
    ],
    "held_at_turn_end": {
      "failure": 0,
      "success": 3,
      "unknown": 0
    },
    "label_source": "public_measurement_review",
    "relative_turn": {
      "failure": 0,
      "success": 3,
      "unknown": 0
    },
    "relative_turn_deg_each": [
      82.8,
      86.8,
      82.1
    ],
    "retention_through_reviewed_piece": {
      "failure": 0,
      "success": 0,
      "unknown": null
    },
    "sampled_contact_through_turn": {
      "failure": 0,
      "success": 3,
      "unknown": 0
    }
  },
  "source_family": "ground_pickup_reference_252c10236e7109e5"
}
```

</details>

Current query results contain up to two selected examples and one matching failure, plus scoped observations, within an 8,000-byte budget. Exact-mesh and condition matching limit coverage; there is no proven general cross-object reasoning engine. A match reports `new_execution_prediction: unknown`. `apply_experience` records an evidence ID and plan hash and returns an unchanged plan. It neither fixes a trajectory automatically nor establishes a universal rejection rule.

**Proposed stronger S0 skill experience rules:** store the S0 skill ID, runtime/mode, applicability, reference feature being checked, construction advice or rejection condition, supporting and contradicting evidence, and validation status. Promote a hard rejection only after measuring both caught failures and falsely rejected successes on independent groups. Unmatched or unvalidated rules remain advisory/unknown. The trained 47-object package's 428 successful examples and 29 conditional rules have not automatically replaced the selected guidance snapshot.

## 5. Exact interfaces and the missing connection {#interfaces}

<details><summary>Expand exact current signatures, extracted from source</summary>

```python
def get_observation(self, camera_names: Sequence[str] | None=None) -> DexObservation
# s2/dexharness/cap/api.py:2742

def move_to_pose(self, observation: DexObservation, target_pose: Pose, *, arm: str='right', hand: HandCommand | None=None, tolerance_m: float=0.02) -> SkillResult
# s2/dexharness/cap/api.py:3815

def grasp_scripted(self, observation: DexObservation, target: ObjectEstimate | Pose, *, arm: str='right', approach: Sequence[float]=(0.0, 0.0, -1.0), preshape: str='cup', closure: str='close', squeeze: float=1.0, close_ticks: int=40, lift_m: float=0.0, size_m: Sequence[float] | None=None, palm_yaw_deg: float | None=None, palm_gap_m: float=GRASP_PALM_GAP_M) -> SkillResult
# s2/dexharness/cap/api.py:7468

def guarded_press(self, observation: DexObservation, target: ObjectEstimate | Pose, *, direction: Sequence[float]=(0.0, 0.0, -1.0), max_travel_m: float=PRESS_DEFAULT_TRAVEL_M, presses: int=1, arm: str='right', guard_threshold: float=GUARD_TORQUE_RISE_FRACTION, speed_m_s: float | None=None, stay_s: float=0.0, retract: bool=True) -> SkillResult
# s2/dexharness/cap/api.py:8465

def experience(self, thing, effect, grasp=None)
# s2/outputs/harness_round/s0skill/tracknet/search/tn.py:781

def apply_experience(self, plan, result, recipe_id)
# s2/outputs/harness_round/s0skill/tracknet/search/tn.py:856

def score_many(self, candidates, workers=2, timeout_s=120.0)
# s2/outputs/harness_round/s0skill/tracknet/search/tn.py:2771

def write_chosen(self, best, out_dir, name='chosen.json', extra=None)
# s2/outputs/harness_round/s0skill/tracknet/search/tn.py:2991
```

</details>

| Boundary | Existing contract | Important limitation |
| --- | --- | --- |
| Perception → ordinary skill | `DexObservation`, `ObjectEstimate`, `Pose(position, quaternion_wxyz, frame)` | Positions in metres; quaternion order **wxyz**, normalized. Name/calibrate the world, palm, S0 wrist and mesh frames explicitly. |
| Skill → caller | `SkillResult(ok, skill, plan, execution, verification, error, diagnostics)` | `verification.passed` is `true`, `false` or `null`. Read `execution.final_observation`, `steps_executed`, `stopped_on_guard` and physical effect; `ok` is insufficient. |
| Selected S0 skill → experience | Current `ctx.experience(thing, effect, grasp=None)` | This is S0 evidence. Current effect kinds: `face_direction`, `shaft_direction`, `translation`, `acquire`; there is no explicit skill-ID/finger-press query contract yet. Ordinary skills skip this call. |
| Experience → planner | `query_id`, `memory_digest`, `capabilities`, `observations`, `unsupported` | Guidance mode returns empty executable `recipes`. `apply_experience(..., recipe_id)` uses a capability ID despite the legacy parameter name. |
| Generator → S0 adapter | `thing[N,7]`, `wrist[N,7]`, `fingers[N,20]`, `has_interaction[N]`, at 50 Hz | Pose rows are xyz+wxyz; fingers are radians in the runtime joint order. `has_interaction` is a reference annotation, **not contact evidence**. Metadata must preserve frames, mesh, timing, mode and hashes. |
| Measured entry → hybrid S0 interval | **Proposed request below** | No callable `inhand_reorient` adapter currently accepts it. Do not present the example as runnable. |

The existing `tn.open → experience → score_many → write_chosen` chain is the **legacy full-reference generator**, not a completed hybrid executor. The ordinary program runner is `python -B -m s2.dexharness.cap.run ... --controller-policy hybrid`; it currently refuses the missing S0 handoff.

<details><summary>Expand proposed S0 interval request — not implemented or callable</summary>

```json
{
  "schema": "s2_s0_interval_proposal_v1",
  "implementation_status": "not_implemented",
  "skill": "inhand_reorient",
  "command_mode": "object",
  "scene_session_id": "<same live session>",
  "object_id": "<observed body identity>",
  "runtime_identity": "<checkpoint, profile, geometry and physics hashes>",
  "entry_observation": {
    "timestamp_s": "<measured>",
    "wrist_pose": "xyz+wxyz in named world frame",
    "object_pose": "mesh-origin xyz+wxyz in same frame",
    "palm_from_wrist": "calibrated fixed transform",
    "wrist_velocity": "6D measured",
    "object_velocity": "6D measured",
    "hand_q": "20 measured joint angles",
    "hand_qd": "20 measured joint velocities",
    "contacts": "per-finger measured contact + provenance",
    "actuator_targets": "current commands",
    "history": "compatible S0 observation/action history, not an ideal reset"
  },
  "reference": {
    "artifact": "<paired dense arrays>",
    "sha256": "<hash>",
    "dt_s": 0.02,
    "frame_transforms": "<world/palm/wrist/mesh transforms>",
    "entry_and_exit_context": "<included>",
    "lookahead_rows": 40
  },
  "effect": {
    "kind": "relative_turn",
    "axis_frame": "object_mesh",
    "axis": [
      0,
      0,
      1
    ],
    "signed_degrees": 90,
    "pivot": "<geometry-grounded point and frame>",
    "translation_world_m": [
      0.2,
      0,
      0
    ],
    "active_duration_s": 6,
    "axis_line_mode": "carried_with_translation"
  },
  "preconditions": "<measurable readiness predicates + frozen tolerances>",
  "postconditions": "<retention, requested turn and stable exit predicates>",
  "F": {
    "value": null,
    "scope": "s0_interval",
    "status": "unvalidated_held_entry"
  },
  "evidence_ids": [
    "<retrieved before generation>"
  ]
}
```

</details>

The handoff must keep the same scene and object; transfer current actuator targets; initialize S0's observation/action history through a validated method; preserve its future-reference context; and check the terminal grasp before ordinary holding resumes. After S0 starts, maintain that history coherently. An arbitrary ordinary-control history cannot be assumed to be valid S0 history. S0 receives up to 40 future rows (~0.8 s); a 30-row local predictor window alone must not discard that context.

## 6. Moving while rotating: the construction rule {#paired}

Let `T_WP(t)` be the measured/commanded palm transform and `T_PO(t)` the object transform relative to the palm. Construct the object trajectory as:

```text
T_WO(t) = T_WP(t) · T_PO(t)
ordinary rigid grasp: T_PO(t) stays fixed
in-hand motion:       R_PO(t) changes while the grasp is retained
```

The S0 wrist reference is obtained using the calibrated wrist↔palm transform. **Two timed keypoints can differ in both translation and rotation.** Interpolate translation and orientation on the same clock; preserve intended pivot/axis and velocity continuity. Save both dense trajectories. Multi-turn motion also needs a signed unwrapped angle/cycle declaration: endpoint quaternions alone lose complete revolutions.

<details><summary>Expand a paired-keypoint coordinate example — not a task reference</summary>

```json
{
  "status": "coordinate illustration only; proposed schema; not an executable hammer grasp",
  "frame": "world",
  "pose_layout": "xyz metres + quaternion wxyz",
  "keypoints": [
    {
      "name": "K3",
      "time_s": 0,
      "wrist": [
        0.4,
        0,
        0.3,
        1,
        0,
        0,
        0
      ],
      "object": [
        0.46,
        0,
        0.36,
        1,
        0,
        0,
        0
      ]
    },
    {
      "name": "K4",
      "time_s": 6,
      "wrist": [
        0.6,
        0,
        0.3,
        1,
        0,
        0,
        0
      ],
      "object": [
        0.66,
        0,
        0.36,
        0.7071067811865476,
        0,
        0,
        0.7071067811865476
      ]
    }
  ],
  "motion": {
    "relative_roll_deg": 90,
    "axis_object": [
      0,
      0,
      1
    ],
    "axis_line_mode": "carried_with_translation",
    "profile": "minimum_jerk",
    "command_mode": "object"
  }
}
```

</details>

The hammer comparison demonstrated a 90° handle-axis roll during a 20 cm wrist translation over 6 seconds. Nominal overlap tracked; retained-turn/clearance checks were 4/6 overlap versus 3/6 sequential. This was a floating-hand study with all-S0 acquisition, not a hybrid scene success or proof that overlap is more reliable.

**Specific generator changes needed:** expose paired wrist/object endpoints and timing; remove the compulsory stationary insertion for that declared interval; distinguish an axis line carried with the hand from an axis fixed in the scene. The current `axial_roll` guard permits translation along a fixed axis line, so blindly applying it would reject valid sideways carry-and-roll. For a screwdriver engaged in a screw, the scene-fixed axis may be correct. For a free carried hammer, compare shaft direction and axis position against the moving intended path. Keep dense collision/IK/support checks and one owner of wrist commands.

## 7. Single-finger S0 steering: press means three different things {#finger}

| Request | Controller/reference | Current status |
| --- | --- | --- |
| Empty-hand fingertip press | Ordinary `guarded_press`: point index, move along approach, bounded contact guard. | Implemented skill; guard/contact is not proof of button activation. |
| Press with a held tool | Existing `actions[].kind = press`: wrist and tool move together and return. | Legacy reference primitive; not individual finger steering. |
| One finger presses while other fingers retain an object | S0 **full mode**, with wrist/object references plus finger targets. | Requested hybrid extension; not exposed/admitted today. |

The current checkpoint's full mode exposes hand and object references (`availability=[1,1]`); object-only mode masks finger/hand-link references (`[0,1]`). The checkpoint does not receive the English word “press.” A compiler must translate the intention into geometry-grounded finger reference motion.

**Proposed construction:** identify the contact target and chosen finger; measure an actually stable entry; construct the relevant finger's contact path/profile with hand kinematics; hold supporting fingers' reference posture; use a smooth bounded motion and a stable exit. Conceptually:

```text
q_ref(t) = q_entry + finger_mask ⊙ joint_direction × amplitude × smooth_profile(t)
```

Validate joint range/velocity, fingertip reach and allowed contact before execution. Regenerate consistent hand-link references through the runtime. Supply the full wrist/object/finger context, not an override written on top of S0 actuator outputs. Supporting references express a goal; S0 may still move those fingers, so measure their behavior and retention.

<details><summary>Expand the proposed finger-intent request — not implemented or callable</summary>

```json
{
  "schema": "s2_s0_interval_proposal_v1",
  "implementation_status": "not_implemented",
  "skill": "press_in_hand",
  "command_mode": "full",
  "entry_and_reference": "same measured-state/context contract as inhand_reorient; include fingers[N,20]",
  "finger_intent": {
    "finger": "index",
    "target_body": "<observed target identity>",
    "target_feature": "<publicly observed button/trigger>",
    "target_point": "<xyz, metres, named target frame>",
    "press_direction": "<unit vector in named target frame>",
    "travel_m": "<mechanism-derived, frozen before execution>",
    "profile": "smooth_press_hold_release",
    "duration_s": "<declared>",
    "supporting_fingers": "retain measured entry reference posture"
  },
  "construction": "geometry/kinematics -> joint profile and consistent runtime hand-link references",
  "success_effect": {
    "signal": "<observed target travel or activation>",
    "threshold": "<declared from target mechanism before execution>",
    "retained_object": true,
    "stable_exit": true
  },
  "F": {
    "value": null,
    "scope": "s0_interval",
    "status": "unvalidated_full_mode_finger_effect"
  }
}
```

</details>

A historical `motion_gen.build_finger(...)` exists, but derives its posture/profile from a recorded hold and often freezes wrist/object motion. Reuse its waveform and limit-checking logic; replace recorded-entry assumptions with measured-state construction. Old amplitude/gain results are not current-checkpoint limits. Joint tracking alone cannot prove a press: measure correct fingertip contact, target travel/activation, unintended contacts, object retention and stable exit. F for this full-mode skill is unknown and needs finger-reference/contact features and matching labels; the existing object-mode F cannot certify it.

## 8. Evaluation: definitions, denominators and thresholds {#metrics}

### Physical measurements, kept separate from task verdicts

Use synchronized actual wrist/palm/object poses, hand joints, measured contacts, support geometry and visible target state. Preserve the reference, actual record and runtime hashes. Missing/occluded/nonfinite evidence stays unknown. These are operator measurements; the planner does not read private task scoring.

| Measurement | Construction | Scope/status |
| --- | --- | --- |
| Pose tracking | `e_pos(t)=‖p_actual−p_ref‖`; `e_rot(t)=angle(R_ref⁻¹ R_actual)`; report mean, p95, maximum and first threshold crossing per phase. | Existing diagnostics. Native sticky failure uses 50 mm / 45°; too loose to establish a useful grasp or tool alignment. |
| Acquired/ready | Last 25 samples: every row ≥5 mm whole-mesh support clearance and ≥1 contacting finger; ≥80% rows with ≥2 fingers; relative position excursion ≤5 mm and relative orientation excursion ≤10°. | Existing development readiness check, about 0.5 s. This is not a universal task threshold or a proven S0 entry certificate. |
| Retention | Continuous contact; loss duration/first loss; multiple-finger fraction; support separation for free-held motion. | Legacy full-reference labels additionally use ≥5 mm clearance and ≥80% two-finger coverage. Intentional tool contact requires its own allowed-contact definition. |
| In-hand turn | Compute `R_PO=R_WP⁻¹R_WO`; accumulate signed small rotation increments projected onto the declared, consistently transported axis; also compare final relative orientation and shaft/face alignment. | Legacy generated-piece labels require delivered/requested turn 0.8–1.2 and final increment error ≤20°, conditional on acquisition/retention. A falling object does not pass. |
| Move + turn | Track wrist translation, relative-turn error, retention, phase overlap and time to both goals; report axial wobble against the moving intended shaft path. | Additional proposed standard report. Compare identical endpoint goals and matched speed profiles; retain longer-condition follow-up when assessing drops. |
| Single-finger press | Selected joint/fingertip error, amplitude gain, lag; correct target contact; target displacement/activation; other-finger excursion; held-object drift/drop. | Proposed current-runtime skill assessment. No universal force/travel threshold yet; freeze values from the target mechanism before the trial. |
| Controller handoff | Command discontinuity, joint/pose/velocity discontinuity, first-contact loss, history/mode validity; observed entry and stable exit. | Proposed required hybrid assessment. A reset or welded object is not a valid handoff. |
| Whole task | Observe every requested physical effect and final state, preserving automated verdict and any owner acceptance separately. | Tracking or a high F is never a task pass. Minor settling artifacts may receive owner-policy acceptance only with observed goal achievement and a record-bound reason. |

Settling limits apply to the entry/exit windows, not to deliberate in-hand motion throughout the active interval. Precision requirements must come from the requested physical effect. Do not loosen a threshold after seeing the result; a new metric version leaves prior results intact.

### First-attempt and experience metrics

- **Completion rate:** completed first attempts / all declared held-out tasks. Report automated and owner-accepted results separately. Unsupported/refused/unknown tasks stay in the denominator and are broken out, rather than disappearing.
- **Execution coverage:** tasks actually executed / declared tasks. Report conditional success among executed tasks alongside overall completion.
- **Experience benefit:** difference between frozen memory/no-memory policies on the predeclared transfer cohort, with counts and group-aware uncertainty. Distinguish retrospective rejection of existing failures from actual new first-attempt success.
- **Rule precision:** flagged failures / all flagged known outcomes. **Failure coverage:** flagged failures / known failures. **False rejection:** flagged successes / known successes. Report unknown/unmatched coverage separately; do not claim every failure is rejectable.
- **Efficiency:** observation, retrieval, generation, C/IK, F inference, lock waiting, model loading, controller switch, simulated execution and rendering time. Track candidate count and native executions; an evaluated task has zero rehearsal executions.

### F: outcome prediction, not a universal score

For held-entry reorientation, the proposed target is retained grasp **and** requested relative motion **and** stable exit during that S0 interval. Use actual entry, physical mesh, wrist/object trajectories, command mode and required reference/history context; add finger references/contact intent for a future pressing model. Train component outcomes with masks for unreached phases and an explicit whole-interval outcome. Ordinary stages have `F=null, not_applicable`; unqualified S0 stages have `F=null, unknown`.

Assess on independent source/mesh/task groups: AUROC/AUPRC, balanced accuracy, success/failure recall, false acceptance, Brier score, log loss, calibration bins and abstention coverage. Fit calibration only on a separate calibration split; freeze thresholds before independent assessment. Calibrating probability scale cannot repair wrong labels or a missing held-entry domain.

Current legacy F used 18,432 references over 47 meshes (20 nonfinite records excluded): 10,108 fit, 4,148 stopping, 4,156 calibration. Its five heads are acquisition, retention, relative turn, native tracking and whole piece; input includes 256 sampled paired rows plus full-rate summaries. Stopping-set whole-piece AUROC **0.854**, balanced accuracy **0.770**, log loss **0.377** are development results, **not held-entry or independent task validation**. The earlier ~30-step idea is not this model's deployed input contract. No currently installed probability validates the proposed hybrid handoff or finger-press interval.

## 9. Next implementation work, in order {#next}

1. **Expose paired keypoint motion:** explicit frames, timing, axis/pivot and moving-axis semantics; generate both dense tracks; keep existing static checks. Verify software construction using recorded fixtures, without native rollout selection.
2. **Implement the handoff for mixed tasks only:** ordinary pickup → measured ready state → S0 moving turn → measured exit → ordinary carry/release. Check real controller compatibility before expanding task coverage.
3. **Add S0 finger intent as a separate skill:** full-mode request, measured entry, geometry-grounded finger target, contact/effect postconditions. Do not overload the old `actions.press` meaning.
4. **Wire compact S0-skill-specific experience into reference generation:** query by selected in-hand skill, runtime/mode and conditions; return bounded facts before constructing that S0 interval. Ordinary skills skip it. Validate failure rejection/transfer before promoting rules.
5. **Qualify interval F and the first-attempt ledger:** new input/label contract, grouped independent assessment and immutable accounting. Keep F unknown where matching evidence is absent.

This page specifies the development sequence. New native probes remain stopped; the currently closed campaign is not reopened. Ordinary-only execution does not depend on an S0 adapter. Mixed execution requires an implemented handoff; new native development work remains separately authorized.

## 10. Source map and downloads {#sources}

This report is grounded in inspected implementation and contract snapshots. **Implemented**, **demonstrated in one configuration**, and **proposed** are different states throughout the page. Source fingerprints, exact signatures, a real experience fact and the proposed request are available in [interfaces.json](interfaces.json). The detailed document is [HARNESS_DESIGN.md](HARNESS_DESIGN.md).

| Source | What was checked |
| --- | --- |
| `s2/dexharness/cap/skills/library.json` | Skill fields and availability · SHA `2d7022319292` |
| `s2/dexharness/cap/controller_policy.py` | Routing, unknown F and refusal · SHA `99f7ea42c15c` |
| `s2/dexharness/cap/api.py` | Ordinary callable signatures · SHA `e49b7ec98b5c` |
| `s2/dexharness/cap/contracts.py` | Pose and SkillResult fields · SHA `7b4c8066beb1` |
| `s2/outputs/harness_round/s0skill/tracknet/search/tn.py` | Experience/planning calls · SHA `8243a6d5e758` |
| `s2/outputs/harness_round/s0skill/tracknet/search/experience.py` | Retrieval, byte limit and evidence-only apply · SHA `525c481bdeba` |
| `s2/outputs/harness_round/s0skill/tracknet/probe/heuristic_memory.py` | Coarse heuristic construction · SHA `745feefa0b72` |
| `s2/outputs/harness_round/s0skill/tracknet/model/CURRENT_S0_CONTRACT.md` | Installed F identity, domain and measurements · SHA `7540f3d69ef4` |
| `s2/outputs/harness_round/s0skill/tracknet/model/tn_envelope_data.py` | Whole-piece label construction · SHA `16c77c909fa9` |
| `s2/outputs/harness_round/s0skill/tracknet/model/tn_v25_data.py` | Readiness measurement · SHA `c06d0c9c5032` |
| `s2/outputs/harness_round/s0skill/tracknet/motion/handoff.py` | Acquisition and precision diagnostics · SHA `7a3f68ed0d66` |
| `s2/outputs/harness_round/s0skill/tracknet/motion/motion_gen.py` | Historical finger-reference construction · SHA `58b81df335b6` |
| `s2/outputs/harness_round/s0skill/tracknet/runner/S2_PLAN.md` | Legacy stationary turn restrictions · SHA `a032f1aa6757` |
| `s0/README.md` | Current checkpoint and reference modes · SHA `24dee4b2baf1` |
| `s0/v25/source/src/wuji_mjlab/tasks/single_hand_tracking/mdp/s0_mixed.py` | Full/object reference masking · SHA `00c151ca3465` |
