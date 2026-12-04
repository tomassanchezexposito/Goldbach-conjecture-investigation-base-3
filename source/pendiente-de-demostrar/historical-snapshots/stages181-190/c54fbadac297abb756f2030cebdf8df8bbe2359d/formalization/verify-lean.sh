#!/usr/bin/env bash
set -euo pipefail
src="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
out="$(dirname "$src")/lean-verification-results"
mkdir -p "$out"
build="$(mktemp -d)"
trap 'rm -rf "$build"' EXIT
export LEAN_PATH="$build${LEAN_PATH:+:$LEAN_PATH}"

{
  lean --version
  lake --version
  git rev-parse HEAD
  cat lean-toolchain
  test "$(git rev-parse HEAD)" = fc4f59e577feb1a4956671bc04ac18aaaf8cd842
  test "$(cat lean-toolchain)" = leanprover/lean4:v4.36.0
  lean --version | grep -F 'version 4.36.0'
  lean --version | grep -F '611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9'
  (cd "$src" && sha256sum -c SHA256SUMS)
} 2>&1 | tee "$out/environment.log"

for module in ThreeCaseCoverage ThreeCaseSieve ThreeCaseIntersections ThreeCaseExceptional AuditStage77 ThreeCaseObstruction ThreeCaseResidualCounting ThreeCaseSignedBalance ThreeCaseBalanceDeficit ThreeCaseBalanceCoverage ThreeCaseRefinedBalance ThreeCaseFactorCounting ThreeCaseWheel ThreeCaseMomentTransfer ThreeCaseContinuousDensity ThreeCaseExactConvolution; do
  echo "Compiling $module from source"
  started=$SECONDS
  lean --root="$src" -DwarningAsError=true -o "$build/$module.olean" "$src/$module.lean" 2>&1 | tee "$out/$module.log"
  printf "%s %s seconds\n" "$module" "$((SECONDS-started))" | tee -a "$out/module-timings.log"
done

python3 "$src/check-axioms.py" "$src" "$out" | tee "$out/axiom-summary.log"
(cd "$src" && sha256sum -c SHA256SUMS) | tee "$out/final-hashes.log"
sha256sum "$src/ThreeCaseObstruction.lean" | tee "$out/stage81-hash.log"
sha256sum "$src/ThreeCaseResidualCounting.lean" | tee "$out/stage87-hash.log"
sha256sum "$src"/ThreeCaseSignedBalance.lean "$src"/ThreeCaseBalanceDeficit.lean "$src"/ThreeCaseBalanceCoverage.lean | tee "$out/stages88-90-hashes.log"
sha256sum "$src/ThreeCaseRefinedBalance.lean" | tee "$out/stages94-95-hash.log"
sha256sum "$src/ThreeCaseFactorCounting.lean" | tee "$out/stages99-101-hash.log"
sha256sum "$src/ThreeCaseWheel.lean" | tee "$out/stage104-hash.log"
sha256sum "$src/ThreeCaseMomentTransfer.lean" | tee "$out/stage110-hash.log"
sha256sum "$src/ThreeCaseContinuousDensity.lean" | tee "$out/stage116-hash.log"
sha256sum "$src/ThreeCaseExactConvolution.lean" | tee "$out/stages121-123-hash.log"
echo "PASS: clean compilation, 236 explicit axiom audits, source integrity verified."
