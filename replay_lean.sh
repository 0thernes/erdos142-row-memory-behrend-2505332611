#!/usr/bin/env bash
# Run from lean/. Keep independent certificate modules out of the same Lake invocation.
set -euo pipefail
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-1}"
for module in WitnessW WitnessS WitnessS2 WitnessS3 WitnessChecks MarkChecks Cert{00..15} CertAll; do
  lake build "RowMemoryBehrend.$module"
done
lake build RowMemoryBehrend.BridgeCore
lake build RowMemoryBehrend PalomarSolution RowMemoryBehrend.VerifyAxioms
