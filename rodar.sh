#!/usr/bin/env bash
# Um comando para subir o LocoMat (Linux/macOS).
set -euo pipefail
cd "$(dirname "$0")"

if command -v docker >/dev/null 2>&1; then
  exec docker compose up --build
fi

if [[ ! -d .venv ]]; then
  python3 -m venv .venv
fi
# shellcheck disable=SC1091
source .venv/bin/activate
pip install -r requirements.txt
exec flask --app locomat run
