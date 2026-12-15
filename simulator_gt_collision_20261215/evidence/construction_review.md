Independent source review of the completed explicit body-geometry construction, capture, LOOK identity and search-admission changes found no remaining blocker in those reviewed paths after the staged corrections below. This is scoped source validation; it is not native qualification or approval of the still-separate executor/domain/save and profile_source/precheck work.

The review read the applicable tracknet instructions and the pinned generic adapter, session, observation and serialization contracts. It did not read task criteria, judge/private data, historical attempt data, raw models or scene files, and did not launch/import native simulation. All Python used -B with PYTHONDONTWRITEBYTECODE=1.

Four actionable findings were resolved by the integration owner:

- Startup nonce was originally inserted after the pinned CosimAdapter constructor returned. That constructor starts eagerly, so the launcher would not receive the nonce. It is now generated and inserted into a copied options.sim_env before the exact frozen adapter factory runs. Caller-provided nonce values are refused before construction. The relative COSIM_SCRIPT constant is also resolved against cosim.REPO.
- A mutable last-adapter context could bind session A's provider to session B's run and nonce. The explicit factory now admits one native construction per installed factory, matching the served single-session contract. The reproduced cross-session failure is retained in session_isolation_failure.json.
- Capture checked body_ref but initially accepted stale snapshot metadata/shifted numbered geometry and a SessionInfo workspace differing from the producer workspace. It now checks source kind, snapshot/cloud seals, exact catalog center/size/top_z/cloud points and workspace parity. The provider snapshot closure also checks SessionInfo workspace parity. The earlier failures are retained in capture_binding_failures.json.
- The depth replay CLI initially accepted the new layout then failed its old segmentation profile checks. It now explicitly refuses that inapplicable depth-segmentation replay. The shared layout/decode functions continue to support the sealed body capture used by observation identity.

The durable regression is staged at runner/tests/test_body_geometry_integration.py. Its 14 tests pass. It uses the exact frozen adapter-factory function with a synthetic eager-start adapter, the actual frozen wire decoder/contracts/Serializer, actual staged geometry and provider helpers, and synthetic compiled arrays. Installed paths resolve from the test's parent; sibling stage roots are optional test-only environment inputs. There are no hardcoded temporary paths in the durable test.

Those tests cover startup-before-return nonce delivery, pre-start override refusal, one-session isolation, explicit no-SAM construction, unchanged default/explicit32 provider paths, workspace parity, successful real capture serialization and closed LOOK join, resealed camera-byte tampering, stale numbered geometry, wrong catalog body, wrong close-launch identity, and wrong mesh owner/number/pose. The native import assertion passed. Before/after hashes of all recorded input sources were identical during the final run.

Three additional source-extracted runtime/CLI checks passed earlier: exact body association despite a nearer foreign body, refusal of missing/duplicate ownership or mismatched pose, and explicit-mode-only CLI flag forwarding. The runtime_look.py and run_case.py bytes are unchanged in the final receipt; these three cases were not rerun unnecessarily.

The closed LOOK check now joins decoded issued-camera bytes to the snapshot, current producer/launcher/provider sources, run path, robot identity, immutable native snapshot file, absence of FAILED, and the hashed COMPLETE launch/geometry/source/key receipt. The live capture path does not require closure before it records the issued view. Mesh admission retains the existing float32 same-pose comparison; this review does not claim higher pose precision or runtime collision parity.

Final evidence:

- final_test_receipt.json pins all reviewed/tested sources and the successful final run.
- final_test.log records 14 tests passing.
- test_integration_review.py contains the additional review-only runtime/CLI fixtures and earlier source receipts.
- The durable test SHA256 is 4161b038f8574c7947e2814de0e93b3c34cfe226ae02150c1c1e8efffe4f7623.
- The final receipt SHA256 is 4a4d15558f0d9ec25c02b33348274dbda9d10e2c2cdfaebf1f7cf0f1b6bcebbb.

The standard runner's existing session cleanup remains the owner of adapter failures. The reviewed change adds no post-start native validation/kill path. No end-to-end process cleanup, actual renderer, actual robot geometry, task feasibility, tracking result, or physical collision claim was established here. Root's executor reviewer owns TRACK_JOINT targeting, save and swept-domain admission. This agent changed only the new staged regression test and its own review artifacts; shared production fixes were made by the integration owner.
