"""Report-only FK export of the independent controller's saved commands and observations."""
import gzip
import hashlib
import json
from pathlib import Path

import mujoco
import numpy as np
import trimesh

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[3]
SCENE = ROOT / 's2/benchmark/InHouse/daily50/t01_hammer_nail/scene.xml'
OUT = BASE / 'motion'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def geometry(model, gid):
    kind = int(model.geom_type[gid])
    size = model.geom_size[gid]
    if kind == mujoco.mjtGeom.mjGEOM_MESH:
        mid = model.geom_dataid[gid]
        va, vn = model.mesh_vertadr[mid], model.mesh_vertnum[mid]
        fa, fn = model.mesh_faceadr[mid], model.mesh_facenum[mid]
        return model.mesh_vert[va:va + vn], model.mesh_face[fa:fa + fn]
    if kind == mujoco.mjtGeom.mjGEOM_BOX:
        mesh = trimesh.creation.box(extents=2 * size)
    elif kind == mujoco.mjtGeom.mjGEOM_CYLINDER:
        mesh = trimesh.creation.cylinder(radius=size[0], height=2 * size[1], sections=16)
    elif kind == mujoco.mjtGeom.mjGEOM_SPHERE:
        mesh = trimesh.creation.icosphere(subdivisions=1, radius=size[0])
    elif kind == mujoco.mjtGeom.mjGEOM_CAPSULE:
        mesh = trimesh.creation.capsule(radius=size[0], height=2 * size[1], count=[8, 8])
    else:
        return None
    return np.asarray(mesh.vertices), np.asarray(mesh.faces)


def write_gzip(path, data):
    with gzip.GzipFile(filename=str(path), mode='wb', mtime=0) as f:
        f.write(data)


def parts(model):
    grouped = {}
    for gid in range(model.ngeom):
        if model.geom_rgba[gid, 3] == 0:
            continue
        mesh = geometry(model, gid)
        if mesh is None:
            continue
        vertices, faces = mesh
        vertices = np.asarray(vertices, dtype='<f4')
        faces = np.asarray(faces, dtype='<u4')
        assert faces.size and faces.max() < len(vertices)
        data = np.asarray([len(vertices), len(faces)], dtype='<u4').tobytes() + vertices.tobytes() + faces.tobytes()
        key = hashlib.sha256(data).hexdigest()
        target = OUT / 'meshes' / (key + '.bin.gz')
        if not target.exists():
            write_gzip(target, data)
        color = model.geom_rgba[gid, :3]
        if model.geom_matid[gid] >= 0:
            color = model.mat_rgba[model.geom_matid[gid], :3]
        bid = int(model.geom_bodyid[gid])
        grouped.setdefault(bid, []).append({
            'mesh': {'url': 'meshes/' + target.name},
            'pose': np.r_[model.geom_pos[gid], model.geom_quat[gid]].tolist(),
            'color': color.tolist(),
        })
    return grouped


