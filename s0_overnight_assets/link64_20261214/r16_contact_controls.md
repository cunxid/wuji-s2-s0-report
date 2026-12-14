# r16 contact controls — 2026-12-14 07:39 UTC

Three fresh nominal controls ran once each on public `pa04_cube42/scene.xml`, through immutable `r16_link64_coverplan` and the unchanged installed no-S0 profile. They added864 recorded native ticks. All three independently qualified the unbound backend; none added a verified contact skill.

| Label | Ticks | Public outcome |
|---|---:|---|
| `r16_slide_pa04_01` |403|ok=true, verification unknown. 30mm stroke completed without stroke-guard stop; target shift/change unknown because0% of its surroundings were comparable under arm occlusion.|
| `r16_press_pa04_01` |151|ok=true, verification unknown. 5mm press,0 guard touches. Comparable surroundings99.9369%; target shift0.246672mm, target_moved=false, target_changed=false; index force0.000609158N.|
| `r16_grasp_place_pa04_01` |310|ok=true, verification unknown, maybe held after40mm lift. Grip loaded and263 points seen in hand, but only2.2013% of original target place visible. Hold and set-down were not attempted.|

Each session perceived exactly one object. Each reported all five S0 counters zero at start and close, no policy engine or binding, and zero policy-driven ticks. Each used21 actual training-cover geoms, train+step/table,0.005s×4 stepping. Covered robot XML SHA `ab16a255f6cd69b68b2d34674b19f0a921a2bd39ce47254ce2c03362f6a6221f`; immutable release digest `27e5a80b18ef3cae29209dc30aa3f299d4067dc7e84cb318a064a8f744bcb288`. Current scene identity remains `92910591758e7a057a7143a354772c87b0f0893e6c2c66a691338f9db38fd6cb`; this qualifier validates the release/source/model receipts rather than recomputing the predictor identity.

Driver SHA `010b66c328870a3509af0240ac45b6f61bb05d0eaf0ac5849658aad11dea8164`; profile SHA `5c58efbd5f410416ca045fadeaffa456b42bd0c7a24440bf271182731ae5a5c4`; scene SHA `0947ad4133071924cd81ada45006d0714a17cb15fc4cc73a8d4cca8c1c3f4cc1`. Resource guard14336MiB RAM/8192MiB GPU and the absolute driver-owned chain lock were used for each run. No source/threshold/contact-policy adjustment, repeat, native error or close/evidence error.

Raw reports and public observations remain in their three labelled `runs/` folders. `R16_CONTACT_QUALIFICATION.json` preserves public stage measurements, identities and report hashes. All three unknown results were appended to `../S0_TRACKING_FAILURES.md`; existing evidence is retained. No rendering, task/judge access, benchmark edits, loaded-hold qualification, placement success or benchmark task pass is claimed.
