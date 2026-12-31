#!/usr/bin/env bash
# REAL OR FAKE - makes one thumbnail:  bash thumbs.sh SCENE [draft|final] [key=value ...]     -> ../Export/thumbs/SCENE.png, SCENE.jpg and SCENE_small.png (as small as on Home)
#   only the words or the colors have changed: bash thumbs.sh SCENE words      (2 seconds, no Blender)          the icon: NAME=icon bash thumbs.sh slam final
cd "$(dirname "$0")" || exit 1
s=$1; q=${2:-draft}; shift 2 2>/dev/null; out=../Export/thumbs; n=${NAME:-$s}; mkdir -p $out; B="/c/Program Files/Blender Foundation/Blender 5.3"
W() { cygpath -w "$(realpath -m "$1")"; }
PS() { powershell -NoProfile -ExecutionPolicy Bypass -File "$@"; }
[ -f $out/print_solid.png ] || PS "$(W thumb_print.ps1)" -Out "$(W $out/print_solid.png)"
t=$SECONDS
[ "$q" = words ] || "$B/blender.exe" -b --factory-startup -P "$(W thumbs.py)" -- $s "$(W $out/$n.raw.png)" $q "$@" 2>&1 | grep -i "error\|traceback\|line [0-9]" | grep -v Deprecation | head -20
PS "$(W thumb_text.ps1)" -Name $n -Out "$(W $out)" && "$B/5.3/python/bin/python.exe" -I -B "$(W thumb_look.py)" $n "$(W $out)" $LOOK
ffmpeg -nostdin -v error -y -i $out/$n.png -q:v 2 $out/$n.jpg; ffmpeg -nostdin -v error -y -i $out/$n.png -vf scale=-2:144:flags=area $out/${n}_small.png
echo "$n $q $((SECONDS - t)) s"; ls -la $out/$n.jpg | awk '{print $5}'
