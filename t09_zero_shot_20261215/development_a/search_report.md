# t09_valve_key — development abstention

No first choice. `tn.Context.write_chosen([], OUT)` generated the empty chosen file and preserved the experience log. Neither candidate passed offline admission before the isolation incident below. No policy, scene, simulator, rehearsal, freeze, or native execution was started. The retained Context/process was closed cleanly. This development attempt cannot replace any first-attempt result.

## Public goal and proposed geometry

The instruction is to fully open the tap using the valve key, about three full turns, fill the bucket, and release the key. Object 4 is the loose red cylinder; its public STL has 512 triangles, radius 25 mm, own z endcaps at -0.02121 and 0.04879 m. The physical shaft follows own z through the cap center. Its observed shaft points approximately along world +y; the proposed acquisition/carry changes it to world +z. The proposed turn then preserves that vertical shaft and the line through the bottom-cap pivot [0,0,-0.02121] in the tool frame. The bottom working face is own -z, requested world -z before and after the turn. The public mesh resolves no asymmetric torque-engagement feature; treating its bottom cap as the working feature is an explicit unvalidated assumption.

The tap hinge `tap_valve` has public anchor [-0.3,-0.24,1.19], axis +z, and range 0–1080 degrees, initially zero. Its linked internal gate moves 2 mm per full turn. The rotor itself stays on its fixed anchor; no tool axial feed was proposed. The bucket is visibly below the spout, but water flow, filling time, coupling activation and achieved fill are unobserved.

The complete nominal plan preserves acquisition, lift, vertical alignment, bounded engagement, +1080-degree turn, withdrawal, table return and release. It uses 12 strokes of 90 degrees, 2 seconds per cycle, an explicitly still wrist, and ordinary `release_form="sink"`. Contact names public world component 0 because the observed tap part 8 is explicitly labelled part 2/3 of object 0; it retains the rotor's local work patch rather than granting whole-component contact. The local tool box is [0,0,-0.01721,0.025,0.025,0.004]; work box [-0.3,-0.24,1.187,0.026,0.026,0.0034], outward normal +z, penetration cap 0.004 m. Final nominal middle is the original x/y at z=0.925 on table z=0.89; the 30 mm placement tolerance reflects the public release-only requirement and clear original support region.

## Experience and evidence

Pinned memory digest: `4519f52df7bb5bfeb319a9c57053a1ad89bff3625b004a373295d9ac50bb986b`.

- Requested-effect query: `c4b850e1720021d3d5a2e5e1b154e99292a7e50dbca3a5899a2cbee4ddc8a40b`; kind shaft_direction, changed horizontal-to-vertical shaft, loaded use.
- Acquisition-only query: `d07e94f450620a724caeb11fa0dda04ea4c44f8ef856541737314025832240d9`; kind acquire, unloaded initial pickup.
- Strategy IDs returned: `acquire_before_reorientation`, `preserve_reference_context`.
- Both queries returned no compatible recipe and insufficient execution evidence: exact scene mesh correspondence was unresolved because of unsupported child/nonmesh geometry. There is no selected recipe/evidence ID, no applied experience prefix and no invented binding. The complete continuous acquisition/reference context was retained in the constructed candidates.
- Public contact context was available, carried number 4, world digest `a8ca4be9e6d0f4439c95ec2e327eae493c8ce319b02d9a9e3534585536a4f0f2`. No other observation was substituted.

## Search, coverage and diagnostics

One retained `tn.open(LOOK)` process, one closed Log batch, two candidates, zero child workers. All original candidate rows and receipts remain unchanged. All attempts used the same nominal contact, axis, pivot, +1080-degree goal and complete suffix. Both used carry speed 0.12 m/s and mean turn-rate rule 45 deg/s, baseline acquisition offsets and the sink release.

| Candidate | Grasp | C | I | F | Outcome |
| --- | --- | --- | --- | --- | --- |
| 1 | g00.p-135 | 0 | 0.0804 | unknown | Acquisition binder required 45.9 mm raise where 30 mm is allowed; planner additionally refused an explicitly unobserved tool-sweep intersection at interval 349, box 87; K6 missed by 2.62 mm. |
| 2 | g02.p-090 | not checked | 0 | unknown | No arm posture for the first acquisition wrist pose; best residual 9 mm / 6 degrees. |

