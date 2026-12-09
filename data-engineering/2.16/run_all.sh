#!/usr/bin/env bash
# بيشغّل كل خطوات اللاب على API محلي على الجهاز، ويطبع الخطوات اللي فشلت.
set -u
PY="${1:-python3}"
PORT="${LAB_PORT:-8123}"
cd "$(dirname "$0")"
OUT=$(mktemp -d)
"$PY" api_server.py "$PORT" > /tmp/de216-server.log 2>&1 &
SRV=$!
trap 'kill $SRV 2>/dev/null' EXIT
for i in $(seq 1 50); do
  "$PY" - "$PORT" <<'PYWAIT' && break
import socket, sys
s = socket.socket()
s.settimeout(0.2)
try:
    s.connect(("127.0.0.1", int(sys.argv[1])))
except OSError:
    sys.exit(1)
PYWAIT
  sleep 0.1
done
export LAB_API="http://127.0.0.1:$PORT"
fail=0
for f in p*.py; do
  name=$(basename "$f" .py)
  "$PY" "$f" > "$OUT/$name.out" 2>&1 || { echo "step $name failed"; fail=$((fail+1)); }
done
echo "steps: $(ls p*.py | wc -l) · failed steps: $fail"
echo "outputs: $OUT"
