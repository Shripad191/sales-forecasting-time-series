#!/usr/bin/env bash
set -euo pipefail

python - <<'PY'
from cmdstanpy import install_cmdstan
print("Installing CmdStan (this can take several minutes)...")
install_cmdstan()
print("CmdStan installed.")
PY
