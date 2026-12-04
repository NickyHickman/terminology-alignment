#!/bin/sh
# Refresh the skill's reference copies and map template from the repository, then zip it for claude.ai.
set -e
cd "$(dirname "$0")"
cp ../method.md ../data-model.md ../map-data-schema.md terminology-alignment/reference/
cp ../pages/alignment-map.html terminology-alignment/assets/alignment-map.html
rm -f terminology-alignment.zip
python3 -c "import shutil; shutil.make_archive('terminology-alignment', 'zip', '.', 'terminology-alignment')"
echo "Wrote skill/terminology-alignment.zip"
