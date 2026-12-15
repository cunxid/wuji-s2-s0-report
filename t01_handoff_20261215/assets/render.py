"""Render saved reference/actual poses; never step policy or physics."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

import numpy as np

ROOT = Path(__file__).resolve().parent
REPO = Path('/home/jimmy/workspace/wuji-rl-gmt')
TN = REPO/'s2/outputs/harness_round/s0skill/tracknet'
ASSETS = ROOT/'t01_handoff_20261215/assets'
PREVIOUS = Path('/tmp/t01-open-fixture-visuals-20261214/render.py')
GALLERY = Path('/tmp/t01-handle-roll-composed-video-20261214/gallery_staged.py')
LIVE_GALLERY = TN/'motion/gallery.py'
ANALYSIS = Path('/tmp/t01-observed-handoff-20261215')
HAMMER = REPO/'data/forge_releases/v9001/local_mocap/assets/hammerS_local_mocap'
KEYS = ('names','offset','ref_thing','ref_wrist','obj','palm','q','contact_found',
        'pos_err_mm','ori_err_deg','success','first_lost_step')
CHOICES = [('apply','entry72_hold6',0), ('confirm','entry92_continuous6',0),
           ('confirm','entry112_strokes12',0)]


def module(name, path, source=None):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    sys.modules[name] = value
    exec(compile((source or path).read_bytes(), str(path), 'exec'), value.__dict__)
    return value


R = module('handoff_previous_render_helpers', PREVIOUS)


def load(study, name, run):
    directory = TN/f'gap/t01_handoff_{study}_20261215'
    protocol_path = directory/'protocol.json'
    protocol = json.loads(protocol_path.read_text())
    definition = protocol['definitions'][name]
    record_path = TN/'gt/runs'/protocol['label']/'record.npz'
    reference_path = directory/f'{name}.npz'
    if not reference_path.exists():
        manifest = json.loads((directory/'manifest.json').read_text())
        reference_path = Path(next(x['reference'] for x in manifest['items'] if x['name']==name))
    analysis_path = ANALYSIS/f't01_handoff_{study}_20261215_analysis.json'
    analysis = json.loads(analysis_path.read_text())
    item = next(x for x in analysis['results'] if x['name']==name)
    measured = item['runs'][run]
    with np.load(record_path, allow_pickle=False) as archive:
        names = list(map(str, archive['names']))
        index = names.index(name)
        a,b = map(int, archive['offset'][index:index+2])
        arrays = {key: np.array(archive[key][run,a:b],copy=True)
                  for key in ('obj','palm','q','contact_found','pos_err_mm','ori_err_deg')}
        arrays.update(ref_thing=archive['ref_thing'][a:b].copy(), ref_wrist=archive['ref_wrist'][a:b].copy())
        assert bool(archive['success'][run,index]) == measured['native_success']
        assert int(archive['first_lost_step'][run,index]) == measured['first_native_loss_row']
    with np.load(reference_path, allow_pickle=False) as reference:
        arrays['ref_fingers'] = reference['fingers'].copy()
        np.testing.assert_array_equal(arrays['ref_thing'], reference['thing'])
        np.testing.assert_array_equal(arrays['ref_wrist'], reference['wrist'])
    rows = len(arrays['obj'])
    for key in ('obj','palm','ref_thing','ref_wrist'):
        assert arrays[key].shape == (rows,7) and np.isfinite(arrays[key]).all()
        assert np.max(abs(np.linalg.norm(arrays[key][:,3:],axis=1)-1)) < 1e-5
    for key in ('q','ref_fingers'):
        assert arrays[key].shape == (rows,20) and np.isfinite(arrays[key]).all()
    return arrays, definition, item, measured, [protocol_path,record_path,reference_path,analysis_path]


def prepare():
    clearance_path=ANALYSIS/'full_window_clearance_secondary.json'
    clearances=json.loads(clearance_path.read_text())['results']
    paths = [Path(__file__), PREVIOUS, GALLERY, LIVE_GALLERY, R.HAND, HAMMER/'mesh.stl', HAMMER/'mesh_viz.stl',clearance_path]
    hand = ET.parse(R.HAND).getroot()
    meshdir = R.HAND.parent/hand.find('compiler').get('meshdir')
    paths += [(meshdir/x.get('file')).resolve() for x in hand.find('asset').findall('mesh')]
    items=[]
    for study,name,run in CHOICES:
        arrays,definition,item,measured,extra=load(study,name,run)
        paths += extra
        positions=np.concatenate([arrays[k][:,:3] for k in ('obj','palm','ref_thing','ref_wrist')])
        center=(positions.min(0)+positions.max(0))/2
        rows=len(arrays['obj'])
        snapshots=sorted(set([0,definition['entry_source_row'],definition['measured_gate_row'],
                              definition['first_turn_row'] or rows//2, rows//2, rows-1]))
        if measured['first_native_loss_row'] >=0:
            snapshots.append(measured['first_native_loss_row'])
            snapshots=sorted(set(snapshots))
        clearance=next((x for x in clearances if x['study']==f't01_handoff_{study}_20261215' and x['name']==name),None)
        items.append(dict(study=study,name=name,run=run,rows=rows,fps=50,clearance=clearance,
                          camera=dict(lookat=center.tolist(),distance=.70,azimuth=135,elevation=-22),
                          snapshots=snapshots,definition=definition,measured=measured,
                          delivered=item['delivery']['delivered'][run] if item['delivery'] else None,
                          final_palm_relative_turn_deg=item['delivery']['relative_to_palm']['turned_deg_each'][run] if item['delivery'] else None))
    manifest=dict(kind='saved_bench_reference_vs_S0',source_hashes={str(p):R.sha(p) for p in sorted(set(paths))},
                  raw_record_allowlist=list(KEYS),items=items,hand_visual_meshes=43,hand_cover_pieces=21,
                  physics_steps=0,policy_calls=0,playback_speed=1,
                  limits=['Full pickup plus suffix from native records; no task-scene execution.',
                          'Left reference fingers are visualization, not the policy output.',
                          'Native loss remains latched even when later poses approach the reference.',
                          'Acquisition and precision labels are offline development measurements.'])
    R.write_json(ROOT/'render_protocol.json',manifest)
    print(json.dumps({'prepared':len(items),'frames':sum(x['rows'] for x in items),'sources':len(manifest['source_hashes'])}))


def status(value):
    return 'PASS' if value else 'FAIL'


def phase(definition,row):
    if row <= definition['entry_source_row']: return 'whole pickup prefix'
    if row <= definition['measured_gate_row']: return 'settle and measure acquisition'
    if definition['first_turn_row'] is None: return 'no-turn hold control'
    if row < definition['first_turn_row']: return 'protected future / held pose'
    if row >= definition['bench_rows'][1]-definition['pad_rows']+1: return 'exit hold'
    return 'handle-axis roll / wrist fixed'


def render(lock_fd):
    manifest=json.loads((ROOT/'render_protocol.json').read_text())
    for path,digest in manifest['source_hashes'].items():
        assert R.sha(path)==digest, path
    guard=R.resource_guard(lock_fd)
    os.environ.setdefault('MUJOCO_GL','egl')
    os.environ.setdefault('PYOPENGL_PLATFORM','egl')
    os.environ.setdefault('__GL_SHADER_DISK_CACHE','0')
    import imageio.v2 as imageio
    import mujoco
    from PIL import Image,ImageDraw,ImageFont
    gallery=module('handoff_existing_gallery',LIVE_GALLERY,GALLERY)
    fonts={n:ImageFont.truetype(R.FONT,n) for n in (16,18,21,24)}
    receipt=dict(completed=False,resources_before=guard,model_compiles=0,forward_calls=0,physics_steps=0,policy_calls=0,videos=[])
    try:
        model,palm,obj,fingers=gallery.build_model(HAMMER,hand_xml=R.HAND)
        receipt['model_compiles']+=1
        assert sum(model.geom(i).name.startswith('right_softcover_') for i in range(model.ngeom))==21
        assert sum(model.geom_group[i]==1 and model.geom_type[i]==mujoco.mjtGeom.mjGEOM_MESH for i in range(model.ngeom))==43
        data,option=mujoco.MjData(model),mujoco.MjvOption()
        option.geomgroup[:]=[1,1,1,0,0,0]; option.sitegroup[:]=0
        with mujoco.Renderer(model,height=480,width=640) as renderer:
            for spec in manifest['items']:
                R.resource_guard(lock_fd)
                arrays,definition,item,measured,_=load(spec['study'],spec['name'],spec['run'])
                camera=mujoco.MjvCamera()
                for key,value in spec['camera'].items(): setattr(camera,key,value)
                stem=spec['study']+'_'+spec['name']+'_run'+str(spec['run'])
                mp4=ASSETS/(stem+'.mp4')
                if mp4.exists(): raise FileExistsError(mp4)
                snaps=[]; failure=measured['first_native_loss_row']; gate=definition['measured_gate_row']
                with imageio.get_writer(mp4,fps=50,codec='libx264',quality=7,macro_block_size=1,output_params=['-threads','1']) as writer:
                    for row in range(spec['rows']):
                        canvas=Image.new('RGB',(1280,768),'#f7f8fa');draw=ImageDraw.Draw(canvas)
                        draw.text((16,7),spec['name']+f" | {spec['study']} run {spec['run']} (nominal)",font=fonts[24],fill='#172333')
                        draw.text((16,40),'Frozen Link64 v25 | trained covered hand | actual hammer mesh | 50 fps, 1x speed',font=fonts[18],fill='#48566a')
                        for column,(label,pk,ok,qk) in enumerate((('REFERENCE (requested)','ref_wrist','ref_thing','ref_fingers'),('S0 (measured)','palm','obj','q'))):
                            data.qpos[palm:palm+7]=arrays[pk][row]
                            data.qpos[obj:obj+7]=arrays[ok][row]
                            data.qpos[fingers]=arrays[qk][row]
                            mujoco.mj_forward(model,data);receipt['forward_calls']+=1
                            for body,key in (('right_palm_link',pk),('gallery_thing',ok)):
                                bid=model.body(body).id
                                assert np.linalg.norm(data.xpos[bid]-arrays[key][row,:3])<1e-7
                            renderer.update_scene(data,camera=camera,scene_option=option)
                            canvas.paste(Image.fromarray(renderer.render()),(640*column,100))
                            draw.text((16+640*column,68),label,font=fonts[21],fill='#2056a8')
                        contacts=int(np.sum(arrays['contact_found'][row]>0))
                        draw.text((16,587),f"{row/50:05.2f} s | row {row}/{spec['rows']-1} | {phase(definition,row)} | fingers contacting {contacts}/5",font=fonts[18],fill='#172333')
                        errors='not scored at reset' if row==0 else f"{arrays['pos_err_mm'][row]:.1f} mm / {arrays['ori_err_deg'][row]:.1f} deg"
                        acquired=status(measured['acquisition']['ready']) if row>=gate else 'PENDING'
                        native=f'FAIL latched at row {failure}' if failure>=0 and row>=failure else 'within native tolerance so far'
                        draw.text((16,614),f'Object error: {errors} | acquired at row {gate}: {acquired} | native: {native}',font=fonts[18],fill='#172333')
                        if definition['commanded_deg']:
                            label=f"Final complete-run gates: native {status(measured['native_success'])}; turn+contact {status(spec['delivered'])}; precision {status(measured['precision']['suitable'])}"
                            precision=measured['precision']['metrics']
                            detail=f"Final measured relative turn {spec['final_palm_relative_turn_deg']:.1f}/90 deg; shaft wobble {precision['maximum_axis_deviation_deg']:.1f} deg; tail face error {precision['tail_maximum_face_error_deg']:.1f} deg"
                        else:
                            label=f"Final complete-run gates: native {status(measured['native_success'])}; acquisition {status(measured['acquisition']['ready'])}; no turn requested"
                            detail='Native tracking success does not certify that the hammer left its support.'
                        draw.rectangle((0,641,1280,671),fill='#ffe3e5' if not measured.get('primary',False) else '#e4f2e9')
                        draw.text((16,646),label,font=fonts[18],fill='#a51e2a' if not measured.get('primary',False) else '#176033')
                        draw.text((16,680),detail,font=fonts[16],fill='#48566a')
                        if spec['clearance']:
                            clearance=spec['clearance'];actual=clearance['runs'][spec['run']]
                            detail=f"Whole-mesh minimum above table: reference {clearance['nominal_reference_minimum_clearance_mm']:.2f} mm; S0 {actual['actual_minimum_clearance_mm']:.2f} mm. Unsupported turn NOT confirmed."
                        else:
                            detail='Hammer remains on the table: native PASS is a false acceptance for acquired-and-ready.'
                        draw.text((16,707),detail,font=fonts[16],fill='#a51e2a')
                        draw.text((16,738),'Saved-pose replay only. Flat bench, no arm or nails. Post-failure motion is not task success.',font=fonts[16],fill='#48566a')
                        writer.append_data(np.asarray(canvas))
                        if row in spec['snapshots']: snaps.append(canvas.copy())
                        if row%300==0:print(f'{stem}: row {row}/{spec["rows"]-1}',flush=True)
                sheet=Image.new('RGB',(1280,384*((len(snaps)+1)//2)),'white')
                for i,frame in enumerate(snaps): sheet.paste(frame.resize((640,384),Image.Resampling.LANCZOS),((i%2)*640,(i//2)*384))
                sheet.save(ASSETS/(stem+'_contact_sheet.jpg'),quality=92)
                with imageio.get_reader(mp4,input_params=['-threads','1']) as reader:
                    metadata=reader.get_meta_data();count=sum(1 for _ in reader)
                assert count==spec['rows'] and metadata['fps']==50
                receipt['videos'].append(dict(name=stem,frames=count,fps=50,duration_s=count/50,sha256=R.sha(mp4),bytes=mp4.stat().st_size))
        receipt['completed']=True
    except BaseException as error:
        receipt['failure']=f'{type(error).__name__}: {error}'
        raise
    finally:
        receipt['protocol_sha256']=R.sha(ROOT/'render_protocol.json')
        R.write_json(ROOT/'render_receipt.json',receipt)
    print(json.dumps(receipt,indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--prepare',action='store_true');p.add_argument('--lock-fd',type=int,default=-1)
    args=p.parse_args()
    if args.prepare:prepare()
    else:render(args.lock_fd)
