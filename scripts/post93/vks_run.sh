#!/bin/sh
# build and render one pass of the VKS: scripts/post93/vks_run.sh PASS_DIR_NAME [render flags]
set -e
cd "$(dirname "$0")/../.."
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
OUT="$(pwd -W 2>/dev/null || pwd)/references/vks/passes/$1"
shift
mkdir -p "references/vks/passes/$(basename "$OUT")"
"$B" -b --factory-startup -P scripts/post93/build_vks.py -- --samples 8 2>&1 | grep -E "tris|Error|Traceback|line [0-9]" || true
"$B" -b --factory-startup -P scripts/post93/render_vks.py -- "$OUT" "$@" 2>&1 | grep -E "Error|Traceback|line [0-9]" || true
