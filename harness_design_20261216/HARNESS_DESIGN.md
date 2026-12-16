# S2 / S0 harness：先编排，冻结后执行

**2026-12-16 · 当前实现与约定设计。** 普通技能提前在开发阶段练好；新任务只执行一次。S2 先决定整件事的顺序，只为选中的 S0 片段生成参考轨迹。全部工具调用、参考和检查条件冻结后，才开始执行。本页更新设计与接口说明，没有启动仿真或训练。

## 1. 谁负责什么 {#scope}

**S2 编排整个任务；S0 是控制器；in-hand reorientation 是调用 S0 的一种技能。** 一边持物一边单指按压是另一种待接入的 S0 技能。Experience 专门指导如何控制 S0，不是普通技能共用的经验库。

| 部分 | 负责什么 | 当前边界 |
| --- | --- | --- |
| S2 | 看到 scene 后生成完整 first-choice plan：顺序、技能/控制器、参数、预期效果、入口与出口条件。 | 普通技能路由存在；完整混合执行仍待接通。 |
| Ordinary skills | 使用提前开发、练习和验证的参数化代码，完成抓取、搬运、刚性持物转腕、接触作业、放下等。 | 有 17 个技能契约/实现；代码存在不代表已在当前条件下全部验证。 |
| S0 harness | 接收短句 + keypoints，检索 S0 experience，生成/加密参考，做离线检查和候选选择。 | 现有工具可复用；新的统一接口是设计，尚未全部实现。 |
| S0 + wrist adapter | 执行选定的 in-hand 参考：S0 控制手指，腕/臂适配器跟踪配套 wrist reference。 | object/full 模式存在；ordinary → S0 → ordinary 连续切换未完成。 |
| S0 experience | 告诉生成器：在何种物体、握姿、模式下，怎样选轴、时序、腕运动和手指参考。 | 紧凑条件经验可检索；按 skill ID 路由及按压经验尚需接线/验证。 |
| F | 只估计 S0 片段的 trackability，不给普通技能或整个任务打成功概率。 | held-entry / full-mode 按压未验证，保持 unknown。 |
| Runner + measurements | 按冻结链执行，检查实际阶段条件，记录首次结果、视频、失败阶段和耗时。 | 统一混合执行台账仍待接通。 |

保留 motion planning、IK、碰撞检查、普通技能代码、wrist/object 配对参考、冻结 S0、匹配物理设置及已有证据。保留五个动作标签 `strike | press | shake | turn | lever`；它们是生成词汇，不直接决定控制器。现有 `turn` 是腕与物体一起转；`actions.press` 是持物工具的按压行程。

## 2. 新任务：一条单向执行流程 {#execution}

下面把原来较长的流程合并为四步。**S2 的整任务选择放在最前面**，不是执行到一半再决定后续动作。普通技能的 rehearsal 属于开发阶段，不属于这里。

![Detailed single-execution graph](execution.svg)

### S0 子流程：短句和关键点各自做什么

```text
short instruction + S0 experience -> behavior / finger-reference construction
timed wrist/object keypoints -> coupled densification
merge -> offline effect/C/I/applicable-F checks -> selected reference -> freeze
```

短句例如：“沿锤柄长轴滚转，同时向右搬运，保持锤柄方向基本不变。”它 prompt 的是**参考生成器**；结合 S0 experience 选择构造方式、模式和 fine finger motion。冻结的 S0 policy 不直接接收自然语言。关键点明确 wrist/object pose、时间、轴/支点、接触意图和目标效果，供 densify 生成一致的密集参考。

普通技能直接绑定已有实现和参数，保留自身的规划、IK 和接触检查；不进入 S0 的参考生成与 F 流程。S2 可以在规划时选择其他适用的已有技能，执行中不靠逐个试技能来选答案。没有 in-hand 技能需求的任务，全程普通技能即可。

### 冻结什么；执行时还允许做什么

**动作开始前冻结：**完整有序 tool-call chain、每段技能版本/参数、所有选定 S0 参考及其 hash、经验/模型版本、阶段条件、允许的有界反馈、退出条件和评测口径。S0 候选的生成、densify、离线打分和选择都已结束；不能留到普通 pickup 后再搜索。已有技能内部可执行预先定义的闭环控制，但 S2 不临时增删阶段或替换已选参考。

未来的持物入口尚未发生，因此规划只能使用明确标记的 **expected entry**。预期姿态不能冒充观测，也不能让旧 F 自动变成有效的 held-entry 预测器。实际到达边界时测量握姿、接触、漂移和控制器状态，符合冻结的兼容条件才执行该参考；不符合或无法确认则停止并保留结果。若一个技能需要固定的局部坐标绑定规则，其规则和允许范围也必须预先冻结，不允许借绑定之名再生成/挑选轨迹。新手指参考同样基于预期入口提前构造，执行时核对实际入口。

