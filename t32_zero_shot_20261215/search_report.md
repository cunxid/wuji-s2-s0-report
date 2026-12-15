# t32_umbrella_stand FIRST offline search

Abstention: `ctx.write_chosen([], OUT)` produced `chosen.json` with no candidate. No bundle was exported, frozen or executed. This is a finite-search result, not a claim of physical impossibility. No unsupported backend or partial sequence replaced the goal; `NO_PLAN` is not used because the complete requested sequence was representable, but unadmitted.

## Goal and observed geometry

The exact public instruction is: “Put the umbrella into the stand beneath the console. Feed it in from the side, turn it in your fingers, and lower one end into the stand.” Object 1 is the folded umbrella, with its full copied mesh and body identity. Its STL bounds are ±20 mm in own x/y and ±125 mm in own z. Initial shaft direction is approximately world -y. The finite manifest-listed appearance sheet identifies the black handle toward own +z and the opposite end as the proposed inserted end. Appearance coverage remains six finite source views, not hidden-face observation.

The sealed contact catalog identifies stand 7 and console 8. Console underside is z=1.160 m and its open side is -x; its y throat spans approximately -0.195 to +0.035 m between inner wall faces. The stand rim reaches about 1.031 m; the explicit center support box reaches z=0.896 m. Conservative stand part boxes, their mesh-local AABBs, head RGB/depth/marked view, grid and joints (no movable joints) were consulted. A body bounding box alone does not certify an opening.

The shaft direction must change. The plan declares one transverse -70° in-hand pitch about own x through own [0,0,0], with a still wrist, one continuous 4 s cycle, and full acquisition, side entry, subsequent lowering and sink release. This center is a candidate grip-centered pivot on the cylindrical shaft, not a measured contact centroid or an axial-roll claim. The public axial-roll face-direction validator does not qualify this shaft-changing turn; `turn_geometry` remains unverified. No working-face normal is required by this task. `with_grasp` supplies every wrist; no wrist or reference stream was hand-edited. The nominal material-middle goal is {'name': 'K8', 'x': -0.2827525179157086, 'y': -0.08, 'z': 1.020301980464752, 'heading_deg': -90, 'axis': [-1, 0, 0]}, with 8 mm tolerance and explicit set-down. Actual support, opening passage, release and stable exit remain unverified.

## Pinned experience

Memory digest: `fd568a3ecba125ecc32f48ac8c8f96d11b4664ea26fa17d97f9f2d8a8b04165d`. Manifest SHA256: `d25c76b120d2baffeb7143b924a32d849f552b4f5fa463e887a5d25fbc3bd776`.

- Shaft-direction query: `0518a2dc1102f803e8b181bdc09a373cab59dbe76e1e4f9c3bd8943edab982ed`.
- Acquisition fallback query: `90091e00471a62841b3c104390fc259131bf6071b2939d0f425c3d9520586897`.
- Returned strategy IDs: `acquire_before_reorientation`, `preserve_reference_context`.
- No compatible recipe IDs or evidence IDs were returned; no recipe application was possible. Both queries report unverified scene mesh correspondence and insufficient execution evidence. No alternate historical source was read. The library-generated `experience_used.json` is intact.

## Search coverage and findings

Twenty complete candidates in ten bounded batches, one persistent `tn` context and one in-process scoring worker. Every candidate/refusal is retained by `tn.Log`; batches were closed during external review, then appended without resetting counters or time. All generated wrist constraints passed. Seventeen candidates were refused for arm reach in carry and three at the initial approach. Every score has I=0, C=null (not asked after arm refusal), F=null and deterministic order=0. No candidate received geometric admission; no actual acquisition, in-hand turn, retention or placement outcome was observed.

Tested grasp IDs: g00.p-126, g00.p+054, g01.p-126, g02.p-126, g00.p-120, g00.p-150, g00.p-090, g00.p-060, g00.p+180. A public 30° enumeration was queried; untested entries remain unqualified. Path adaptations followed carry-reach failures: outer x -0.48/-0.42/-0.40 m; pre-entry x -0.48/-0.42/-0.34/-0.32 m, z 1.08/1.02/1.00 m; pre-heading 0/-90/-60/-45°. Carry headings -90/-60/-45° were compared without changing the -70° finger turn or target center. Independent acquisition-relative coverage included along -40/0/+40 mm, side -30/0/+30 mm, raise 0/40 mm (settle false), and a combined along=-40/side=-30 case. Both default and `start='best'` arm initialization were tested. Carry speed stayed 0.06 m/s; grasp scale stayed 1.4; the full turn and sink suffix remained intact.

The latest `plan.json.free` retains the declared bounds. Early failures concerned carry or approach, so entry x/z and the final goal were not swept indiscriminately. Untested coverage includes the remaining enumerated grasps, continuous offset combinations, alternate timing, settle true, entry height/x ranges, and other valid path/turn configurations. This search does not exhaust those spaces. Reducing carrier rotation lowered the held-wrist path from about 91° to 46° and excursion from about 87° to 42°, but did not remove arm refusal; commanded rotation is not measured S0 capability.

## Timing and stopping

Original operator start: 2026-12-15T16:43:26.653040+00:00; immutable deadline: 2026-12-15T16:53:26.653040Z. Actual first written marker: 2026-12-15T16:43:44.193381+00:00. The original 600 s wall / 60 s active / 64 candidate / one worker caps were never reset.

Measured search-process active subtotal including import/startup, candidate preparation/scoring/logging and `write_chosen`: 45.745073 s. Startup is 4.543814 s and is already included. Last library cumulative batch t: 40.517 s (a lower bound; not an extra additive charge). Separately measured initial observation preparation: 1.058716 s. Final artifact assembly/verification is separately measured in `timing.json`. An additional estimated 10.0 s allowance covers unmetered brief/tool preparation and external finishing work. These are lower bounds plus an estimate, **not an exact certification of complete active time**. At the report the canonical wall elapsed is 440.578 s; review waits count toward wall time. No measured overrun is known, and the estimate is below 60 s; residual accounting uncertainty remains explicit.

The search stopped after its 20th refusal at the conservative active admission reserve. It did not stop merely because an initial list ended. Further relevant combinations remain, but another scoring batch could consume the reserved preparation/finishing allowance. No resource refusal occurred. All source access stayed within the named neutral briefs, exact sealed LOOK, documented API calls/signatures and pinned memory. No implementation body, hidden task definition, judge/evaluation, old attempt, native scene, rehearsal, policy rollout or outcome was inspected. No terminal touch was requested.

## Deliverables and verification

`plan.json`, self-contained `search.py`, `candidates.jsonl`, library `chosen.json`, library `experience_used.json`, `search_report.md`, `timing.json`, and the two timestamp markers are the deliverables. The original interactive driver, final construction helper and exact batch list preserve how the persistent session was driven. The final self-contained script embeds that construction and batch list, refuses existing nonempty/spent output, and was syntax-checked without replaying any candidate. Assertions checked all 20 preserved rows, empty chosen, two memory queries, no applications, fixed wrists, unknown F and complete declared motion/set-down. No bundle is expected for an empty selection.

Skipped: native execution, rehearsal and exhaustive parameter coverage. Risk: C and physical task completion are unknown; arm refusals establish only the tested references' offline non-admission.
