#!/usr/bin/env bash
# Dedicated portability gate; no silent skip. Run on a fresh CI checkout.
set -euo pipefail
cd "$(dirname "$(realpath "$0")")"
sha256sum -c SHA256SUMS.txt
[[ ! -e results && ! -e build ]]
mkdir results build
trap 'rc=$?; echo "$rc" >results/exit_status.txt; find results -type f ! -name SHA256SUMS.txt -print0 | sort -z | xargs -0 sha256sum >results/SHA256SUMS.txt; zip -qr Resultados_Opt12_Portable_CI.zip results; exit "$rc"' EXIT
export LC_ALL=C
{ clang --version; node --version; python3 --version; } >results/environment.txt
printf '%s\n' full >results/campaign.txt
cp SHA256SUMS.txt results/input.sha256
timeout -k 10s 10m python3 -u prepare12.py | tee results/preparation.log
timeout -k 5s 2m clang --target=wasm32 -O3 -nostdlib -Wl,--no-entry -Wl,--export=portable_solve -Wl,--export=portable_prime -Wl,--export=result_p -Wl,--export=result_q -Wl,--export=result_steps -Wl,--export=result_evals -Wl,--strip-all portable.c -o build/portable.wasm >results/wasm_build.log 2>&1
sha256sum portable.wasm build/portable.wasm >results/wasm_hashes.txt
timeout -k 10s 30m node validate_wasm12.cjs | tee results/wasm_checks.log
WASM_FILE=build/portable.wasm WASM_TAG=local timeout -k 10s 30m node validate_wasm12.cjs | tee results/wasm_local_checks.log
cmp results/wasm_bundled.csv results/wasm_local.csv
printf 'PASS: bundled and rebuilt portable backends agree on complete outputs.\n' | tee results/portable_gate.txt
