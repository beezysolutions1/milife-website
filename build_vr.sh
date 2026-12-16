#!/bin/sh
# Rebuild tour-vr.js (VR headset mode for the 360° tour) from src/tour-vr.src.js.
# Needs three@0.170.0 and esbuild installed somewhere on NODE_PATH, e.g.:
#   npm i --prefix /tmp/xr three@0.170.0 esbuild@0.24.0 && NODE_PATH=/tmp/xr/node_modules sh build_vr.sh
set -e
ESB=${ESBUILD:-$(dirname "$NODE_PATH")/node_modules/.bin/esbuild}
"$ESB" src/tour-vr.src.js --bundle --format=esm --minify --target=es2020 --legal-comments=none \
  --banner:js="/* Milife 360° VR mode. Includes three.js r170 (MIT License, Copyright 2010-2024 three.js authors) */" \
  --outfile=tour-vr.js
