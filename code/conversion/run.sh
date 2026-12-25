#!/usr/bin/env bash
# Re-run the BIDS conversion of mendeley_h52s5bvb43 from a local download of Mendeley Data 10.17632/h52s5bvb43.1 (converter commit 4efc8a880f).
# usage: bash code/conversion/run.sh <deposit root (this dataset)> <new output dir> [work dir]
# Needs python 3.12 with code/conversion/requirements.txt. The converter reads the census record of the release
# (code/conversion/inputs/); reproduce.py points it at SOURCE_DIR instead of the campaign path
# (<PATH_TO_DATA>/fnirs500-20261103/data/mendeley/h52s5bvb43). Archives are staged (extracted) into the work dir. Output is a new BIDS tree; compare with this one.
set -euo pipefail
ROOT=$(cd "$1" && pwd); OUT=$2; WORK=${3:-$(mktemp -d)}
HERE=$ROOT/code/conversion
cd "$HERE/scripts"
python "$HERE/reproduce.py" --id mendeley_h52s5bvb43 --source "${SOURCE_DIR:?set SOURCE_DIR to the downloaded release}" --inputs "$HERE/inputs" \
  --out "$OUT" --work "$WORK" --config "fnirs_bids/configs/mendeley_h52s5bvb43.json" --commit 4efc8a880f
