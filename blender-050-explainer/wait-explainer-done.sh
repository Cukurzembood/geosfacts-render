#!/bin/bash
# Wait for GH run 46283909692 to complete; poll every 10 min, max ~5h.
RUN=46283909692
for i in $(seq 1 30); do
  ST=$(gh run view $RUN -R Cukurzembood/geosfacts-render --json status,conclusion -q '.status + "/" + (.conclusion // "-")' 2>/dev/null || echo UNKNOWN)
  echo "$(date -u '+%H:%M') UTC run $RUN $ST"
  case "$ST" in completed/*) echo "DONE $ST"; exit 0;; esac
  sleep 600
done
echo "TIMEOUT after ~5h polling"
exit 1
