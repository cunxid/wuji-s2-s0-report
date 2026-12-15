"""Publishable inspection of one saved reference and S0 run; no policy or physics steps."""
import ast
import datetime
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import sys

os.environ.setdefault('MUJOCO_GL', 'egl')
os.environ.setdefault('PYOPENGL_PLATFORM', 'egl')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('__GL_SHADER_DISK_CACHE', '0')
import numpy as np
from scipy.spatial.transform import Rotation

ROOT = Path(__file__).resolve().parent
REPO = Path('/home/jimmy/workspace/wuji-rl-gmt')
TN = REPO/'s2/outputs/harness_round/s0skill/tracknet'
SITE = Path('/home/jimmy/workspace/wuji-s2-s0-report')
OUT = ROOT/'site/t01_handoff_20261215/plan'
OUT.mkdir(parents=True, exist_ok=False)
(OUT/'trajectory').mkdir()
(OUT/'stills').mkdir()

def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def write_json(path, data):
    with path.open('x') as stream:
        json.dump(data, stream, indent=2, allow_nan=False)
        stream.write('\n')

spec = importlib.util.spec_from_file_location('saved_handoff_render', '/tmp/t01-handoff-report-20261215/render.py')
saved = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = saved
spec.loader.exec_module(saved)
arrays, definition, item, measured, inputs = saved.load('confirm', 'entry92_continuous6', 0)
source_dtypes = {key: str(value.dtype) for key, value in arrays.items()}
arrays = {key: value.astype(float) for key, value in arrays.items()}
assert measured['native_success'] and measured['first_native_loss_row'] == -1
n = len(arrays['obj'])
assert n == 533 and definition['profile'] == 'continuous'
turn0 = definition['first_turn_row'] - 1
turn_end = definition['bench_rows'][1] - definition['pad_rows']
rot = Rotation.from_quat(arrays['ref_thing'][:, [4, 5, 6, 3]])
turns = np.rad2deg((rot[turn0].inv() * rot).as_rotvec() @ np.array(definition['axis_thing']))
nearest = lambda angle: turn0 + int(np.argmin(abs(turns[turn0:turn_end+1] - angle)))
selected = [(0, 'Start'), (definition['measured_gate_row'], 'Acquired / settle'),
            (turn0, 'Start roll'), (nearest(30), 'Roll 30°'), (nearest(60), 'Roll 60°'),
            (turn_end, 'Roll 90°'), (n-1, 'Final hold')]
assert len(set(r for r, _ in selected)) == 7
assert abs(turns[turn_end] - 90) < 0.01
np.testing.assert_allclose(arrays['ref_wrist'][turn0:], np.broadcast_to(arrays['ref_wrist'][turn0], arrays['ref_wrist'][turn0:].shape), atol=1e-7)
segments = [dict(phase='Pickup', r0=0, r1=92), dict(phase='Settle', r0=93, r1=141),
            dict(phase='Hold before turn', r0=142, r1=182), dict(phase='Handle-axis roll', r0=183, r1=482),
            dict(phase='Final hold', r0=483, r1=532)]
colours = dict(zip([s['phase'] for s in segments], ['#257de0', '#00a886', '#8a8a8a', '#bc44a1', '#5667c7']))
keyposes = []
for i, (row, label) in enumerate(selected, 1):
    keyposes.append(dict(key=i, label=label, row=row, time_seconds=row/50,
                        planned_wrist_pose=arrays['ref_wrist'][row].tolist(),
                        planned_hammer_pose=arrays['ref_thing'][row].tolist(),
                        measured_wrist_pose=arrays['palm'][row].tolist(),
                        measured_hammer_pose=arrays['obj'][row].tolist(),
                        planned_roll_degrees=float(turns[row]) if row >= turn0 else None,
                        finger_contacts=int(np.sum(arrays['contact_found'][row]>0))))
