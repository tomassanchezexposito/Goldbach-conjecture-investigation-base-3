#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$(realpath "$0")")/.."
D=$(mktemp -d); trap 'rm -rf "$D"' EXIT
export ASAN_OPTIONS=detect_leaks=1:halt_on_error=1 UBSAN_OPTIONS=halt_on_error=1
for cc in gcc clang; do
  echo "=== $cc scalar ==="
  "$cc" --version | head -1
  timeout 120 "$cc" -O2 tests/engine_probe15.c -lm -o "$D/probe_$cc"
  timeout 120 "$D/probe_$cc"
done
if grep -qw avx2 /proc/cpuinfo; then
  echo '=== optional AVX2 direct probe ==='
  timeout 120 gcc -O2 -DVECTOR -mavx2 tests/engine_probe15.c -lm -o "$D/probe_avx2"
  timeout 120 "$D/probe_avx2"
else echo 'SKIPPED AVX2: hardware unsupported'; fi
clang -O1 -g -fsanitize=address,undefined -fno-sanitize-recover=all tests/engine_probe15.c -lm -o "$D/probe_san"
timeout 120 "$D/probe_san"
for cc in gcc clang; do
 cxx=g++; [[ "$cc" != clang ]] || cxx=clang++
 timeout 120 "$cc" -O2 -c engine.c -o "$D/engine_$cc.o"
 timeout 120 "$cxx" -O2 -std=c++17 -pthread native_app.cpp native_factor.cpp "$D/engine_$cc.o" -lm -o "$D/native_$cc"
done
python3 tests/list_status15.py "$D/native_gcc" "$D/native_clang"
node tests/portable_status15.cjs
python3 tests/check_embedding.py
printf 'PASS Stage15 targeted correction checks\n'
