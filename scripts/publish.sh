#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage: scripts/publish.sh <github-user>/<repo-name>"
  exit 1
fi

REPO_SLUG="$1"
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${PROJECT_ROOT}"

if [[ ! -d .git ]]; then
  git init
fi

git add .
if ! git diff --cached --quiet; then
  git commit -m "Initial commit: CX analytics dashboard"
fi

git branch -M main
if ! git remote get-url origin >/dev/null 2>&1; then
  git remote add origin "git@github.com:${REPO_SLUG}.git"
fi

git push -u origin main
