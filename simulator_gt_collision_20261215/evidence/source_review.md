# Independent body source review

Approved for integration within this source-only scope. No blocker found in the sealed profile-source, precheck, RF target, and clearance-target delta. This is not native or physical qualification.

Reviewed patch SHA256: `a9df0abaeef4b331a5ee1916af496582beda0307a3ba928e0b94eefb8a5416ee`.

Reviewed manifest SHA256: `5e8ae585d79805c7ae56b2b15d4833bd52376869eb9e76b6023faeb39adea42b`.

Reviewed author report SHA256: `c516ce532275ea32221e133fb96cd48845ad62451134a646d7c32465eb76edbc`.

Exact owned-file, dependency, and baseline hashes are recorded in `REVIEWED.json` (SHA256 `fe2394e56816edc02b5e8adc45d638e173afc48529e010597b2ce12e0d82cfc0`). Copies of the five reviewed files are under `source/`.

## Findings

- `profile_source._body_binding` validates the LOOK catalog and declared body/pose, located body metadata, public number, and geometry cloud identity. Decoded foreign and excluded box arrays must equal the producer's exact `partition(snapshot, body_ref)` result; owner ID lists, domain, launch, snapshot and compiled-geometry identity are checked. World stats receive their own canonical hash because the existing world digest does not seal them. Source creation, sealed-source admission, and C receipt validation all invoke this check.
- `_decode_same_run` copies the target cloud from the validated producer catalog. `clear_score.body_geometry_points` checks cloud finiteness, shape, byte hash, body ownership and snapshot against the selected world. Both `thing_points_corners` (including clearance and direct binder callers) and `rf.target_of` use those exact points. `rf.use_points` avoids the depth-only erosion in this mode. It does not substitute aggregate body-box corners or change the foreign world partition.
- Body-mode source selection uses the declared body and exact variant; K1 is a consistency check on that selection. There is no nearest-body alternative. The original matcher remains in the ordinary branch. `PC.is_current` admits only validated explicit stride-32 profiles, so the old same-run ordinary profile requirement is preserved while admitting the explicit body mode.
- Precheck validates the actual `rows['thing']` schedule with `require_object_sweep` before any collision scoring. A missing, malformed, or out-of-domain schedule clears the scene and prevents scoring; it does not supply a positive C. Successful results retain the returned sweep receipt. This complements the independently reviewed save/fresh-executor sweep checks; it does not replace them.
- Existing source normal-close, initial observation, runtime/profile, provider-call ordering, regular-path, payload, source-file and receipt checks remain. The ordinary look, depth target, matching, binder/planner/tick verdict, collision and contact logic are unchanged outside the explicit mode branches. No new collision waiver or foreign-occupancy deletion is introduced here.

## Checks and limits

Read the complete sealed patch, all seven new focused test cases, and exact production caller context in `profile_source.py`, `precheck.py`, `rf.py`, `clear_score.py`, and the profile validator. Verified patch/report/owned-source/dependency hashes, checked baseline hashes and parsed all five owned Python files. The RF and clearance baselines were verified from their exact named live files because the integration stage did not contain those two baseline copies; no live file was changed.

The author's seven focused synthetic tests were not repeated, as requested. Their actual-method tests cover body-number/index separation, partition/stats/pose tampering, ordinary matching, precheck sweep refusal, and exact multi-geom provider/binder/clearance cloud bytes. No additional functional test was warranted by an unresolved finding. One initial packaging check stopped on the missing staged RF baseline; the corrected read-only check used its exact named live baseline and passed.

No native/model/IK/scene/renderer execution, task data, attempt history, live source edit, or producer mutation occurred. All Python used `PYTHONDONTWRITEBYTECODE=1`, `-B`, and a pre-import suppression assertion. Native observer/executor parity, launcher cleanup and physical behavior remain outside this delta's approval.
