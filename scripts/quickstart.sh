#!/usr/bin/env bash
# Quickstart wrapper cho macOS / Linux (hoặc Git Bash trên Windows)
# Cách dùng: ./scripts/quickstart.sh [antigravity|claude-code|cursor|windsurf|chatgpt|claude-web|all]

set -euo pipefail

ADE="${1:-all}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if ! command -v python3 >/dev/null 2>&1; then
  echo "[LOI] Can Python 3 de chay bo cai dat tu dong."
  exit 1
fi

echo "==> Khoi tao AI Onboarding Kit cho ADE: ${ADE}"
python3 "${SCRIPT_DIR}/onboard.py" --init --ade "${ADE}"
echo ""
python3 "${SCRIPT_DIR}/onboard.py" --doctor || true
echo ""
echo "Hoan tat buoc khoi tao! Bay gio hay mo AI App cua ban va nhan: 'Bat dau onboard cho toi.'"