候选选择先检查目标效果、C（碰撞/净空）和 I（可达性）；F 只有在输入与验证范围匹配时才参与，当前混合入口仍为 unknown。在合适候选之间比较时序/耗时。这里的 score/reward 是**离线候选评价**，没有执行候选，也没有修改 S0 的训练奖励。需要未来入口的规划预测只能标为条件预测；实际入口上将来的预测检查也只能接受/停止，不能重新排名换答案。

例子：`ordinary 抓取 → 第一次敲击 → 退出 → S0 边搬运边滚转 → ordinary 第二次敲击 → 放下`。所有阶段先编排好；相邻关键点允许同时有位置差和物体朝向差。可比较重叠运动与先转后移的计划时长，不能仅因为更短就跳过碰撞或跟踪条件。这是计划示例，不是已经完成的混合任务。

## 3. Development loop：每次结果怎样改进下一版 {#development}

![Development loop across frozen versions](development.svg)

只有这一层负责练习、修复和学习。目标任务的首次成功/失败都原样保留；诊断可以立即进行，变更只进入下一版。另做的 native 开发实验必须标为开发尝试，不能回填成该任务的首次成功。当前全物体采集仍关闭，本页不启动新实验。

| 经验去哪里 | 成功怎样利用 | 失败怎样利用 | 产物怎样进入下一次规划 |
| --- | --- | --- | --- |
| **普通技能库** | 提炼与任务坐标无关的参数化实现、适用几何和可测完成条件；经开发验证再入库。 | 从 trace 定位到接触策略、前置条件或实现问题；修共享技能，并检验没有破坏原成功条件。 | S2 用版本化技能契约选择/组合已有代码。不是把整条任务录屏当技能。 |
| **S0 experience** | 保存物体/握姿/模式/轴/速度/腕与手指参考之间的适用关系，以及测量证据。 | 保存有条件的失败反例；形成生成建议或经验证的拒绝规则，同时保留反证。 | 生成 S0 短句对应的行为参考前，检索少量相关规则，直接影响轴、时序、模式和 finger profile。 |
| **Trackability 数据 → F** | 已实际进入的 S0 片段，以实测入口、完整参考上下文和实际结果形成正例。 | 同样保存真实失败片段；分开 retention、相对转动/按压效果和 stable exit，未到达的阶段标 unknown。 | 按 source/object/task 分组训练与独立评估，单独校准；通过相应 domain 验证的模型才进入下一版 S0 候选评分。 |

**例子：**ordinary pickup 失败、尚未进入 S0 → 更新普通技能问题记录，后续 S0 标签为未到达；不能制造一个 S0 失败样本。S0 保持抓握但转角不足 → retention 成功、turn 失败，同时产生 scoped experience 和匹配的 F 标签。S0 转动成功而后续敲击没命中 → 任务失败，S0 片段仍按其自身效果记录。

每条新经验都能追到 `attempt_id / stage_id / runtime / reference hash / 实测证据`。同一次执行可支持多种产物，但不能被当成多次独立实验；当前场景的失败不自动变成所有物体的硬规则。

**如何证明有进步：**普通技能看未参与开发场景的首次完成；S0 experience 看固定生成器有/无该经验的迁移效果及误拒率；F 看独立分组上的辨别、校准和实际选择收益。只有旧日志可做回溯诊断，不能为未执行的备选方案编造物理结果。下一版冻结之后，再对新任务一次执行，结果回到步骤 1。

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

`inhand_reorient` currently has `api: null`, `availability: blocked_handoff`. Its required input includes measured grasp, poses, velocities, joints, contact evidence and compatible policy context. Adding a JSON row does not create a working skill. Version the library, implementation and router hashes together. Practice and validation precede library admission in the intended workflow. Record the tested hand/runtime, object conditions, parameter envelope and failure/unknown behavior; an existing implementation is not automatically an admitted skill. Target-task execution calls that frozen implementation without practicing it again.

### S0 skill experience = guidance for steering this controller

Ordinary skill contracts are reusable code/API guidance. **S0 experience is different:** it tells the agent how to command the frozen S0 for a selected in-hand skill under particular conditions. It neither stores the whole task plan nor turns every ordinary skill into an S0 skill.

The proposed planning boundary is `selected S0 skill + short instruction + timed keypoints + observed scene / explicitly expected entry + runtime/mode → relevant S0 experience → paired reference constructor → offline selection → frozen reference`. Execution later checks the actual entry against that frozen contract. A typed `skill_id` query is still to be implemented; the current effect-based call below is the actual API.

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
| S2 → S0 reference planner | **Proposed planning request below:** skill, short instruction, paired keypoints, expected entry/exit and constraints | Instruction prompts the generator. Reference construction and selection finish before any task execution. |
| Frozen reference + measured entry → S0 executor | **Proposed execution request below** | The actual entry is measured at this boundary. No candidate generation or reselection. No callable hybrid adapter currently accepts this request. |

