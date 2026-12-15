Exact-owner local-contact bug proven. A synthetic work box with exact owned row 0 and a disjoint foreign two-box body is rejected solely because that foreign body’s aggregate AABB encloses the work box. The pre-existing contact_box_rows validates row 0; live guard still reports no uniquely associated occupied geometry. The staged guard reuses that helper only for simulator_gt_collision sources, preserves support filtering, and leaves the depth association formula unchanged.

Validation: live positive repro fails as expected; all 7 new tests and 33 existing local-contact/terminal-release tests pass against the staged module. Negative coverage: actual foreign overlap, unlisted geometry, same-owner complement, support, malformed exact identity/partition/metadata, and unchanged depth ambiguity refusal.

Install only motion/work_contact.py and runner/tests/test_body_work_contact.py. The staged runner/public_body_geometry.py is an unchanged dependency copy, not a producer change. contact_manifest.json binds all bytes. Source dependency sealing and each import environment are still being checked; report follow-up will carry that evidence.

No task reproduction, native scene, S0, candidate generation, live mutation, commit, or push. Terminal anchor handling is an independent audit and is not part of this patch.
