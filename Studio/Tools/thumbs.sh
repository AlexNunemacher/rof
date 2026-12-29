#!/usr/bin/env bash
# REAL OR FAKE - renders one thumbnail:  bash thumbs.sh SCENE [draft|final] [key=value ...]     -> ../Export/thumbs/SCENE.png, SCENE.jpg (with a little glow) and SCENE_small.jpg (as small as on Home)
cd "$(dirname "$0")" || exit 1
s=$1; q=${2:-draft}; shift 2 2>/dev/null; out=../Export/thumbs; n=${NAME:-$s}; mkdir -p $out
W() { cygpath -w "$(realpath -m "$1")"; }
[ -f $out/print_solid.png ] || powershell -NoProfile -ExecutionPolicy Bypass -File "$(W thumb_print.ps1)" -Out "$(W $out/print_solid.png)"
t=$SECONDS
"/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b --factory-startup -P "$(W thumbs.py)" -- $s "$(W $out/$n.raw.png)" $q "$@" 2>&1 | grep -i "error\|traceback\|line [0-9]" | grep -v Deprecation | head -20
ffmpeg -nostdin -v error -y -i $out/$n.raw.png -filter_complex "[0]format=gbrp,split[a][b];[b]curves=all='0/0 0.72/0 1/0.75',gblur=sigma=14[g];[a][g]blend=all_mode=screen:all_opacity=0.55,eq=contrast=1.03:saturation=1.06,format=rgb24" -frames:v 1 $out/$n.png
ffmpeg -nostdin -v error -y -i $out/$n.png -q:v 2 $out/$n.jpg; ffmpeg -nostdin -v error -y -i $out/$n.png -vf scale=-2:144:flags=area $out/${n}_small.png
echo "$n $q $((SECONDS - t)) s"; ls -la $out/$n.jpg | awk '{print $5}'
