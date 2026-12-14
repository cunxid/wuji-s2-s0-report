# r16 grasp phase diagnostic — 2026-12-14

One approved run, driver exit0,262 recorded ticks (closure213 +lift49). No native exception/cleanup/evidence error. Backend qualified; all five policy counters zero at start/end, no engine/binding,0 policy-driven ticks. Actual r16 covered model SHA ab16a255f6cd69b68b2d34674b19f0a921a2bd39ce47254ce2c03362f6a6221f,21 covers,train+step/table,.005s×4.

Closure at tick213: grasp_scripted(lift_m=0.0) returned ok=true,verified=null,held=unknown. Public perception found182 points in the hand volume, all connected to support; it retained a carried prior with0 fresh held-object points. All five fingers were loaded (2.46–3.89N), and the old target place was16.98% visible. A supported closure is expected; it is not evidence of a failed pickup.

Lift at tick262:49 rows,linear,no fallback,no contact escape. Measured palm rise39.701764mm; endpoint error0.316259mm. Raw API pose verification=true and held=yes, with259 fresh depth points,61.6% hand-volume visibility,5 loaded fingers (1.01–2.82N),0 support-connected points,lowest visible point33.393mm above the public support. Underside remains hidden; the original place is only0.9434% visible. Exact right palm pose,20 measured/commanded finger joints,5 force estimates and RGB-D are saved at both boundaries.

This supplies endpoint evidence that the default covered-hand closure can raise visible object points through the first40mm lift. No settling/rest,hold,carry,set-down or visibility recovery ran, so durable retention remains untested. The preceding310-tick atomic grasp included a rest; the earlier150mm observation lift used free-path fallback. Those unknowns and later loss remain separate. The new no-lift grasp also changes target-exclusion handling and is not an exact replay of the atomic sequence.

Original closure verdict remains unknown. Both stages observation-only,verified_skills=[],effect_verification=null,downstream withheld. No full task or general grasp qualification. Public PNGs at213/262 show orange surfaces among fingers with the old location hidden; height/load figures above come from public API measurements.

85 installed focused tests passed against frozen r16, no native imports in tests. Approved install manifest SHA dae4b2bcdbd47ef1d44a7a6b47abb3467051f74cbfb3fa4882fc597c6ff8d37c. Archive: /home/jimmy/workspace/wuji-rl-gmt/s2/outputs/harness_round/s0skill/attic/grasp_phases_before_20261214T083131Z.

Raw: /home/jimmy/workspace/wuji-rl-gmt/s2/outputs/harness_round/s0skill/tracknet/gap/link64_scripted_qualification/runs/r16_grasp_phases_pa04_01/qualification.json
Raw SHA: 16a8f045b15f515121836f80e72db702832bb94c607e3a3fcd13c10b838e9fa6
Driver SHA: 1e5b849085497233199c7af5eb3d089e4982269f9bff38cfc87a814cae66ae45
Profile SHA: 28edd86b35f14fdf792a87698e57302a43b79f4f74be2806c4c5a207e84e8f93
Release digest: 27e5a80b18ef3cae29209dc30aa3f299d4067dc7e84cb318a064a8f744bcb288

One receipt-generation command initially failed to parse a non-ASCII bytes literal, before executing any writes; corrected without rerunning physics. Retained receipt_attempt01.json. No further native/source change. STATUS/publication left to root.
