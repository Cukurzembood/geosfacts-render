#!/bin/bash
# Watch the 051 explainer GH render (run 46283909692): poll every 5 min,
# log status to render-watch.log, exit when the run completes.
# Run detached: nohup ./watch-render.sh > /dev/null 2>&1 &
cd "$(dirname "$0")"
RUN=46283909692
while true; do
  ST=$(gh run view $RUN --json status,conclusion -q '.status + "/" + (.conclusion // "-")' 2>/dev/null || echo "UNKNOWN")
  echo "$(date '+%Y-%m-%d %H:%M:%S WIB') run $RUN $ST" >> render-watch.log
  JOBS=$(gh run view $RUN --json jobs -q '[.jobs[] | .name + ":" + .conclusion] | join(" ")' 2>/dev/null || echo "?")
  echo "  jobs: $JOBS" >> render-watch.log
  case "$ST" in
    completed/*) echo "RENDER $ST $(date)" >> render-watch.log; break ;;
  esac
  sleep 300
done
