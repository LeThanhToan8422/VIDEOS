#!/bin/bash
# usage (from anywhere): bash studio/tools/kaggle_run.sh ep02        (job in episodes/ep02/voice -> build/ep02/wavs)
#                        bash studio/tools/kaggle_run.sh brand/voice (channel intro/outro voice -> build/brand/wavs)
# Key: KEY_IDX env (0 = key 1 = default; 1 = key 2 e.g. minhaydoi). Use ONE key per job; never rotate automatically. OUTDIR env overrides the download dir. Push; if not RUNNING after ~8s -> delete + re-push; at RUNNING wait for COMPLETE, then download wavs to build/<ep>/wavs.
ARG=${1:-ep02}
cd "$(dirname "$0")/../.."
if [ -f "$ARG/kernel-metadata.json" ]; then DIR=$ARG; EP=$(dirname "$ARG"); else EP=$ARG; DIR=episodes/$EP/voice; fi
export KAGGLE_API_TOKEN=$(python -c "import json;print(json.load(open('.secrets/kaggle_keys.json'))['keys'][${KEY_IDX:-0}])")
OWNER=$(kaggle config view 2>&1 | grep -i username | sed 's/.*: *//' | tr -d ' ')
SLUG=$(python -c "import json;print(json.load(open('$DIR/kernel-metadata.json'))['id'].split('/')[1])")
REF=$OWNER/$SLUG
# push from a temp copy whose id uses the owner of the chosen key
PUSHDIR=build/_push_$$; mkdir -p $PUSHDIR; cp -r "$DIR"/. "$PUSHDIR"/; python -c "
import json;p='$PUSHDIR/kernel-metadata.json';m=json.load(open(p));m['id']='$REF';json.dump(m,open(p,'w'))"
DIR=$PUSHDIR
OUTDIR=${OUTDIR:-build/$EP/wavs}
for try in $(seq 1 80); do
  echo "== try $try"; out=$(kaggle kernels push -p $DIR 2>&1); echo "$out" | grep -vi "^warning" | tail -2
  case "$out" in *429*|*"Too Many Requests"*) echo "  rate limited -> wait 300s"; sleep 300; continue;; esac
  state=queued
  for w in 1 2 3 4; do
    sleep 2; s=$(kaggle kernels status $REF 2>&1 | grep 'has status' | tail -1); echo "  check $w: $s"
    case "$s" in *RUNNING*|*COMPLETE*) state=ok; break;; *ERROR*) state=err; break;; esac
  done
  if [ $state = ok ]; then echo "RUNNING"
    for i in $(seq 1 120); do s=$(kaggle kernels status $REF 2>&1 | grep 'has status' | tail -1); echo "wait: $s"
      case "$s" in *COMPLETE*) echo DONE; mkdir -p $OUTDIR; PYTHONIOENCODING=utf-8 kaggle kernels output $REF -p $OUTDIR; exit 0;; *ERROR*|*CANCEL*) echo FAILED; exit 1;; esac; sleep 15; done; exit 1; fi
  echo "  not running -> delete + re-push"; kaggle kernels delete $REF -y 2>&1 | tail -1; sleep 1
done
