#!/usr/bin/env bash
# Build the static reading site into site/_build/html.
#
#   1. Run each lesson top to bottom and save it as a notebook with its figures embedded
#      (the same jupytext call the tests use). The lessons themselves stay plain MyST text.
#   2. Turn those executed notebooks into HTML with MyST (Jupyter Book 2's engine).
#   3. Pin the pages to the dark theme; the book theme has no setting for that.
#
# Set BASE_URL to the sub-path the site is served from, e.g. BASE_URL=/visual-linear-algebra
set -euo pipefail
cd "$(dirname "$0")"

MYST_VERSION=1.15.0

rm -rf lessons _build/html
mkdir lessons
for lesson in ../notebooks/[0-9][0-9]_*.md; do
  name="$(basename "$lesson" .md)"
  uv run jupytext --to ipynb --execute --run-path ../notebooks \
    --output "lessons/${name}.ipynb" "$lesson"
done

npx --yes "mystmd@${MYST_VERSION}" build --html

# The theme only picks a colour scheme when <html> has no class yet.
find _build/html -name '*.html' -exec perl -pi -e 's/<html lang="en" class=""/<html lang="en" class="dark"/' {} +
