Ordinary public-interface audit — 2026-12-16

Finding and fix

The hybrid production reference omitted the canonical live attribute-versus-mapping access paragraph. contracts.render_type_reference already carried that rule; controller_policy.tool_reference had its own neutral field-layout loop and skipped it. This is a shared production-documentation gap, not a missing Pose return implementation.

At root's follow-up authorization, extracted the exact existing paragraph to contracts.PROGRAM_VALUE_ACCESS and included it in the hybrid reference. The legacy/full renderer still emits exactly the same paragraph in the same position. No types, constructors, tool names, schemas, runtime conversions, or skill behavior were added or changed.

Evidence

- api.py:7670-7766: plan_grasp_scripted returns DexPlanResult and documents the three nominal fields as Pose contracts; success stores existing live Pose values in diagnostics.
- controller_policy.py:140: nominal_terminal_pose (Pose) was already explicit. tests/test_grasp_preview.py:160-185 already checks the live sandbox value is C.Pose. Adding a second wrapper or new pose type would be redundant.
- contracts.py:2814-2835: DexPlanResult.diagnostics remains Mapping[str, object]. Its per-key nominal fields are documented prose, not a machine-readable nested schema. Pose is a frozen dataclass with position/quaternion_wxyz/frame attributes (contracts.py:922).
- registry.py:433-451,522-542: ToolRegistry preserves inspect.Signature and validates annotation/docstring presence, not full nested return schemas or usage type checking. Signature text alone cannot show how Mapping[str, object] values are accessed.
- runtime.py:968-988 and contracts.py:657-678: public_view preserves typed contracts; it does not serialize live Python results into dictionaries. Runtime execution catches invalid attribute access after the offending fragment runs.
- agent/replies.py:205-209 renders Pose as a JSON object; artifacts.py:398-405 serializes dataclasses with $type, and load_call_output at :1006 explicitly returns recorded contracts as dictionaries. Those display/record representations differ from live program values.
- Namespace and related historical type mechanics are already in the production reference: global callables/no ctx (:105), math-only/no np (:106), array arithmetic (:113), constructors (:128), and solve_ik versus move_to_pose hand annotations covered by the existing test. No redundant namespace wrapper is needed.

Exact change scope and callers

1. s2/dexharness/cap/contracts.py:3381: moved the existing paragraph unchanged into PROGRAM_VALUE_ACCESS; render_type_reference at :3418 uses it. This also reaches ToolRegistry.render_docs and the legacy run.tool_reference caller without changing their rendered output.
2. s2/dexharness/cap/controller_policy.py:131-133: inserted the shared paragraph before the existing field layout. All existing layout types, constructors, signatures, skill library rows and guidance stay as before.
3. s2/dexharness/cap/tests/test_controller_policy.py:157-177: added a two-policy regression against the production reference generators. It also executes mapping access followed by Pose attribute reads in ProgramExecutor with the existing no-motion fixture, asserting no execute/bind calls.

Production emission is run.py:1542-1546, which chooses controller_policy.tool_reference for hybrid and run.tool_reference for legacy and writes source/tool-api.md. The source skill library requires no change; it specifies applicability and controller routing, not Python return representation. No config, fixture, frozen reference, historical source/tool-api.md, or provenance pin was rewritten.

Validation

Before patch: registry/controller-policy/grasp-preview suites, 176 passed.
After patch: PYTHONDONTWRITEBYTECODE=1 .pixi/envs/default/bin/python -B -m pytest -q -p no:cacheprovider s2/dexharness/cap/tests/test_registry.py s2/dexharness/cap/tests/test_controller_policy.py s2/dexharness/cap/tests/test_grasp_preview.py s2/dexharness/cap/tests/test_contracts.py
Result: 423 passed in 1.59 seconds. Existing scripted fixtures only; no native simulation, probe, task rerun, network or git operation.

Limits and boundary disclosure

This is a contract-export fix, not static type inference: a future planner can still write an invalid Pose.get call and receive AttributeError. The t50 first attempt remains unchanged and classified as the existing operator/schema failure; no physical improvement or task success is claimed. Closed-round artifacts were not repaired or reopened.

Accidental exposure: while disambiguating the two registry.py files, I opened s2/dexharness/registry.py, the unrelated legacy verb registry, which contains grader names and acceptance-criterion text/thresholds. I immediately reported this to root, did not follow its references, and did not use that material in the fix or planner guidance. No judge implementation, task.json, evaluation directory, task_snapshot, or private record channel was opened. Root will retain this disclosure in the operator failure log.
