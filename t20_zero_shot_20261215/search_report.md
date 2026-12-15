# t20_sink_plug — first attempt, offline abstention

The complete requested effect is: fit the plug into the drain beneath the drying shelf so water collects in the basin, turning it cap-up in the fingers while reaching beneath the shelf. No complete candidate was admitted. The library generated `chosen.json` with an empty list and its own `experience_used.json`; there is no selected bundle and no native execution to authorize.

## Observation and intended complete motion

The sealed collision observation identifies the carried plug as number 1, body `plug`, mesh `gt/plug.stl`, with material midpoint approximately (-0.375, -0.425, 0.937998) m. The inspected binary STL has 1,024 triangles and a symmetric cylindrical shape: radius 30 mm, local-z height 42.4 mm, rounded 0.5 mm rim bands. Its cylinder axis is approximately world +y. The intended face change makes local +z point world +z using a positive 90-degree in-hand turn about the local x diameter through (0,0,0). There is no handle/shaft whose direction must be preserved; the cylinder/cap direction changes. This is a diametric reorientation, not a claimed handle-axis roll.

The two circular faces are indistinguishable in the public mesh/image. Local +z as the cap is an explicit unverified semantic assumption. No physical-axis/working-face `axial_roll` contract was fabricated; the score correctly reports turn geometry unverified. A final reference alone would still need to establish the requested cap direction before any selection.

Contact context for carried number 1 was available. Public basin body 28 is centered at (-0.4,-0.17,0.89) m. Its six symmetric central collision mesh parts support a provisional drain center (-0.4,-0.17) and a support near z=0.9201 m. Their conservative boxes do not establish an exact opening or seal. The nominal cap-up rest midpoint is (-0.4,-0.17,0.9413) m. The provisional 3 mm tolerance compares the central parts' approximately 33 mm radial reach against the plug's 30 mm radius; it is not a verified physical sealing tolerance. Body 33 is the drying shelf: horizontal top box x=[-0.475,-0.285], y=[-0.22,-0.06], z=[1.012,1.024] m, with an east support. This motivates a west-side approach below the shelf. `joints.json` declares no articulated scene joints.

The complete nominal transport acquires the plug on its stand, lifts above the basin lip, approaches the open west side, lowers below the shelf, performs the full in-hand 90-degree turn with a still wrist, carries to the drain center, then descends and releases with `release_form="sink"`. No press/push substitute, omitted turn, alternate object, or partial transport was selected.

## Pinned experience

Memory digest: `dcb64172f02715916333f0b6b54b07b698cca52ddf04530e46553f166791d7ff`.

The face-direction query ID is `91bff74d00d9076fe0d8e290bb3afed05297b94300dc58460664f293b16b81c4`; the fallback acquisition query ID is `0b2abe3c147dae3bdcb3a25590a073c28b42dc6834c7e3af873d24a4d95d035d`. Both returned no compatible recipe and insufficient execution evidence. The scene mesh correspondence was unverified; the no-shaft face query also did not match a preserved-shaft axial strategy. Returned generic strategy IDs were `acquire_before_reorientation` revision 1 and `preserve_reference_context` revision 1. No recipe application was possible, no source recording was overridden, and no historical success rate was treated as current F.

## Declared bounds and tested coverage

Declared bounds remain in `plan.json`: usable public grasps; independent acquisition along/side offsets each -20 to +20 mm; persistent raise 0–30 mm; west approach x -0.525 to -0.500 m, entry y -0.19 to -0.15 m, upper approach y -0.30 to -0.25 m; upper carry z 1.06–1.12 m, entry z 0.970–0.990 m; turn position x -0.460 to -0.440 m, y -0.18 to -0.16 m, z 0.958–0.970 m; continuous still-wrist 90 degrees, 1–3 cycles, 2–6 seconds/cycle; carry speed 0.08–0.14 m/s; grasp scaling 1.0–2.2; final placement within 3 mm of the nominal drain midpoint with cap up.

