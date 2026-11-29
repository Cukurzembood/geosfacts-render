#!/bin/bash
# Detached watcher for the 051 story render run. Polls gh every 5 min, logs.
RUN_ID="${1:-46253701869}"
LOG="$HOME/workspace/github-skills-test/gh-render-work/blender-051-story/render-watch.log"
cd "$HOME/workspace/github-skills-test/gh-render-work" || exit 1
echo "$(date -u +%FT%TZ) WATCH_START run=$RUN_ID" >> "$LOG"
while true; do
  STATUS=$(gh run view "$RUN_ID" --json status,conclusion -q '.status + "/" + (.conclusion // "-")' 2>&1)
  echo "$(date -u +%FT%TZ) $STATUS" >> "$LOG"
  case "$STATUS" in
    completed/*) echo "$(date -u +%FT%TZ) WATCH_DONE $STATUS" >> "$LOG"; break ;;
  esac
  sleep 300
done
