Recorded turn discovery uses palm-relative orientation and dense axis/origin stability to find pose candidates. It does not measure grasp, contact delivery, or current S0 capability. The historical `rotation_library.json` remains immutable.

Run the existing extractor CLI to a new output path:

```bash
pixi run python s2/outputs/harness_round/s0skill/atlas/rotation_scan.py --out /tmp/rotation_candidates_new.json
sha256sum /tmp/rotation_candidates_new.json
```

The default reads all locally available `data/forge_releases/v9001/*/trajectories/*/*/*.npz` files sequentially. Repeat `--clip` to restrict the input. Only named wrist, object, finger and interaction arrays are loaded. Each entry records the source recording SHA, mesh SHA, asset configuration SHA, fps and fps provenance; the catalog also records every processed source and error. Exit 0 means the selected scan completed without read errors, exit 1 reports source errors, and exit 3 reports a resource stop. Invalid arguments exit 2. Existing JSON outputs and the historical catalog cannot be overwritten. Writes are atomic.

The CLI checks `MemAvailable >= 14 GiB` before starting and before each recording. It starts no worker, simulator or policy. `--fps` defaults to the existing 50 Hz reference convention; source timing metadata is not read. Numeric filter options are finite and positive, with bounded axis-deviation angles. The current reference consumer accepts candidate catalogs only at 50 Hz. Geometry filters are review criteria, not controller capability limits.

The relative-rate detector locates sustained signed rotation bouts. It checks the first target-size turn in each bout against palm/world axis drift, relative-origin drift and adjacent orientation continuity. It reports wrist path length but does not use its noisy cumulative value as a rejection ratio. Largest mesh extent supplies a geometric candidate axis only. A handle, shaft or functional working axis and line must still be explicitly resolved from public geometry by the planner.

A candidate entry cannot establish an already-held initial state. `grasp_status` remains `unvalidated_from_pose_stream`, `held_start_viability` remains `unknown`, and `may_start_probe_at_candidate_frame` is false. Source interaction flags, recipe boundaries and the legacy object-height start heuristic do not certify grasp. Retain the original acquisition sequence before the entry and use the normal native admission and measurement path.

Recorded-turn consumers may explicitly select a new catalog using both its path and SHA:

```bash
export TN_ROTATION_LIBRARY=/tmp/rotation_candidates_new.json
export TN_ROTATION_LIBRARY_SHA256="<the catalog's 64-character SHA-256>"
```

Without these variables, the default catalog is unchanged. With the opt-in, `s0_skill_v3.read_rotation_library()` verifies the pinned catalog and its schema/rate. Selected recording, mesh and asset pins are checked before reuse. Invalid or changed explicit inputs fail instead of falling back. The scene's turn selection records the library identity in `check.rotation_library`; the offline builder records it in `inputs.rotation_library` when it uses a recorded turn. The separate historical exclusion list for ordinary carry still reads the historical catalog.

The existing `offline_build.twirl_entry` chooses a matching own-axis entry after the acquisition cut. The existing v3 `SPIN_ENTRY` / `clip_of` logic then extends the recorded acquisition to that entry before the generated carry/turn. The v3 path keeps its current clip-registry membership and geometry checks. The opt-in changes candidate selection only; it adds no execution shortcut or policy qualification.

Run the focused pose/CLI/reader tests after installation:

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONWARNINGS=error pixi run python -m unittest discover -s s2/outputs/harness_round/s0skill/atlas/tests -p 'test_rotation_*.py'
```

These checks cover wrist-only rejection, transverse classification, quaternion signs, noisy wrist motion, relative-origin drift, pregrasp ambiguity, immutable outputs, malformed sources, argument validation, source provenance, pinned selection, source drift, frame-rate matching, and the actual twirl-entry reader. They do not run a policy or scene. The default detector is not exhaustive: fragmented bouts or motions outside its declared geometry filters can be absent from the candidate catalog despite existing in recordings.
