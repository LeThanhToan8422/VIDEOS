#!/bin/bash
# usage (from anywhere): bash studio/tools/kaggle_run.sh ep02
# ONE key only (key 1; don't rotate keys). Push; if not RUNNING after ~15s -> delete + re-push; at RUNNING wait for COMPLETE, then download wavs to build/<ep>/wavs.
EP=${1:-ep02}
cd "$(dirname "$0")/../.."
DIR=episodes/$EP/voice
REF=$(python -c "import json;print(json.load(open('$DIR/kernel-metadata.json'))['id'])")
export KAGGLE_API_TOKEN=$(python -c "import json;print(json.load(open('.secrets/kaggle_keys.json'))['keys'][0])")
for try in $(seq 1 80); do
  echo "== try $try"; kaggle kernels push -p $DIR 2>&1 | tail -1
  state=queued
  for w in 1 2 3; do
    sleep 5; s=$(kaggle kernels status $REF 2>&1 | tail -1); echo "  check $w: $s"
    case "$s" in *RUNNING*|*COMPLETE*) state=ok; break;; *ERROR*) state=err; break;; esac
  done
  if [ $state = ok ]; then echo "RUNNING"
    for i in $(seq 1 120); do s=$(kaggle kernels status $REF 2>&1 | tail -1); echo "wait: $s"
      case "$s" in *COMPLETE*) echo DONE; mkdir -p build/$EP/wavs; PYTHONIOENCODING=utf-8 kaggle kernels output $REF -p build/$EP/wavs; exit 0;; *ERROR*|*CANCEL*) echo FAILED; exit 1;; esac; sleep 15; done; exit 1; fi
  echo "  not running -> delete + re-push"; kaggle kernels delete $REF -y 2>&1 | tail -1; sleep 2
done
