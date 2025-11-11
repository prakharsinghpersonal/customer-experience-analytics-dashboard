#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${PROJECT_ROOT}"

echo ">>> Creating virtual environment"
python3 -m venv .venv
source .venv/bin/activate

echo ">>> Installing dependencies"
pip install --upgrade pip
pip install -r requirements.txt

echo ">>> Running tests"
pytest

echo ">>> Executing clustering pipeline on sample data"
python -m src.cluster_analysis --input data/support_tickets_sample.csv --output reports/cluster_summary.csv --n-clusters 3

echo "Bootstrap complete. Review outputs in reports/ and tableau/."