def export(model, geom_parts, folder, planned):
    trace_path, plan_path = folder / 'trace.npz', folder / 'plan.json'
    with np.load(trace_path, allow_pickle=False) as data:
        trace = {k: data[k] for k in ('qpos', 'time', 'phase', 'palm_xyz', 'hammer_xyz')}
    plan = json.loads(plan_path.read_text())
    phases = plan['phases']
    state = mujoco.MjData(model)
    mujoco.mj_forward(model, state)
    base = state.qpos.copy()
    dense_path = folder / 'dense_plan.npz'
    intended_palm_xyz = None
    if planned and dense_path.exists():
        with np.load(dense_path, allow_pickle=False) as dense:
            times = dense['time'].copy()
            phase_indices = dense['phase'].copy()
            qposes = dense['qpos'].copy()
            intended_palm_xyz = dense['palm_xyz'].copy()
        source_rows = np.arange(len(times))
        source_path = dense_path
        kind = 'planned'
    elif planned:
        times = np.unique(np.r_[np.arange(0, plan['duration_s'], .04), [p['start_s'] for p in phases], plan['duration_s']])
        phase_indices = np.searchsorted([p['end_s'] for p in phases], times, side='left').clip(0, len(phases) - 1)
        commands = []
        for t, pi in zip(times, phase_indices):
            p = phases[pi]
            q0 = base[:7] if pi == 0 else np.asarray(phases[pi - 1]['target_arm_qpos'])
            h0 = np.zeros(20) if pi == 0 else np.asarray(phases[pi - 1]['target_finger_qpos'])
            a = np.clip((t - p['start_s']) / p['duration_s'], 0, 1)
            u = a * a * (3 - 2 * a)
            q = base.copy()
            q[:7] = q0 + u * (np.asarray(p['target_arm_qpos']) - q0)
            q[7:27] = h0 + u * (np.asarray(p['target_finger_qpos']) - h0)
            commands.append(q)
        qposes = np.asarray(commands)
        source_rows = np.arange(len(times))
        source_path = plan_path
        kind = 'planned'
    else:
        source_rows = np.unique(np.r_[np.arange(0, len(trace['time']), 5), len(trace['time']) - 1])
        qposes = trace['qpos'][source_rows]
        times = trace['time'][source_rows]
        phase_indices = trace['phase'][source_rows]
        source_path = trace_path
        kind = 'executed'
    palm = model.body('right_palm_link').id
    hammer = model.body('hammer').id
    body_poses = {b: [] for b in geom_parts}
    wrists = []
    command_errors = []
    cached_pose_delta = {'palm_m': 0.0, 'hammer_m': 0.0}
    for i, q in enumerate(qposes):
        state.qpos[:] = q
        mujoco.mj_kinematics(model, state)
        wrists.extend(np.r_[state.xpos[palm], state.xquat[palm]].tolist())
        if intended_palm_xyz is not None:
            command_errors.append(float(np.linalg.norm(state.xpos[palm] - intended_palm_xyz[i])))
        for b in geom_parts:
            body_poses[b].extend(np.r_[state.xpos[b], state.xquat[b]].tolist())
        if not planned:
            for name, bid, channel in [('palm_m', palm, 'palm_xyz'), ('hammer_m', hammer, 'hammer_xyz')]:
                cached_pose_delta[name] = max(cached_pose_delta[name], float(np.linalg.norm(state.xpos[bid] - trace[channel][source_rows[i]])))
    stages = []
    stage_errors = {}
    for i, p in enumerate(phases):
        rows = np.flatnonzero(phase_indices == i)
        if len(rows):
            if command_errors:
                stage_errors[p['name']] = max(command_errors[r] for r in rows)
            stages.append({'label': p['name'], 'start_row': int(rows[0]), 'end_row': int(rows[-1]),
                           'skill': '独立关节控制 · ' + p['name'], 'controller': 'raw MuJoCo / PD + finger position',
                           'provenance': 'saved joint-command FK' if planned else 'measured qpos FK'})
    boundaries = sorted({s['start_row'] for s in stages} | {len(times) - 1})
    title = 'T01 · 完整关节命令计划 · FK 示意' if planned else 'T01 · 实际物理执行 · 25 Hz 采样回放'
    note = ('显示新控制器保存的关节命令及其正向运动学；锤子保留初始姿态，不假造抓取或物体运动。橙色为命令对应的手掌轨迹。'
            if planned else '显示本次原始 MuJoCo 记录中的机器人、锤子与场景姿态。125 Hz 原记录按约 25 Hz 展示，覆盖完整时间范围；不是 S0 或 harness 执行。')
    payload = {
        'task': 't01', 'attempt_id': folder.name, 'kind': kind, 'phase': kind,
        'header_title': title, 'header_note': note,
        'cached_pose_delta': cached_pose_delta,
        'source': {'path': str(source_path.relative_to(BASE)), 'sha256': sha(source_path)},
        'source_frame_count': len(times) if planned else len(trace['time']),
        'source_rows': source_rows.tolist(), 'times_s': times.tolist(),
        'stages': stages, 'keypoint_rows': boundaries,
        'saved_complete_reference': planned, 'complete_record': not planned,
        'wrist': wrists, 'policy_drove': [False] * len(times),
        'objects': [{'name': model.body(b).name or 'world', 'parts': gp,
                     'poses': body_poses[b], 'trail': b == hammer, 'camera_focus': b == hammer}
                    for b, gp in geom_parts.items()],
        'channels_read': ['plan.phases.target_arm_qpos', 'plan.phases.target_finger_qpos'] if planned else ['qpos', 'time', 'phase'],
        'limitations': [note, '只复用展示组件；求解器没有调用任何项目控制、经验、模型或已有计划。',
                        '材质仅显示原始颜色；纹理背景省略。命令阶段名称不证明任务动作成功。',
                        '实际回放使用记录 qpos 的正向运动学；与缓存位姿通道的最大差异（米）：' + json.dumps(cached_pose_delta)],
    }
    assert len(wrists) == 7 * len(times)
    assert all(len(o['poses']) == len(wrists) for o in payload['objects'])
    filename = 't01_' + folder.name + '_' + kind + '.json.gz'
    write_gzip(OUT / filename, json.dumps(payload, separators=(',', ':'), allow_nan=False).encode())
    return {'file': filename, 'rows': len(times), 'source_rows': payload['source_frame_count'], 'stages': len(stages),
            'dense_command_target_error_m': stage_errors,
            'source_sha256': sha(source_path), 'sha256': sha(OUT / filename)}


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / 'meshes').mkdir(exist_ok=True)
    viewer = BASE.parent / 'night_20261217/motion'
    (OUT / 'viewer.html').write_bytes((viewer / 'viewer.html').read_bytes())
    js = (viewer / 'viewer.js').read_text()
    js = js.replace('    D.limitations.concat(', "    if(D.header_title)$('title').textContent=D.header_title;if(D.header_note)$('note').textContent=D.header_note;\n    D.limitations.concat(")
    js = js.replace("(D.policy_drove[row]?'S0 policy active':'ordinary / idle')", "'raw joint control'")
    (OUT / 'viewer.js').write_text(js)
    model = mujoco.MjModel.from_xml_path(str(SCENE))
    geom_parts = parts(model)
    manifest = {'scene_sha256': sha(SCENE), 'report_only': True, 'physics_steps': 0, 'attempts': {}}
    for folder in sorted((BASE / 'artifacts').glob('attempt*')):
        if (folder / 'result.json').exists() and (folder / 'trace.npz').exists():
            manifest['attempts'][folder.name] = {kind: export(model, geom_parts, folder, kind == 'planned')
                                               for kind in ('planned', 'executed')}
    (OUT / 'manifest.json').write_text(json.dumps(manifest, indent=2))
    print(json.dumps(manifest, indent=2))


if __name__ == '__main__':
    main()
