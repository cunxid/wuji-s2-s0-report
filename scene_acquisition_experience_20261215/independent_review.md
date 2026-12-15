# Unbound scene memory source review

Status: revision 2 approved for the narrow source contract after independent synthetic validation. Initial defects are fixed; this does not certify any actual execution or physical generalization.

Scope: `probe/scene_experience.py`, `probe/experience.py`, `search/experience.py`, exact associated synthetic tests, and `/tmp/scene_acquisition_memory_audit_20261215/REPORT.md`. Read root and TrackNet `AGENTS.md`. No task, attempt, historical outcome, judge, native execution, real record, LOOK, or real-intake contents were opened.

The proposed independent `scene_acquisition_failure` branch is conceptually suitable only as conditional source-execution evidence. It must preserve existing recipe paths and complete-command identity checks; bind captured memory/query, object/mesh, specific grasp and frozen reference context; leave later retained turn/exit unknown; and remain a bounded, nonranking advisory with no recipe, blacklist, probability, causal, success, or F-training claim. Physical generalization is outside this source review.

The no-`clip_lift` case requires an explicitly different acquisition-to-turn retention definition, `lift_end_row: null`, and no claim that a briefly lifted object was never grasped. First contact loss after turn entry must not become failed acquisition.

Validation will use wholly synthetic fixtures only. Existing `test_scene_experience.py` includes measured-memory fixtures and its exact-duplicate application rejection case conflicts with the already-present full-dictionary application dedup behavior. The precision module explicitly tests the intended dedup behavior; this conflict predates the proposed patch.

## First sealed revision

Manifest SHA256: `f469a5a1336698351903bf5f9cfcca8c2840c4c7e803cc52db0c086f937e3814`.
Patch SHA256: `d76bc1a6ef2af97700066f93ae1ae962120fc7b670a47ef29c19d107f500230b`.

Independent checks: all four staged file hashes and three live base hashes match the manifest. Sixteen existing source functions, including command alignment, old observers and recipe application/composition, are byte-identical by AST source segment comparison. Existing precision baseline: 19 passed. Staged acquisition plus precision modules: 40 passed in 0.60 s. All Python used `PYTHONDONTWRITEBYTECODE=1`, `-B` and an initial `sys.dont_write_bytecode` assertion; pytest plugin autoload and cache were disabled.

Blocking synthetic findings (`probes.py`, result `PROBES.json`):

1. **Caller-selected wrist can falsify hand contact.** A record with positive `right_palm_link` contact through the turn is correctly rejected with the default wrist, but setting the untrusted source's `wrist_body` to the observed object (`tool`) causes the same stream to be admitted with `acquisition_observed: false` and no positive hand-contact row. The new branch needs the selected runtime's fixed wrist identity and distinct body ownership checked before array measurement.
2. **The captured library mesh is neither checked nor pinned.** Changing only `receipt.library_file` contents after the frozen execution still admits stale `mesh_sha256`; returned accepted-source pins omit that file. The original bound importer checks and pins this source. Preserve that gate. Because the unbound advisory no longer uses the ordinary recipe's `_physical_source_binding`, collision/sampling source hashes also need preserved correspondence or explicit mismatch omission; a canonical mesh identifier alone does not bind changed physical asset files.

The synthetic probe script SHA256 is `db6d4cb4e52aa2bd216015c34dc2ce0370b95edc416cfb67f65a8ac7d5a0d05a`; result SHA256 is `e6568030cddfda33b1f650ab82232b4cffea6b02fea94d8bd4d9df7b84b6ffa0`. No actual intake artifacts were read.

## Approved revision 2

Manifest SHA256: `3b8d80ca0331152972d3cb5575ba4262876ed82618921982e9214cb1d530a9d9`.
Patch SHA256: `8b0c061034dbca45f7105f084692d91111828331f51eac1e751c108461a6e423`.
The four staged source/test hashes, three unchanged live base hashes and four supporting source hashes independently match the manifest. `git apply --check` passes. Seventeen existing functions and the existing recipe importer body after removing only the new dispatch are byte-identical.

Independent focused run: **54 passed in 0.68 s**, comprising the entire staged `search/tests/test_scene_acquisition_experience.py` (35 cases) and unchanged `search/tests/test_scene_precision_experience.py` (19 cases). New-test SHA256: `b09e89834902d9768844faba1d5d03ecc0a6ffdb8291b07ffcf55542513bf080`. Command used the repository Pixi Python with `PYTHONDONTWRITEBYTECODE=1`, `-B`, initial `assert sys.dont_write_bytecode`, `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`, `EXPERIENCE_SOURCE_ROOT=/tmp/scene_acquisition_memory_20261215/staged`, `-p no:cacheprovider`, and a scratch-only basetemp.

Seven independent checks in `verify_revision2.py` passed: valid source/full physical pins; retained-palm control rejection; wrong-wrist rejection before arrays; canonical and sampling source byte changes rejected before arrays; unnormalized LOOK support quaternion cannot hide a 180-degree support rotation; and same-canonical/different-physical-assets advisory omission. Script SHA256: `1894beb61e569008293f7f030540f0c65284aaf1e9716f07e7c84ecfe445593e`. Result `REVISION2_PROBES.json` SHA256: `a4a533eb9791a2da39109c2a3b0bea5329fc68c664a8415d83c2f6087f310e75`.

The exact fixed wrist and distinct ownership are now checked before array measurement. Every captured physical asset entry must match the frozen closure and current source bytes; those hashes are pinned, retained in evidence, checked by the memory loader, and compared with the current validated query receipt. The support pose quaternion is explicitly normalized before rotation identity comparison. Existing command-FK tolerances, recipe branches, later null delivery, bounded advisory slots and byte budget remain intact. Synthetic packaging verifies unchanged recipe/strategy bytes and old manifest bytes.

The separately staged neutral public-schema patch is consistent with the approved implementation: `/tmp/scene_acquisition_root_20261215/public_schema.patch`, SHA256 `ced0fbccc121f3cb4b55f74e3596ebe94798f19fe415b5e8a6b2adf6a7caae67`. It documents mechanics and limits without task/history hints; no test is needed for this text-only addition.

Installation limit identified by the root operator: an existing memory pins the previous live measurement module hash. Replacing that module must make loading that old memory refuse the changed source; retain the old memory and archived old tool bytes, and normally re-admit/recompile the new memory with the installed method hash. Do not copy scratch evidence or rewrite old accepted hashes. I did not inspect or load that actual memory.

Skipped: actual intake, task/attempt/private/judge/history contents, historical-memory regression fixtures, native/scene/model/benchmark execution and training. This is source-contract and synthetic validation only, with no physical generalization claim.
