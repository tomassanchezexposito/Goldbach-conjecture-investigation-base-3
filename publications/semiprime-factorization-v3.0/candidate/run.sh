#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$(realpath "$0")")"
sha256sum -c SHA256SUMS.txt
mode=${1:-full}; [[ "$mode" == full || "$mode" == --smoke ]] || { echo 'Use full or --smoke'; exit 2; }
[[ ! -e results && ! -e build ]] || { echo 'Use a fresh extraction directory'; exit 2; }
mkdir -p results build
archive=Resultados_Sanchez_WSL_Opt12.zip; args=(); bigrounds=10
if [[ "$mode" == --smoke ]]; then archive=Resultados_Sanchez_WSL_Opt12_SMOKE.zip; args=(--smoke); bigrounds=1; fi
trap 'rc=$?; echo "$rc" >results/exit_status.txt; find results -type f ! -name SHA256SUMS.txt -print0 | sort -z | xargs -0 sha256sum >results/SHA256SUMS.txt; zip -qr "$archive" results; echo "Result archive: $archive (exit $rc)"; exit "$rc"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
source "$HOME/investigacion-prmc/.venv/bin/activate" 2>/dev/null || true
source "$HOME/.elan/env" 2>/dev/null || true
export LC_ALL=C
cp SHA256SUMS.txt results/input.sha256
printf '%s\n' "$mode" >results/campaign.txt
{ date -Is; lscpu; free -h; clang --version; gcc --version; python3 --version; } >results/environment.txt
printf '=== Compilers and independent holdout ===\n'
timeout -k 10s 10m clang -O3 -c engine.c -o build/engine.o
timeout -k 10s 10m clang++ -O3 -std=c++17 -pthread native_app.cpp native_factor.cpp build/engine.o -lm -o build/native_app
timeout -k 10s 10m gcc -O3 -c engine.c -o build/gcc.o
timeout -k 10s 10m g++ -O3 -std=c++17 -pthread native_app.cpp native_factor.cpp build/gcc.o -lm -o build/native_gcc
timeout -k 10s 10m clang -O1 -g -fsanitize=address,undefined -fno-sanitize-recover=all -c engine.c -o build/san.o
timeout -k 10s 10m clang++ -O1 -g -fsanitize=address,undefined -fno-sanitize-recover=all -std=c++17 -pthread native_app.cpp native_factor.cpp build/san.o -lm -o build/native_san
timeout -k 10s 10m clang++ -O3 -std=c++17 big11.cpp -o build/big
export ASAN_OPTIONS=detect_leaks=1:halt_on_error=1
export UBSAN_OPTIONS=halt_on_error=1
printf '=== Independent fixtures ===\n'
timeout -k 10s 10m python3 -u prepare12.py "${args[@]}" | tee results/preparation.log
printf '=== Native oracle, scaling and compiler comparisons ===\n'
timeout -k 10s 90m python3 -u validate12.py "${args[@]}" | tee results/native_checks.log
printf '=== Multiprecision equal position budget ===\n'
/usr/bin/time -v -o results/rss_big.txt timeout -k 10s 20m build/big "$bigrounds" <results/fixtures/big.txt 2>results/big_outputs.csv | tee results/big_bench.csv
printf '=== Memory and concurrency ===\n'
awk -F, 'NR>1 {print $1}' results/fixtures/balanced.csv >build/memory.txt
for w in 1 4 8 16 20; do /usr/bin/time -v -o "results/rss_native_w${w}.txt" timeout -k 10s 5m build/native_app --workers "$w" <build/memory.txt >/dev/null 2>"results/memory_native_w${w}.log"; done
if command -v valgrind >/dev/null; then
 seq 4 2000 >build/valgrind_input.txt
 timeout -k 10s 5m valgrind --error-exitcode=99 --leak-check=full --log-file=results/valgrind.log build/native_app --workers 4 <build/valgrind_input.txt >/dev/null 2>results/valgrind_stderr.log
 timeout -k 10s 5m valgrind --error-exitcode=99 --leak-check=full --log-file=results/valgrind_list.log build/native_app --list results/fixtures/list_sparse.txt <build/valgrind_input.txt >/dev/null 2>results/valgrind_list_stderr.log
else echo 'SKIPPED: Valgrind unavailable' >results/valgrind.log; fi
printf '=== Portable backend (independent gate) ===\n'
if timeout -k 5s 2m clang --target=wasm32 -O3 -nostdlib -Wl,--no-entry -Wl,--export=portable_solve -Wl,--export=portable_prime -Wl,--export=result_p -Wl,--export=result_q -Wl,--export=result_steps -Wl,--export=result_evals -Wl,--strip-all portable.c -o build/portable.wasm >results/wasm_build.log 2>&1; then
 echo 'PASS local wasm build' >>results/wasm_build.log; sha256sum portable.wasm build/portable.wasm >results/wasm_hashes.txt
else echo 'SKIPPED local compilation: compiler/linker unavailable or failed' >>results/wasm_build.log; fi
if command -v node >/dev/null; then
 timeout -k 10s 30m node validate_wasm12.cjs "${args[@]}" | tee results/wasm_checks.log
 if [[ -f build/portable.wasm ]]; then WASM_FILE=build/portable.wasm WASM_TAG=local timeout -k 10s 30m node validate_wasm12.cjs "${args[@]}" | tee results/wasm_local_checks.log; cmp results/wasm_bundled.csv results/wasm_local.csv; fi
else echo 'SKIPPED: Node unavailable; CI gate remains open' >results/wasm_checks.log; fi
printf '=== Replay formal model checks ===\n'
formal_fail=0
if python3 -c 'import z3' 2>/dev/null; then
 for module in check_partition check_portable_z3; do if timeout -k 10s 5m python3 "$module.py" >"results/$module.log" 2>&1; then echo "$module PASS" >>results/z3_status.txt; else echo "$module FAIL" >>results/z3_status.txt; formal_fail=1; fi; done
else echo 'SKIPPED: Z3 unavailable' >results/z3_status.txt; fi
mathlib="$HOME/investigacion-prmc/mathlib4"
if command -v lake >/dev/null && [[ -d "$mathlib/.git" ]] && [[ "$(git -C "$mathlib" rev-parse HEAD)" == fc4f59e577feb1a4956671bc04ac18aaaf8cd842 ]]; then
 for module in ParallelValidationDraft PortableArithmeticDraft; do src="$PWD/$module.lean"; expected=1; [[ "$module" != PortableArithmeticDraft ]] || expected=2; if (cd "$mathlib"; lean --version; timeout -k 10s 5m lake env lean "$src") >"results/$module.log" 2>&1 && ! grep -Eq 'sorryAx|declaration uses .sorry.' "results/$module.log" && python3 audit_lean.py "results/$module.log" "$expected"; then echo "$module PASS" >>results/lean_status.txt; else echo "$module FAIL" >>results/lean_status.txt; formal_fail=1; fi; done
else echo 'SKIPPED: pinned local Mathlib or Lake unavailable' >results/lean_status.txt; fi
timeout -k 10s 10m python3 review12.py results | tee results/independent_review.log
printf '=== Campaign finished; formal_fail=%s ===\n' "$formal_fail"
if (( formal_fail )); then exit 3; fi
