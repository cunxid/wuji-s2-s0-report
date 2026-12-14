# Source-scope incident

Date: 2026-12-14.

Agent: `/root/press_mechanism_source`.

Working directory for every command below: `/home/jimmy/workspace/wuji-rl-gmt`.

The assigned work was source-only design and staging of a generic physical press fixture and public measurement protocol. Inspection was limited to the named guidance and source, plus generic cap scene/test fixtures that were synthetic only. No task-specific criteria were authorized.

A narrow filename search returned `s2/dexharness/cap/tests/eyes_scene.py` and `s2/dexharness/cap/tests/test_planner_scenes.py`. The agent then read both in one command. The latter exposed real-scene test expectations and therefore exceeded the synthetic-only boundary. This note intentionally contains no scene assertions, criteria, thresholds, or substantive details from that file.

The agent stopped discovery and implementation immediately after identifying the exposure and reported it to root. No fixture packet or candidate implementation was written. This context must not be used in a future blind planner or verifier role.

No `task.json`, `rule.py`, judge file, evaluation directory, task snapshot, `s2/dexharness/handson_protocol.py`, raw result or outcome file, record array, or record metadata was opened. This incident is an exposure to real-scene test expectations; it is not a claim that a judged rule file was read. The explicitly requested prior scratch README was read as source documentation. No imports, tests, syntax execution, native sessions, services, or source modifications were performed before this report. Existing completed diagnostics predate this incident and are unchanged. No repository file was edited or committed.

## Exact inspection commands

The following are the exact shell command strings issued before the stop, in call order. Independent commands in each batch were dispatched together. All were read-only.

Command 1:

```bash
pwd && cat AGENTS.md && cat s2/outputs/harness_round/s0skill/tracknet/AGENTS.md && cat s2/dexharness/cap/AGENTS.md
```

First independent batch, command 2:

```bash
sed -n '1,260p' s2/dexharness/scenes.py
```

First independent batch, command 3:

```bash
sed -n '1,280p' s2/outputs/harness_round/s0skill/tracknet/gap/link64_scripted_qualification/qualify.py
```

First independent batch, command 4:

```bash
cat /tmp/link64-scripted-press-stay-source-20261214/README.md && rg --files /tmp/link64-scripted-press-stay-source-20261214 -g '*.py' -g 'AGENTS.md'
```

First independent batch, command 5:

```bash
rg --files s2/dexharness/cap -g '*scene*.py' -g '*fixture*.py' -g 'AGENTS.md' -g '!**/evaluation/**' -g '!**/task_snapshot/**' -g '!**/judge*/**' -g '!**/rule.py' -g '!**/task.json'
```

Second independent batch, command 6 — the boundary exposure occurred here:

```bash
sed -n '1,250p' s2/dexharness/cap/tests/eyes_scene.py && sed -n '1,250p' s2/dexharness/cap/tests/test_planner_scenes.py
```

Second independent batch, command 7:

```bash
rg -n '^def |--scene|--out|public|record|scene|profile|press_stay' s2/outputs/harness_round/s0skill/tracknet/gap/link64_scripted_qualification/qualify.py /tmp/link64-scripted-press-stay-source-20261214/candidate/qualify.py
```

Second independent batch, command 8:

```bash
sed -n '1,240p' /tmp/link64-scripted-press-stay-source-20261214/test_press_stay.py && sed -n '1,250p' /tmp/link64-scripted-press-stay-source-20261214/candidate/qualify.py
```

## Files whose content was read or searched

- `/home/jimmy/workspace/wuji-rl-gmt/AGENTS.md` — full content.
- `/home/jimmy/workspace/wuji-rl-gmt/s2/outputs/harness_round/s0skill/tracknet/AGENTS.md` — full content.
- `/home/jimmy/workspace/wuji-rl-gmt/s2/dexharness/cap/AGENTS.md` — full content.
- `/home/jimmy/workspace/wuji-rl-gmt/s2/dexharness/scenes.py` — lines 1–260 requested.
- `/home/jimmy/workspace/wuji-rl-gmt/s2/outputs/harness_round/s0skill/tracknet/gap/link64_scripted_qualification/qualify.py` — lines 1–280 requested, plus the exact line search above.
- `/tmp/link64-scripted-press-stay-source-20261214/README.md` — full content.
- `/home/jimmy/workspace/wuji-rl-gmt/s2/dexharness/cap/tests/eyes_scene.py` — lines 1–250 requested; synthetic support source.
- `/home/jimmy/workspace/wuji-rl-gmt/s2/dexharness/cap/tests/test_planner_scenes.py` — lines 1–250 requested; real-scene test expectations exposed.
- `/tmp/link64-scripted-press-stay-source-20261214/test_press_stay.py` — lines 1–240 requested.
- `/tmp/link64-scripted-press-stay-source-20261214/candidate/qualify.py` — lines 1–250 requested, plus the exact line search above.

Tool output from the second batch was truncated; the requested read ranges above remain the audit boundary. No content is inferred from the truncated portions.

The filename-only searches additionally returned `/tmp/link64-scripted-press-stay-source-20261214/original/qualify.py`; its content was not opened. All other returned paths are already listed above. No broad recursive `s2` content search occurred.

## Report-only action after the stop

Root explicitly instructed the agent to write only this note and return its path and SHA-256. The agent created its directory with:

```bash
mkdir -p /tmp/link64-press-mechanism-source-scope-20261214
```

The agent wrote this file using `apply_patch` and measured its hash with:

```bash
sha256sum /tmp/link64-press-mechanism-source-scope-20261214/SCOPE.md
```

No further discovery, implementation, runtime work, or artifact inspection was authorized or performed.
