"""Use the existing checked 50-to-10fps GIF converter unchanged."""
import argparse
import json
from pathlib import Path
import sys

import render as current

ENCODER=Path('/tmp/t01-open-fixture-visuals-20261214/encode_web_gif.py')


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--lock-fd',type=int,required=True)
    args=parser.parse_args()
    current.R.resource_guard(args.lock_fd)
    sys.modules['render']=current.R
    existing=current.module('handoff_existing_gif_encoder',ENCODER)
    videos=json.loads((current.ROOT/'render_receipt.json').read_text())['videos']
    protocol={'script_sha256':current.R.sha(__file__),'encoder':str(ENCODER),'encoder_sha256':current.R.sha(ENCODER),
              'helper_sha256':current.R.sha(current.PREVIOUS),'sources':{v['name']:v['sha256'] for v in videos}}
    current.R.write_json(current.ROOT/'gif_protocol.json',protocol)
    outputs=[]
    for video in videos:
        source=current.ASSETS/(video['name']+'.mp4')
        assert current.R.sha(source)==video['sha256']
        outputs.append(existing.encode(source,current.ASSETS/(video['name']+'.gif'),args.lock_fd))
    current.R.write_json(current.ROOT/'gif_receipt.json',{'completed':True,'outputs':outputs})
    print(json.dumps({'completed':len(outputs),'bytes':sum(x['output_bytes'] for x in outputs)}))
