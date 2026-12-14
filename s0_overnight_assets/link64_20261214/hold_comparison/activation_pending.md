Pending v2 source fix — stopped on root instruction, 2026-12-14

No v2 source patch has been written. No imports, tests, native runs, live installation, repository edits or release activation occurred in this continuation. The sealed v1 packet remains unchanged at /tmp/link64-depth-activation-source-20261214-wc1xmoh7.

Confirmed from the explicitly authorized AST-bounded clear_score.py::harness source: the private package name is clear_cap_ plus RELEASE. use_release clears the local harness cache when a same-name historical custom root changes, but sys.modules retains the old root's package and submodules. Consequently the next loader can claim the new root while reusing old contracts, planner, collision and artifacts modules.

Proposed minimal fix, not implemented: at uncached harness startup, resolve the selected immutable identity through RuntimeRelease.resolve_release(RELEASE), require its resolved root to equal RELEASE_ROOT, and derive the private package namespace from SHA256 of resolved root plus a separator plus manifest_sha256. Preserve the existing local harness cache and all other loader behavior. Full verification stays inside the existing bounded shared-resolver cache.

Proposed regression, not written or executed: use the actual generic use_release and harness function bodies with a stub resolver and two newly authored tiny package trees having the same release name but distinct roots/manifest identities. Switch roots and assert fresh ownership of contracts, planner, collision and artifacts, including their source paths and planner type. No application or native dependency is needed in the synthetic fixture.

Remaining work if separately resumed: implement the fix and regression in a fresh v2 overlay; retain all 13 v1 paths; regenerate the complete diff against original live preimages; update review/read inventory/source-only checks; seal v2 and report exact hashes. Root review and any subsequent installation/tests remain separate. Root has stated r17 will remain inactive.

Reads in this continuation: the staged, authorized harness function; staged resolver and use_release function bodies; existing staged generic test helper/Callers class; v1 packet metadata and documentation. No additional shared source, task, candidate, scene, record, array or payload was opened.
