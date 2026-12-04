#!/usr/bin/env bash
# Phase 0 check: the API status endpoint (direct and through the web proxy) reports
# Postgres and Redis reachable, and the web shell HTML is served.
set -euo pipefail
API=${API:-http://127.0.0.1:8000}
WEB=${WEB:-http://127.0.0.1:8080}

echo "== GET $API/api/v1/status"
status=$(curl -fsS "$API/api/v1/status")
echo "$status" | python3 -m json.tool
echo "$status" | python3 -c 'import json,sys; s=json.load(sys.stdin); assert s["ok"], s["deps"]'

echo "== GET $WEB/api/v1/status (through Caddy)"
curl -fsS "$WEB/api/v1/status" \
  | python3 -c 'import json,sys; s=json.load(sys.stdin); assert s["ok"]; print("ok:", s["ok"], s["deps"])'

echo "== GET $WEB/"
curl -fsS "$WEB/" | grep -q '<div id="root"></div>'
echo "web shell served"

echo "== GET $WEB/journal (SPA fallback)"
curl -fsS "$WEB/journal" | grep -q '<div id="root"></div>'
echo "SPA fallback ok"

echo "SMOKE PASSED"
