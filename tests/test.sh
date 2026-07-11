#!/bin/bash
set -euo pipefail

# Create the required verifier output directory
mkdir -p /logs/verifier

# Run the tests and emit a CTRF report. The pytest-json-ctrf plugin registers
# the '--ctrf <path>' flag (verified against the pinned 0.3.5 source), not
# '--json-ctrf'. Run pytest as an 'if' condition so a test failure does not
# trip 'set -e' before we get a chance to record the reward.
if pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json; then
  echo "1.0" > /logs/verifier/reward.txt
else
  echo "0.0" > /logs/verifier/reward.txt
fi