The existing `tn.open → experience → score_many → write_chosen` chain is the **legacy full-reference generator**, not a completed hybrid executor. The ordinary program runner is `python -B -m s2.dexharness.cap.run ... --controller-policy hybrid`; it currently refuses the missing S0 handoff.

<details><summary>S2 → S0 planner: short instruction + keypoints; design only</summary>

```json
{
  "schema": "s2_s0_plan_proposal_v1",
  "implementation_status": "design_only_not_callable",
  "skill_id": "inhand_reorient",
  "instruction": "Roll about the hammer handle axis while carrying it right; retain the grasp and approximately preserve shaft direction.",
  "command_mode": "object",
  "object": "<observed body ID, physical mesh hash and calibrated frames>",
  "scene_observation": "<actual initial scene observation and timestamp>",
  "expected_entry": {
    "status": "predicted_not_measured",
    "pose_and_grasp": "<planned wrist/object/finger state>",
    "compatibility_gate": "<frozen tolerance, contact, stability and history conditions>"
  },
  "keypoints": "<timed wrist/object poses with axis/pivot/contact descriptions; position and rotation may change together>",
  "desired_effect": {
    "relative_turn_deg": 90,
    "wrist_translation_m": [
      0.2,
      0,
      0
    ],
    "active_duration_s": 6,
    "axis_line_mode": "carried_with_translation"
  },
  "finger_intent": null,
  "experience": "<pinned S0 skill-specific digest and applicable evidence IDs>",
  "return": "<selected dense wrist/object/finger reference, scores with scope/unknowns, provenance, pre/postconditions>",
  "timing": "Generate, densify, score and select before any task execution; no candidate rollout."
}
```

</details>

<details><summary>Frozen S0 reference + actual entry → executor; design only, not callable</summary>