Two candidates were attempted and logged in one context/process, one scoring worker, with separate log spans closed during review. Both used g04.p+090, zero acquisition offsets/raise, 1.6 grasp scale, 0.1 m/s carry, and one continuous four-second 90-degree turn. The second changed the turn entry from the final drain column to x=-0.455 m, leaving an explicit post-turn approach before descent. No other grasp or independent offset/raise combination was scored. This is limited coverage, not evidence that all admissible alternatives fail.

1. Candidate 1 refused construction: the selected stop row 580 was 5.230767 mm from K5's entry anchor versus the 2 mm gate. It has no C/I result.
2. Candidate 2 built the whole reference but had C=0, I=0.7613, F=null, E=0, order=0 under `C x I (no model: F is None)`. The acquisition binder needed a 45 mm raise versus its 30 mm allowance. The offending acquisition body was the wrist flange against the table support; the contact/lift interval included 388 rows short of clearance, with approximately -30.01 mm least room. Later carry changes cannot cure that acquisition-relative refusal. K7 also missed its prescribed position by 6.82 mm. The arm diagnostic was joint 5 speed 0.68 rad/s in contact, 24% of its limit; it was not an arm infeasibility certificate. The full reasons also retained current-S0 unvalidated status and unverified turn geometry. The commanded held-wrist path was 14.62 degrees with 12.91-degree excursion and 12.74 degrees/s peak rate. These are reference diagnostics, not tracking or retention measurements.

The second candidate's paired turn occupied scene rows 712–1011 with 1 s holds around the 4 s active interval. Its material-point proxy sweep reached 60.61 mm and 31.56 mm/s; this is the entry wrist-origin proxy, not measured contact. No admitted dense reference was saved or selected, so cap alignment, completed acquisition, real turn, loaded delivery, sealing, retention, stable release, and water collection all remain unobserved.

## Timing and stopping

The canonical planning reservation began 2026-12-15T13:06:36.337036+00:00 and ends 2026-12-15T13:16:36.337036+00:00. It was not reset or extended. Candidate limit 64; attempted 2. Active limit 60 s; measured process-active time through library `write_chosen` is 47.431741 s. This includes imports/context, experience lookup, preparation, scoring, logging, and generated-file finishing, excluding stdin review waits. The final library log t is 22.981; log time alone is not the total active time.

Earlier standalone public-inspection and wrapper work was not directly metered. A separate conservative 5.000 s allowance was charged, giving 52.431741 s before the final report/marker pass. That allowance is explicitly estimated/unverified; this is not a fully verified total-active-time measurement. Final report/validation time is separately measured in `finalization_timing.json`, with a 1.000 s charged reserve covering its short unmetered wrapper/marker tail. Total charged time is therefore approximately 53.431741 s if that final pass remains below one second; the finalization receipt records any larger charge.

The last full candidate phase cost 19.4305 s. Only 10.7186 s remained before library finishing, so another comparable full C/IK check could not fit the original cap with a finishing reserve. Search stopped for that budget limit. No intermediate `clear=False` result was retained, no resource refusal was treated as motion infeasibility, and no extra candidate or native work followed the stop. The initial available RAM check reported 45,356,544 KiB, above the 14 GiB floor; no simulator or policy/GPU rollout was launched.

## Limits and provenance

Only the named public briefs, current sealed observation, public documented API outputs/signatures, pinned memory, and this attempt's own files informed this attempt. No implementation body/docstring, task folder, judged/private/evaluation channel, old attempt, historical card/cache, or other agent's scratch was inspected. No native simulation, rehearsal, policy execution, child agent, or backend change occurred. The canonical candidate, empty chosen, and experience files are library-generated and were not manually edited.

Skipped/unverified: further grasp/offset/path coverage and all physical execution. The refusal is construction/geometric evidence for two samples only; task feasibility and success remain unknown.
