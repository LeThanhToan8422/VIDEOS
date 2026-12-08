#!/bin/bash
# ONE key only (key 1, user's rule: don't rotate keys). Push; if QUEUED after ~60s -> delete + re-push; stop retrying at RUNNING, then wait for COMPLETE.
cd /d/Projects/VIDEOS/studio
DIR=${1:-kaggle_tts}
REF=${2:-minchill/vieneu-haidang-tts}
export KAGGLE_API_TOKEN=$(python -c "import json;print(json.load(open('../.secrets/kaggle_keys.json'))['keys'][0])")
for try in $(seq 1 80); do
  echo "== try $try"; kaggle kernels push -p $DIR 2>&1 | tail -1
  state=queued
  for w in 1 2 3; do
    sleep 5; s=$(kaggle kernels status $REF 2>&1 | tail -1); echo "  check $w: $s"
    case "$s" in *RUNNING*|*COMPLETE*) state=ok; break;; *ERROR*) state=err; break;; esac
  done
  if [ $state = ok ]; then echo "RUNNING"
    for i in $(seq 1 120); do s=$(kaggle kernels status $REF 2>&1 | tail -1); echo "wait: $s"
      case "$s" in *COMPLETE*) echo DONE; exit 0;; *ERROR*|*CANCEL*) echo FAILED; exit 1;; esac; sleep 15; done; exit 1; fi
  echo "  not running -> delete + re-push"; kaggle kernels delete $REF -y 2>&1 | tail -1; sleep 2
done
