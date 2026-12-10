#!/bin/bash
# build + render a pass: tmp/saiga12/run.sh pN [samples] [render args...]
cd /c/Users/jenek/Zomboid/Workshop/GoMExtensionGunsOfTien
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
P=$1; S=${2:-8}; shift; shift
"$B" -b --factory-startup -P scripts/post93/build_saiga12.py -- --samples $S 2>&1 | grep -i 'error\|Traceback\|tris\|line \|assert' | head -30
mkdir -p tmp/saiga12/$P
"$B" -b --factory-startup -P scripts/post93/render_saiga12.py -- "C:/Users/jenek/Zomboid/Workshop/GoMExtensionGunsOfTien/tmp/saiga12/$P" "$@" 2>&1 | grep -i 'error\|Traceback' | head
ls tmp/saiga12/$P | wc -l
