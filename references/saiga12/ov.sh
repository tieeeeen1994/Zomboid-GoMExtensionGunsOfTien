#!/bin/bash
# overlays of a pass's crops on R1: tmp/saiga12/ov.sh pN
cd /c/Users/jenek/Zomboid/Workshop/GoMExtensionGunsOfTien
D=tmp/saiga12/$1
O="python -I scripts/photo_overlay.py references/saiga12/grids/r1_bright.png 1756 591 1.8516"
$O -10 210 60 150 $D/saiga12_crop_nose.png $D/ov_nose.png --flip --mirror --zoom 3
$O 180 420 55 150 $D/saiga12_crop_handguard.png $D/ov_handguard.png --flip --mirror --zoom 3
$O 380 680 40 150 $D/saiga12_crop_receiver.png $D/ov_receiver.png --flip --mirror --zoom 3
$O 380 520 -85 80 $D/saiga12_crop_magazine.png $D/ov_magazine.png --flip --mirror --zoom 3
$O 500 680 -50 70 $D/saiga12_crop_grip.png $D/ov_grip.png --flip --mirror --zoom 3
$O 510 610 20 72 $D/saiga12_crop_guard.png $D/ov_guard.png --flip --mirror --zoom 6
$O 640 915 -15 145 $D/saiga12_crop_stock.png $D/ov_stock.png --flip --mirror --zoom 3
