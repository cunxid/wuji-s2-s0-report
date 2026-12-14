# Current r16 scripted observation recovery

Three distinct, once-run diagnostics are retained. Every original slide ended at tick403 with ok=true but unknown verification, because0 of2674 target-region pixels could be compared. None is a verified slide/contact skill or benchmark pass.

| Fresh label | Ticks | Recovery outcome |
|---|---:|---|
| r16_slide_reobserve_pa04_01 |403|Driver omitted required Pose.frame; exited1 before recovery. This is a tooling failure, not an observation-recovery result.|
| r16_slide_reobserve_pa04_02 |435|Fixed constructor; strict30mm rise executed32ticks, pose error0.3523mm. Two remembered estimates, no fresh object. Original view comparison still0/2674pixels.|
| r16_slide_clear_view_pa04_01 |489|Existing clear_view executed86ticks and passed; pose error0.42414mm. Robot image share6.1898%→1.8045%. escaped_from_touch=false explicitly; only a clear_view segment. One fresh object observed.|

The clear_view result is useful new observation. Its raw perceived center delta versus the initial target is[+29.0372,+13.5432,+0.2430]mm. This is after both the slide and recovery; original slide verification and effect attribution remain unknown. Recovery stays observation-only and verified_skills remains empty.

A CPU measurement on the saved public camera arrays used the frozen geometry.view_change helper and its existing60mm region. Initial→post-clear_view has2674/2674 comparable pixels and a29.3447mm raised-point centroid shift, with depth-change fraction0.4394. That estimator differs from the perceived-object box-center delta above. The recovery-only interval has only62 comparable pixels and no centroid-shift estimate; it cannot establish when the object moved. These are explicitly whole-sequence measurements, not a new original-slide verdict.

All three independently qualified the unbound backend: five S0 counters stayedzero at start/end; no engine/binding or policy-driven ticks. Actual runtime had21 training covers and train+step/table stepping at0.005s×4. All imported runtime/planner paths were frozen r16, with release digest27e5a80b18ef3cae29209dc30aa3f299d4067dc7e84cb318a064a8f744bcb288 and covered model ab16a255f6cd69b68b2d34674b19f0a921a2bd39ce47254ce2c03362f6a6221f. Driver/profile hashes for each attempt and every input hash are preserved in summary.json.

![Saved public head observations](observations.png)

The contact sheet composes the actual saved head RGB images from these native recordings. Export involved no scene renderer or new simulation. The blank cell preserves the failed attempt's absence of recovery. At tick403 the arm occludes the object; the strict rise does not expose it; clear_view exposes it. Images are observation evidence, not target-identity or causal certificates.

The native run's concise raw/readout is at tracknet/gap/link64_scripted_qualification/runs/r16_slide_clear_view_pa04_01/{qualification.json,readout.json,readout.md}. Its failure/unknown ledger entry and both STATUS prepends were completed under the chain lock, preserving prior text. The heavy reservation was released and transferred to the paired playback agent. This summary is staged in /tmp only; no publication or source/frozen edit.
