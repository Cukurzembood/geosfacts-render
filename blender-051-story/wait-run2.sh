#!/bin/bash
# Wait for run 46254813862 to complete (polls every 5 min, max ~4h).
# Prints final status + per-chunk conclusions when done.
RUN_ID=46254813862
cd "$HOME/workspace/github-skills-test/gh-render-work" || exit 1
for i in $(seq 1 48); do
  S=$(gh run view "$RUN_ID" --json status,conclusion -q '.status + "/" + (.conclusion // "-")' 2>/dev/null)
  echo "$(date -u +%FT%TZ) $S"
  case "$S" in
    completed/*) break ;;
  esac
  sleep 300
done
gh run view "$RUN_ID" --json jobs -q '.jobs[] | .name + " " + .status + " " + (.conclusion // "-")'
echo "WAIT_DONE $S"
