#!/bin/bash
# Build the pages and push them; GitHub Pages redeploys in about a minute.
#   SUPPORT_EMAIL=you@example.com ./publish.sh ["what changed"]
set -e
cd "$(dirname "$0")"
python3 build.py
git add -A
git diff --cached --quiet && { echo "Nothing to publish."; exit 0; }
git commit -qm "${1:-Update the site}"
git push -q origin main
echo "Pushed. Live in about a minute: https://codyni123.github.io/waitly-site/"
