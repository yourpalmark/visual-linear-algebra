#!/usr/bin/env bash
# Build the static reading site into site/_build/html.
#
#   1. Run each lesson top to bottom and save it as a notebook with its figures embedded
#      (the same jupytext call the tests use). The lessons themselves stay plain MyST text.
#   2. Turn those executed notebooks into HTML with MyST (Jupyter Book 2's engine).
#   3. Build a JupyterLite copy of the lessons (Python running in the browser) into
#      _build/html/live, so every page can offer "Run this lesson live".
#   4. Pin the pages to the dark theme and add the live button; the book theme has no setting
#      for either.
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

# JupyterLite gets its own environment: the full student environment carries JupyterLab and its
# extensions, and one of them kept the Pyodide kernel from registering when I tried it.
LITE_ENV="$PWD/_build/lite-env"
lite() { UV_PROJECT_ENVIRONMENT="$LITE_ENV" uv run --no-default-groups --group site "$@"; }

rm -rf _build/live-contents _build/live-wheel _build/lite
# The builder's cache outlives the output folder, and with it in place a rebuild silently skips
# merging our settings.
rm -f .jupyterlite.doit.db
lite python live_lessons.py _build/live-contents >/dev/null
uv build --wheel .. --out-dir _build/live-wheel >/dev/null
mkdir -p _build/lite/pypi && cp _build/live-wheel/*.whl _build/lite/pypi/
cp overrides.json _build/lite/  # dark, like the rest of the site
cp jupyter-lite.json _build/lite/  # lets live-kernel.js reach the app
lite jupyter lite build --lite-dir "$PWD/_build/lite" --contents "$PWD/_build/live-contents" \
  --output-dir "$PWD/_build/html/live"

# A first visit can leave a live lesson with no kernel; see live-kernel.js.
cp live-kernel.js _build/html/live/live-kernel.js
perl -pi -e 's{</body>}{<script defer src="../live-kernel.js"></script></body>}' \
  _build/html/live/notebooks/index.html
grep -q live-kernel.js _build/html/live/notebooks/index.html # fail loudly if the page changed
grep -q '"exposeAppInBrowser": *true' _build/html/live/jupyter-lite.json

# The button's script sits beside the pages; every page loads it.
cp live-button.js _build/html/live-button.js
BASE="${BASE_URL:-}"
find _build/html -maxdepth 2 -name '*.html' -not -path '_build/html/live/*' -exec \
  perl -pi -e "s{</head>}{<script defer src=\"${BASE}/live-button.js\"></script></head>}" {} +

# The theme only picks a colour scheme when <html> has no class yet.
find _build/html -name '*.html' -exec perl -pi -e 's/<html lang="en" class=""/<html lang="en" class="dark"/' {} +
