"""Run fnirs_bids.convert with the bundled census inputs and a local download as the release root (enrich lane)."""
import argparse, json, os, sys
ap = argparse.ArgumentParser()
for k in ('--id', '--source', '--inputs', '--out', '--work', '--config', '--commit'):
    ap.add_argument(k, required=k not in ('--config',))
a = ap.parse_args()
sys.path.insert(0, os.getcwd())
from fnirs_bids import convert as C
plan = json.load(open(os.path.join(a.inputs, 'plan_row.json')))
row = json.load(open(os.path.join(a.inputs, 'census_row.json')))
old = plan['local_path'].rstrip('/')
src = os.path.abspath(a.source)
def reroot(x):
    if isinstance(x, str):
        return x.replace(old, src)
    if isinstance(x, list):
        return [reroot(v) for v in x]
    if isinstance(x, dict):
        return {k: reroot(v) for k, v in x.items()}
    return x
plan = reroot(plan); row = reroot(row)
# Index the extracted Mendeley v1 BIDS tree without storing a participant map.
from pathlib import Path
root = Path(src)
paths = sorted(root.glob('sub-*/ses-*/nirs/*_nirs.snirf'))
if len(paths) != 20 or not (root / 'participants.tsv').is_file():
    sys.exit('Set SOURCE_DIR to the extracted BIDS root with 20 SNIRF runs and participants.tsv')
meas = {
    'recordings': [{'format': 'snirf', 'path': str(p.relative_to(root))} for p in paths],
    'participants': [{'path': 'participants.tsv'}],
    'exts': {'snirf': len(paths)},
}
C.load_plan = lambda pid: plan
C.load_row = lambda cid: row
C.load_measure = lambda cid: meas
argv = ['--id', a.id, '--out', a.out, '--work', a.work, '--commit', a.commit, '--limit', '0']
if a.config and os.path.exists(a.config):
    argv += ['--config', a.config]
sys.exit(C.main(argv))
