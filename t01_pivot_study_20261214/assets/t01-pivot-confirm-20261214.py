"""Supplement-aware confirmation admission; never repeat a native label."""
from pathlib import Path
import fcntl, importlib.util, json, sys
spec=importlib.util.spec_from_file_location('study','/tmp/t01-pivot-study-20261214.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
S,T,u=m.S,m.T,m.u
sys.path.insert(0,str(T/'gt'))
import gt_bench as gt

def main():
    protocol=json.loads((S/'protocol.json').read_text())
    pins=dict(protocol['source_pins'])
    for name in ['measurement_provenance_supplement.json','physics_provenance_supplement.json']:
        p=S/name;pins[str(p)]=u.sha(p);pins.update(json.loads(p.read_text())['sources'])
    audit=S/'independent_audit.json';assert audit.is_file()
    assert (S/'reference_contracts.json').is_file()
    mf=S/'confirmation_manifest.json';manifest=json.loads(mf.read_text())
    selection=json.loads((S/'confirmation_selection.json').read_text())
    assert [x['name'] for x in manifest['items']]==selection['selected']
    assert len(manifest['items'])==2 and manifest['runs']==6
    assert manifest['spread_table']==u.PERTURBATIONS
    name=m.LABEL+'_confirmation'
    assert not (gt.GT/'runs'/name).exists() and not (S/'confirmation_launch.json').exists()
    with (T/'runner/.chain.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        for p,d in pins.items():assert u.sha(p)==d,('source drift',p)
        for item in manifest['items']:assert u.sha(item['reference'])==item['reference_sha256']
        resources={'ram_available_mib':gt.ram_available_mib(),'gpu_free_mib':gt.gpu_free_mib()}
        estimate=max(4096,gt.estimate_gpu_mib(12,True))
        assert resources['ram_available_mib']>=14336 and resources['gpu_free_mib']>=estimate+4096,resources
        admission={'utc':u.now(),'state':'admitted_after_independent_screen_audit_and_complete_supplements',
            'audit_sha256':u.sha(audit),'manifest_sha256':u.sha(mf),'script_sha256':u.sha(__file__),
            'source_pins':pins,'resources':resources,'estimated_gpu_mib':estimate,'gpu_reserve_mib':4096,
            'rollouts':12,'selection_unchanged':True,'preflight_passed':True,'task_scene_executed':False}
        u.write(S/'confirmation_admission.json',admission)
        u.write(S/'confirmation_launch.json',{**admission,'run_id':name})
        try:
            table=gt.run_manifest(manifest,name,runs=6,protocol='spread',seed=42,record_hand=True,policy_batch=256)
            u.write(S/'confirmation_table.json',table)
            for p,d in pins.items():assert u.sha(p)==d,('postflight drift',p)
            u.write(S/'confirmation_completion.json',{'utc':u.now(),'run_id':name,'record_sha256':u.sha(gt.GT/'runs'/name/'record.npz'),
                'state':'completed','table_sha256':u.sha(S/'confirmation_table.json'),'task_scene_executed':False,'F_imported':False})
            print(json.dumps(table['summary'],indent=2))
        except BaseException as error:
            u.write(S/'confirmation_failure.json',{'utc':u.now(),'error_type':type(error).__name__,'error':str(error)})
            raise

if __name__=='__main__':main()