```json
{
  "schema": "s2_s0_execute_proposal_v1",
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
    "lookahead_rows": 40,
    "frozen_before": "all task execution, not just this interval"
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
  ],
  "entry_policy": "Compare measured state to frozen expected-entry conditions; accept/stop only; no candidate generation or reselection."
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

**Proposed construction, before execution:** identify the target and chosen finger; declare the expected stable entry; construct the finger contact path/profile with hand kinematics; specify supporting-finger posture, a smooth bounded motion and a stable exit. Freeze the complete reference. At execution, measure the actual entry and check its compatibility before running it; do not synthesize a new profile after pickup. Conceptually:

```text
q_ref(t) = q_expected_entry + finger_mask ⊙ joint_direction × amplitude × smooth_profile(t)
```

Validate joint range/velocity, fingertip reach and allowed contact before execution. Regenerate consistent hand-link references through the runtime. Supply the full wrist/object/finger context, not an override written on top of S0 actuator outputs. Supporting references express a goal; S0 may still move those fingers, so measure their behavior and retention.

<details><summary>Full-mode finger-intent request; design only</summary>

```json
{
  "schema": "s2_s0_plan_proposal_v1",
  "implementation_status": "not_implemented",
  "skill": "press_in_hand",
  "command_mode": "full",
  "entry_and_reference": "Build full wrist/object/finger references from explicitly expected entry before task execution; compare actual entry against frozen conditions at execution.",
  "finger_intent": {
    "finger": "index",
    "target_body": "<observed target identity>",
    "target_feature": "<publicly observed button/trigger>",
    "target_point": "<xyz, metres, named target frame>",
    "press_direction": "<unit vector in named target frame>",
    "travel_m": "<mechanism-derived, frozen before execution>",
    "profile": "smooth_press_hold_release",
    "duration_s": "<declared>",
    "supporting_fingers": "Reference posture constructed before execution; actual entry checked for compatibility."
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
  },
  "instruction": "Use the index finger to press the declared target while other fingers retain the object."
}
```

</details>

A historical `motion_gen.build_finger(...)` exists, but derives its posture/profile from a recorded hold and often freezes wrist/object motion. Reuse its waveform and limit-checking logic; replace recorded-entry assumptions with explicit expected-entry construction and an actual-entry compatibility gate. Old amplitude/gain results are not current-checkpoint limits. Joint tracking alone cannot prove a press: measure correct fingertip contact, target travel/activation, unintended contacts, object retention and stable exit. F for this full-mode skill is unknown and needs finger-reference/contact features and matching labels; the existing object-mode F cannot certify it.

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

1. **Compile the entire first-choice chain before execution:** ordinary calls bind existing skills; selected S0 intervals compile a short instruction plus paired keypoints into chosen, hashed references. Pin expected-entry conditions and execution gates. **Expose paired keypoint motion:** explicit frames, timing, axis/pivot and moving-axis semantics; generate both dense tracks; keep existing static checks. Verify software construction using recorded fixtures, without native rollout selection.
2. **Implement the handoff for mixed tasks only:** ordinary pickup → measured ready state → S0 moving turn → measured exit → ordinary carry/release. Check real controller compatibility before expanding task coverage.
3. **Add S0 finger intent as a separate skill:** full-mode request, expected-entry construction, actual-entry gate, geometry-grounded finger target, contact/effect postconditions. Do not overload the old `actions.press` meaning.
4. **Wire compact S0-skill-specific experience into reference generation:** query by selected in-hand skill, runtime/mode and conditions; return bounded facts before constructing that S0 interval. Ordinary skills skip it. Validate failure rejection/transfer before promoting rules.
5. **Qualify interval F and the first-attempt ledger:** new input/label contract, grouped independent assessment and immutable accounting. Keep F unknown where matching evidence is absent.

This page specifies the development sequence. New native probes remain stopped; the currently closed campaign is not reopened. Ordinary-only execution does not depend on an S0 adapter. Mixed execution requires an implemented handoff; new native development work remains separately authorized.

## 10. Source map and downloads {#sources}

This report is grounded in inspected implementation and contract snapshots. **Implemented**, **demonstrated in one configuration**, and **proposed** are different states throughout the page. Source fingerprints, exact signatures, a real experience fact and the proposed request are available in [interfaces.json](interfaces.json). The detailed document is [HARNESS_DESIGN.md](HARNESS_DESIGN.md).

### 图示参考：借鉴结构，不移植评测结论

这里的图是按本 harness 重画的。只采用“提前开发可复用能力、在线组合执行”的组织方式；论文里的探索/修复不进入我们的目标任务首试流程。

| 一手来源 | 借鉴到本页的部分 | 在这里的边界 |
| --- | --- | --- |
| [AgentDexSpan — Spanning Dexterous Manipulation via Agent-Explored Skill Bases](https://arxiv.org/abs/2612.10606), Fig. 1–2 | 把技能发现/编译和后续组合执行分开，中间用紧凑可复用技能连接。 | 普通技能提前练好，S2 在新场景组合；不声称论文结果已在此复现。 |
| [ASPIRE — Agentic /Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272), Fig. 1–3 | 用逐技能执行 trace 诊断问题，把验证过的修复积累成后续可检索技能。 | 修复进入独立开发循环；目标任务不做它的候选试跑/迭代选优。 |

出处与采用范围也保存在 [paper_sources.json](paper_sources.json)。

| Source | What was checked |
| --- | --- |
| `s2/dexharness/cap/skills/library.json` | Skill fields and availability · SHA `2d7022319292` |
| `s2/dexharness/cap/controller_policy.py` | Routing, unknown F and refusal · SHA `99f7ea42c15c` |
| `s2/dexharness/cap/api.py` | Ordinary callable signatures · SHA `e49b7ec98b5c` |
| `s2/dexharness/cap/contracts.py` | Pose and SkillResult fields · SHA `7b4c8066beb1` |
| `s2/outputs/harness_round/s0skill/tracknet/search/tn.py` | Experience/planning calls · SHA `8243a6d5e758` |
| `s2/outputs/harness_round/s0skill/tracknet/search/experience.py` | Retrieval, byte limit and evidence-only apply · SHA `525c481bdeba` |
| `s2/outputs/harness_round/s0skill/tracknet/probe/heuristic_memory.py` | Coarse heuristic construction · SHA `745feefa0b72` |
| `s2/outputs/harness_round/s0skill/tracknet/model/CURRENT_S0_CONTRACT.md` | Installed F identity, domain and measurements · SHA `481ef9f3aff1` |
| `s2/outputs/harness_round/s0skill/tracknet/model/tn_envelope_data.py` | Whole-piece label construction · SHA `16c77c909fa9` |
| `s2/outputs/harness_round/s0skill/tracknet/model/tn_v25_data.py` | Readiness measurement · SHA `c06d0c9c5032` |
| `s2/outputs/harness_round/s0skill/tracknet/motion/handoff.py` | Acquisition and precision diagnostics · SHA `7a3f68ed0d66` |
| `s2/outputs/harness_round/s0skill/tracknet/motion/motion_gen.py` | Historical finger-reference construction · SHA `58b81df335b6` |
| `s2/outputs/harness_round/s0skill/tracknet/runner/S2_PLAN.md` | Legacy stationary turn restrictions · SHA `a032f1aa6757` |
| `s0/README.md` | Current checkpoint and reference modes · SHA `24dee4b2baf1` |
| `s0/v25/source/src/wuji_mjlab/tasks/single_hand_tracking/mdp/s0_mixed.py` | Full/object reference masking · SHA `00c151ca3465` |
