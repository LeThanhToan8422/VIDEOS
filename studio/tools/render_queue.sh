#!/bin/bash
# usage: bash studio/tools/render_queue.sh   (episodes listed one per line in build/render_queue.txt; append any time)
# Renders one episode at a time, only after ep named in $AFTER (default ep31) is done and the episode has REAL narration.
cd "$(dirname "$0")/../.."
AFTER=${AFTER:-ep31}; Q=build/render_queue.txt
export PYTHONIOENCODING=utf-8 WORKERS=${WORKERS:-2}
real() { python -c "import json,sys;sys.exit(0 if json.load(open('build/$1/timeline.json',encoding='utf-8'))['real'] else 1)" 2>/dev/null; }
finish() {  # raw copy + channel intro/outro
  mkdir -p output/$1; cp build/$1/main_nobrand.mp4 output/$1/sau_dong_tien_$1_raw.mp4
  python -X utf8 studio/tools/brand.py attach output/$1/sau_dong_tien_$1_raw.mp4 output/$1/sau_dong_tien_$1.mp4
}
until [ -f build/$AFTER/main_nobrand.mp4 ]; do sleep 60; done
[ -f output/$AFTER/sau_dong_tien_$AFTER.mp4 ] || finish $AFTER
while true; do
  next=""
  for ep in $(tr -d '\r' < $Q); do [ -f output/$ep/sau_dong_tien_$ep.mp4 ] || [ -f build/$ep/FAILED ] || { real $ep && { next=$ep; break; }; }; done
  if [ -z "$next" ]; then sleep 120; continue; fi
  echo "#### $next start $(date '+%F %T')"
  if python -X utf8 studio/series/sdt/render_ep.py $next parts && python -X utf8 studio/series/sdt/render_ep.py $next concat && finish $next
  then echo "#### $next DONE $(date '+%F %T')"; else echo "#### $next FAILED"; touch build/$next/FAILED; fi
done
