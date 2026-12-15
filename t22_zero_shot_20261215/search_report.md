# t22_seal_stamp / first: abstention

No candidate was geometrically and arm-admissible. `ctx.write_chosen([], OUT)` produced an empty `chosen.json` and the pinned `experience_used.json`; no execution bundle was selected or frozen. This is bounded-search abstention, not physical impossibility.

## Public goal and complete proposed motion

The current public instruction is: “Ink the seal against the tilted pad, turn it in your fingers, and stamp squarely inside the box on the document.” The plan includes acquisition, lift, a carried-object press into the tilted inkpad, withdrawal, a free-air 45-degree in-hand turn, a carried-object downward document press, withdrawal, and return to the observed seal rest. Both presses and the turn were generated together in every scored candidate. The unused return destination is a planner choice, not a public final-placement requirement.

The only selectable object is body `seal`, public number 1. Its public STL is a 42.4 x 42.4 x 70 mm rectangular prism. The initial mesh pose points local +z downward; the assumed working face is that initially lower face. The public prism has no distinguished handle or shaft centerline, so the experience query does not claim a preserved physical shaft. The planned shape-axis direction changes from the inkpad's opposed normal to vertically down. The transverse turn is +45 degrees about mesh-local +y through material midpoint [0,0,0.01379000023] m, with a still wrist and continuous 3-second active turn, plus generated holds. It is not claimed as a validated axial-handle-roll recipe. The library's turn geometry remains explicitly unverified; no axial-roll declaration was invented to make it pass.

Inkpad body 9 has a public 60 x 60 mm working collision box with local +z normal [0.70710678,0,0.70710678] in world. Its working surface center is [-0.37666548,-0.36,0.95133452] m. The nominal ink-press material-middle endpoint adds 35 mm along that normal, while the working-face normal opposes it. The preceding anchor is another 65 mm outward. The document's collision surface is z=0.895 m. RGB plus grid place the visible printed box near (-0.392,-0.160), with approximate 65 x 70 mm visual extents; the declared stamp middle endpoint is [-0.392,-0.160,0.930] m. Printed boundaries and identification of the seal's functional face remain observational assumptions. Rest tolerance is 3 mm from the 50 mm square pedestal versus the 42.4 mm seal; that is distinct from stamping precision.

`ctx.contact_context(1)` returned available and exact public associations for the carried body and work bodies. Contacts are declared only on the inkpad press (9), document press (8), and final rest surface; there is no global contact exemption, free-hand press, hidden probe, or post-freeze correction.

## Mandatory experience lookup

Pinned digest: `dcb64172f02715916333f0b6b54b07b698cca52ddf04530e46553f166791d7ff`.

Face-direction query ID: `c52d1be00f6922cb4e9e023e208b6dff24eab2e9ad49e3e9042f2a11a312b6ce`.
Acquisition query ID: `04e5bf4e76c5f15ed56a86b103f48873bb57b3eeffba72243001c0052f9b277a`.

Both returned no recipes, execution_evidence=insufficient and scene_execution_validated=false. Collision identity was verified with a visual difference, which does not establish scene success. Retained strategies are `acquire_before_reorientation` revision 1 and `preserve_reference_context` revision 1. No compatible recipe existed to apply; there are no invented recipe/evidence IDs or success probabilities. Each proposed reference retains acquisition, settling, both presses, the turn and exit in one generated context.

## Search coverage and failures

13 candidates were logged over six sequential batches in one persistent tn process/context, one worker. `search.py` received batch1.py, batch2.py, batch3.py, batch4.py, batch5.py, batch6.py, then finish. One initial batch3 preparation had a Python syntax error before construction and was corrected without resetting the process, log, candidate count, or budget; it did not create an attempted candidate.

Declared bounds: every public usable construction grasp; acquisition along and side independently within +/-20 mm; raise 0–30 mm; settle true or false; carry height 1.08–1.16 m; pad approach gap 55–85 mm; carry speed 0.08–0.16 m/s. Tested carrier height/gap/speed were 1.10 m / 65 mm / 0.12 m/s, and settle was false. Acquisition coverage used g00 headings +179, -93, +89, -2 and -105 degrees, and g01/g02 headings -135 degrees. The -93-degree branch tested raises 0, 15 and 30 mm, then independent side offsets -20 and +20 mm at maximum raise, followed by along offsets -20 and +20 mm at side -20 mm. The final -105-degree sample used raise 30, side -20 and along -20 mm. This is discrete coverage, not exhaustive search across the declared box. Other usable headings, intermediate offsets, settle=true and carry-path variants remain untested.

Candidates 1, 5, 6, 11 and 12 had I=0, so their C was unavailable rather than zero. Candidates 2–4 and 7–10 had positive I but deterministic acquisition refusals: initially binder raise demand 33.8 mm versus a 30 mm limit, then flange/table clearance. At candidate 9 the remaining flange clearance shortfall was 0.83 mm; it was still refused. Candidate 13 changed acquisition heading, passed that earlier bottleneck, then failed finger clearance during approach carry, rows 239–278, with 15.32 mm missing at worst row 265. The library names the obstacle “thing 12 of the look” with a point near [-0.425,-0.408,0.983]; this diagnostic numbering was not used to remap contact IDs or broaden permission. Its exact diagnostic-label association is unresolved.

All candidates kept F=null, untested=true, requires_rehearsal=false and order=0. Positive arm scores ranged 0.047–0.1073, constrained mainly by approach joint-limit margin; positive I did not overcome C=0. The last candidate had C=0, I=0.0606, F=null, E=0. These are offline factors, not task-success probabilities. Generated action/turn rows and fixed-wrist checks were present, but a selected dense bundle was unavailable for final physical face/press completion verification.

Held wrist diagnostics were inspected: tested g00 paths were about 61.35 degrees with peak 69.53 deg/s; g01/g02 paths were about 55.49/55.47 degrees, with peak 58.03/39.53 deg/s. Turn proxy-point sweep varied with grasp, but neither lower sweep nor lower wrist rotation certified retention or contact.

## Timing, stopping and unresolved outcomes

Canonical start: 2026-12-15T13:28:54.338850+00:00; deadline: 2026-12-15T13:38:54.338850+00:00. Report-writing wall elapsed: 286.441 s. Final stamp follows this report and all checks.

The final tn.Log cumulative t is 49.358 s. Monotonic process active time, including import/open, mandatory queries, batch preparation, all score/log work, syntax-error handling and chosen/experience export, is 53.740766 s. Process startup through the first READY was 4.014384 s. Review/stdin waits were excluded from active time and included in planning wall time. The uninstrumented external shell/file-read/write preparation estimate is 1.0 s as recorded in active_time.json; an additional conservative 1.0 s estimate covers launcher activation and final external preparation. Thus combined active work is approximately 55.741 s plus the separately measured final report-writing subprocess. Estimates are not exact measurements and are not rewritten into candidate t values. Finishing_accounting.json records the final measured writer duration.

Stopping is the cumulative active-time admission limit: another candidate was conservatively allowed 8 s after observing individual scores up to about 5.4 s plus surrounding preparation/finishing. That allowance no longer fits under the 60 s cap. The remaining wall time and untested combinations do not authorize a budget reset. There were no resource refusals or native outcomes.

Skipped: no implementation/history/judge/evaluation/snapshot inspection, no rehearsal, simulator, S0, native execution, freeze or reservation. Physical acquisition, retained tilt, face alignment, ink transfer, square stamping, forces, tracking and stable release remain unknown. No forbidden information was observed.
