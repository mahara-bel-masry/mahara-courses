#!/bin/bash
# regenerate every .out twice and compare; prints "same" per script.
set -e
cd "$(dirname "$0")"
for s in dv_netdeep dv_headers dv_payload dv_fail dv_cache dv_exc dv_fullsession exp_cache exp_gone exp_payload; do
  node "$s.cjs" > "$s.out" 2>/dev/null
  node "$s.cjs" > "$s.out.2" 2>/dev/null
  if cmp -s "$s.out" "$s.out.2"; then echo "$s same"; else echo "$s DIFF"; fi
  mv "$s.out.2" "$s.out"
done