All failing stages in `tn.brief(score)["reasons"]` and candidate 1's complete reasons were reviewed before the incident. Candidate 1's arm joint 6 was only 0.0404 rad from its limit at approach row 0. Candidate 2's reach failure belonged to approach row 0. F remained null with `requires_rehearsal=false`; native acquisition, torque transfer, retained turn, fill and stable exit were never predicted as successful.

The generated axial-geometry checks passed for these refused references. That establishes only the commanded axis/face geometry. Held scene wrist paths were 100.469 and 100.756 degrees, excursions 90.300 and 90.162 degrees, peak rates 55.804 and 65.521 deg/s. These are reference diagnostics, not current-S0 delivery evidence.

Declared bounds in plan.json included all eight offered recordings and yaw -180 to 180 degrees; acquisition along offset -40 to +20 mm, side -30 to +30 mm, persistent raise 0–40 mm; carry heights 1.26–1.34 m; permitted carry headings; 1 mm axial engagement adjustment; acquisition time scale 1–2.2; carry speed 0.08–0.18 m/s; 2–4 seconds per cycle and supported still/ratchet profiles; final 30 mm center region. Actual coverage was only the two baseline grasps above. Acquisition-relative offsets, alternate permitted headings, profiles, carry heights and most recordings remain untested. In particular, the binder failure was not addressed by a suffix-only edit. Stopping is not evidence that the remaining declared space is infeasible.

## Time and stopping reason

Measured search-process startup/preparation: 4.162413 s. Closed batch active time: 9.906841 s. Bundle-choice writing and Context cleanup: 0.186913 s. Known cumulative search-process active time: 14.256166 s. Search-process wall time including closed-log review/stdin waits: 86.412316 s. Log `t` excludes review waits and is not presented as the whole active meter.

External initial documentation/geometry inspection, plan/script authoring commands and review commands were not fully instrumented from the start, so their aggregate active cost and the exact all-command cumulative active total remain unknown. No zero or invented numerical allowance is substituted. The final report/self-check command is separately measured in `finalization_accounting.json`. The known process total is below the 60 s cap; this is not a certification of a complete exact active-time meter. Two of 64 candidate slots were used. The planning window began at 2026-12-15T08:27:41.295932Z and the deadline was 08:37:41Z; the finalization receipt records wall time independently.

Planning stopped because the public-input isolation contract was compromised, before any more candidates, reconstruction or selection. It did not stop because a small fixed list proved infeasibility. Root was informed immediately and instructed clean closure with no resume or retry.

## Isolation incident and procedural disclosure

The following unintended source-search command searched `runner/` recursively, rather than only named source files:

```sh
RUNNER_ATTEMPT_DIR=/home/jimmy/workspace/wuji-rl-gmt/s2/outputs/harness_round/s0skill/tracknet/runner/attempts/t09_valve_key/pbatch_clock_20261215_a RUNNER_LOOK_DIR=/home/jimmy/workspace/wuji-rl-gmt/s2/outputs/harness_round/s0skill/tracknet/gap/t09_first_attempt_20261215/look_current TN_EXPERIENCE_MANIFEST=/home/jimmy/workspace/wuji-rl-gmt/s2/outputs/harness_round/s0skill/tracknet/atlas/experience/4519f52df7bb5bfeb319a9c57053a1ad89bff3625b004a373295d9ac50bb986b/manifest.json rg -n 'tool sweep intersects explicitly unobserved|unobserved geometry' s2/outputs/harness_round/s0skill/tracknet/clear s2/outputs/harness_round/s0skill/tracknet/motion s2/outputs/harness_round/s0skill/tracknet/runner
```

The returned output visibly included the prohibited path `s2/outputs/harness_round/s0skill/tracknet/runner/attempts/t09_valve_key/pfirst/candidates.jsonl`, including candidate-log rows. Content category: another attempt's parameters and offline geometry/arm/reference diagnostic records. No values from that prior attempt are copied here or used to continue this search. The tool output was truncated, so the complete matched-path set is unknown and was not investigated further. The same output also included this attempt's own score/log and permitted source/test/documentation paths. No judge/private file was opened. The exposure still invalidates a public-only blind-planning claim.

The first start marker was accidentally written as `s2_started` and then corrected to required `s2_started.txt` before observation/planning. The temporary misnamed marker was removed. Required finished timestamp is written last. No shared source was changed.

No native success claim, current-S0 probability, or selected bundle is produced. The remaining physical feasibility is unknown.
