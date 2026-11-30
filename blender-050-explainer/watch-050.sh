#!/bin/bash
# Watch the 050 explainer GH render (run 46352321771): poll every 5 min,
# log status to render-watch-050.log, exit when the run completes.
# Run detached: nohup ./watch-050.sh > /dev/null 2>&1 &
# If this watcher is killed (runtime SIGTERM ~2h), relaunch it — it resumes
# from the run's live status, nothing is lost.
cd "$(dirname "$0")"
RUN=46352321771
while true; do
  ST=$(gh run view $RUN --repo Cukurzembood/geosfacts-render --json status,conclusion -q '.status + "/" + (.conclusion // "-")' 2>/dev/null || echo "UNKNOWN")
  echo "$(date '+%Y-%m-%d %H:%M:%S WIB') run $RUN $ST" >> render-watch-050.log
  JOBS=$(gh run view $RUN --repo Cukurzembood/geosfacts-render --json jobs -q '[.jobs[] | .name + ":" + (.conclusion // .status)] | join(" ")' 2>/dev/null || echo "?")
  echo "  jobs: $JOBS" >> render-watch-050.log
  case "$ST" in
    completed/*) echo "RENDER $ST $(date)" >> render-watch-050.log; break ;;
  esac
  sleep 300
done