write_json(OUT/'keyposes.json', dict(source='Inspection keyframes sampled from the exact saved dense reference; not original sparse planner inputs.',
    units='metres; quaternion w,x,y,z; poses in bench world coordinates', reference_rows=n, dt=0.02,
    axis_object=definition['axis_thing'], pivot_object=definition['generator']['pivot_thing'], keyposes=keyposes))

# Reuse the existing hand exporter without importing unrelated historical report entrypoints.
helper_path = REPO/'s2/s2loop/trajectory_page.py'
helper_tree = ast.parse(helper_path.read_text())
scope = {'np': np, 'qmat': lambda q: Rotation.from_quat(np.asarray(q)[[1,2,3,0]]).as_matrix()}
functions = [node for node in helper_tree.body if isinstance(node, ast.FunctionDef) and node.name in ('hand_model', 'fk', 'axis_angle')]
assert len(functions) == 3
exec(compile(ast.Module(body=functions, type_ignores=[]), str(helper_path), 'exec'), scope)

with (TN/'runner/.chain.lock').open('a') as lock:
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    resources = saved.R.resource_guard(lock.fileno())
    import mujoco
    from PIL import Image, ImageDraw, ImageFont
    gallery = saved.module('saved_handoff_gallery', saved.LIVE_GALLERY, saved.GALLERY)
    model, palm, obj, fingers = gallery.build_model(saved.HAMMER, hand_xml=saved.R.HAND)
    hand = scope['hand_model'](model)
    # The free root has its own pose; only recorded finger joints index the joint-angle array.
    for link in hand['links']:
        body_id = model.body(link['name']).id
        joints = [j for j in range(model.njnt) if model.jnt_bodyid[j] == body_id and model.jnt_qposadr[j] in fingers]
        assert len(joints) <= 1
        joint = joints[0] if joints else None
        link['axis'] = model.jnt_axis[joint].tolist() if joint is not None else None
        link['qi'] = fingers.index(int(model.jnt_qposadr[joint])) if joint is not None else None
    assert sorted(l['qi'] for l in hand['links'] if l['qi'] is not None) == list(range(20))
    assert len(hand['source_visual_meshes']) == 43
    gid = next(g for g in range(model.ngeom) if model.geom_bodyid[g] == model.body('gallery_thing').id)
    mid = int(model.geom_dataid[gid])
    verts = np.array(model.mesh_vert[model.mesh_vertadr[mid]:model.mesh_vertadr[mid]+model.mesh_vertnum[mid]], dtype=float)
    verts = model.geom_pos[gid] + verts @ scope['qmat'](model.geom_quat[gid]).T
    faces = np.array(model.mesh_face[model.mesh_faceadr[mid]:model.mesh_faceadr[mid]+model.mesh_facenum[mid]], dtype=int)
    mesh = dict(v=verts.ravel().tolist(), f=faces.ravel().tolist())
    assert len(faces) > 100 and len(verts) > 50
    data = mujoco.MjData(model)
    option = mujoco.MjvOption(); option.geomgroup[:] = [1,1,1,0,0,0]; option.sitegroup[:] = 0
    camera = mujoco.MjvCamera(); camera.lookat[:] = [0.8426, 0.0655, 0.0856]
    camera.distance, camera.azimuth, camera.elevation = .70, 135, -22
    fonts = {size: ImageFont.truetype(saved.R.FONT, size) for size in (18, 24)}
    previews = []; max_fk_position_error = 0.; max_fk_angle_error = 0.; worst_fk = None
    with mujoco.Renderer(model, height=480, width=640) as renderer:
        for k in keyposes:
            row = k['row']; canvas = Image.new('RGB', (1280, 588), '#f7f8fa'); draw = ImageDraw.Draw(canvas)
            draw.text((16,9), f"K{k['key']} · {k['label']} · {k['time_seconds']:.2f} s", font=fonts[24], fill='#19202b')
            for column, (label, pk, ok, qk) in enumerate([
                    ('PLANNED REFERENCE', 'ref_wrist', 'ref_thing', 'ref_fingers'),
                    ('RECORDED S0', 'palm', 'obj', 'q')]):
                data.qpos[palm:palm+7] = arrays[pk][row]
                data.qpos[obj:obj+7] = arrays[ok][row]
                data.qpos[fingers] = arrays[qk][row]
                mujoco.mj_normalizeQuat(model, data.qpos)
                mujoco.mj_forward(model, data)
                Rs, ps = scope['fk'](hand['links'], scope['qmat'](arrays[pk][row,3:]), arrays[pk][row,:3], arrays[qk][row])
                for link, R, p in zip(hand['links'], Rs, ps):
                    bid = model.body(link['name']).id
                    max_fk_position_error = max(max_fk_position_error, float(np.linalg.norm(data.xpos[bid]-p)))
                    rotation_error = float(np.max(abs(data.xmat[bid].reshape(3,3)-R)))
                    if rotation_error > max_fk_angle_error:
                        max_fk_angle_error = rotation_error
                        worst_fk = dict(row=row, track=pk, body=link['name'], body_quaternion=model.body_quat[bid].tolist(),
                                        root_quaternion_norm=float(np.linalg.norm(arrays[pk][row,3:])),
                                        exported_matrix=R.tolist(), compiled_matrix=data.xmat[bid].reshape(3,3).tolist())
                renderer.update_scene(data, camera=camera, scene_option=option)
                canvas.paste(Image.fromarray(renderer.render()), (column*640, 72))
                draw.text((16+column*640,44), label, font=fonts[18], fill='#2056a8')
            draw.text((16,558), 'Saved poses · same hammer and covered hand · no new simulation · no nail strikes', font=fonts[18], fill='#586273')
            canvas.save(OUT/'stills'/f"k{k['key']}.jpg", quality=92)
            previews.append(canvas)
    assert max_fk_position_error < 0.0001, max_fk_position_error
    assert max_fk_angle_error < 0.0001, (max_fk_angle_error, worst_fk)
    sheet = Image.new('RGB', (1280, 1176), '#f7f8fa')
    for i, im in enumerate(previews):
        sheet.paste(im.resize((640,294)), ((i%2)*640, (i//2)*294))
    sheet.save(OUT/'keyposes.jpg', quality=94)

def packed(a):
    return np.rint(a*10000).astype(int).ravel().tolist()

keys = [dict(row=k['row'], p=k['planned_hammer_pose'][:3], label=k['label'], short='K'+str(k['key'])) for k in keyposes]
wkeys = [dict(row=k['row'], p=k['planned_wrist_pose'][:3], label='Wrist: '+k['label'], short='W'+str(k['key'])) for k in keyposes]
d = dict(rows=n, rows_recorded=n, row0_tick=0, dt=.02, attach_row=141, release_row=532,
    segments=segments, keypoints=keys, wrist_keypoints=wkeys, wrist_axes=True, wrist_sphere=True,
    mesh=mesh, table=dict(c=[.84,.065,-.006], h=[.35,.3,.006]), boxes=[],
    tc=packed(arrays['ref_thing']), wc=packed(arrays['ref_wrist']), ta=packed(arrays['obj']), pa=packed(arrays['palm']),
    qa=np.rint(arrays['q']*100).astype(int).ravel().tolist(), qf=np.rint(arrays['ref_fingers'][0]*100).astype(int).tolist(),
    recorded_controller=True, interpolation='Exact dense saved rows; the numbered markers are inspection keyframes.',
    run='study_t01_handoff_confirm_20261215', call='entry92_continuous6_run0', check={})
for key, source in [('tc','ref_thing'), ('wc','ref_wrist'), ('ta','obj'), ('pa','palm')]:
    np.testing.assert_allclose(np.array(d[key]).reshape(n,7)/10000, arrays[source], atol=.00005001)
stamp = sha(inputs[2])[:12]
index = dict(stamp=stamp, hand=hand, phases=colours, pairs=[], runs=[dict(id='turn',
    title='Saved continuous turn · nominal run 0', left_title='Planned wrist and hammer', right_title='Recorded S0 · tracking PASS',
    left_note='Actual hammer mesh. Orange marker and axes: planned wrist. Numbered poses are sampled from the saved reference; fingers are controlled by S0.',
    rows=n, rows_recorded=n, phases=list(colours), run=d['run'], call=d['call'], check={})])
(OUT/'trajectory/index.js').write_text('window.TRAJ='+json.dumps(index,separators=(',',':'),allow_nan=False)+';\n')
(OUT/'trajectory/r_turn.js').write_text('TRAJ.load("turn",'+json.dumps(d,separators=(',',':'),allow_nan=False)+');\n')
viewer = REPO/'s2/s2loop/trajectory_viewer.js'
shutil.copy2(viewer, OUT/'trajectory/viewer.js')
template = SITE/'daily50_run/t01_hammer_nail_p15/view.html'
html = template.read_text().replace('Paired object and wrist keypoints', 'Saved planned poses and recorded S0')
html = html.replace('<style>.tgrid{grid-template-columns:1fr}.tview:nth-child(2){display:none}.vwrap canvas{height:470px}</style>',
    '<style>.vwrap canvas{height:360px}.tsub[data-side="0"]{visibility:visible;height:auto;min-height:30px}.keyposes{display:flex;gap:5px;flex-wrap:wrap;margin:8px 0}.keyposes button{font:inherit;padding:7px 10px;border:1px solid var(--line);border-radius:6px;cursor:pointer;background:var(--head);color:var(--text-primary)}.vread{min-height:54px}@media(max-width:650px){.tgrid{grid-template-columns:1fr}.vwrap canvas{height:240px}}</style>')
buttons = '<div class="keyposes" aria-label="Inspect planned keyposes">'+''.join(f'<button type="button" data-row="{k["row"]}">K{k["key"]} · {k["label"]}</button>' for k in keyposes)+'</div>'
html = html.replace('<div class="viewer" id="traj" tabindex="0">', '<div class="viewer" id="traj" tabindex="0">'+buttons)
start = html.index('<div class="legend">'); end = html.index('<noscript>',start)
html = html[:start]+'<div class="legend">Orange: planned wrist · blue: actual hammer mesh · K: sampled hammer pose · W: corresponding wrist pose</div>'+html[end:]
html = re.sub(r'<script>\(function\(\)\{function f\(\).*?</script>', '', html)
html = re.sub(r'trajectory/(index|viewer)\.js\?v=[a-f0-9]+', lambda m:f'trajectory/{m.group(1)}.js?v={stamp}', html)
html = html.replace('row of the reference', 'Synchronized reference and S0 frame')
assert html.count('data-row=') == 7 and 'tview:nth-child(2){display:none}' not in html
(OUT/'index.html').write_text(html)
inputs += [Path(__file__), Path(spec.origin), saved.PREVIOUS, saved.GALLERY, saved.R.HAND, saved.HAMMER/'mesh_viz.stl', helper_path, viewer, template]
write_json(OUT/'provenance.json', dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    experiment=d['run'], candidate=d['call'], numbered_task_pass=False, native_tracking_pass=True,
    final_palm_relative_turn_deg=83.3, new_rollouts=0, policy_calls=0, physics_steps=0, forward_calls=14,
    keyframes_are_sampled=True, hand_display=hand['how'], actual_hammer_mesh_triangles=len(faces),
    source_visual_meshes=len(hand['source_visual_meshes']), maximum_hand_fk_position_error_m=max_fk_position_error,
    maximum_hand_fk_rotation_matrix_error=max_fk_angle_error, resources_before=resources,
    source_dtypes=source_dtypes, rendering_quaternions_normalized=True,
    sources={str(p):sha(p) for p in sorted(set(inputs))}, browser_reviewed=False))
print(json.dumps(dict(output=str(OUT), rows=n, selected=[(k['row'],k['label']) for k in keyposes],
    mesh_triangles=len(faces), hand_visual_meshes=len(hand['source_visual_meshes']),
    max_fk_position_error_m=max_fk_position_error, physics_steps=0, policy_calls=0),indent=2))
