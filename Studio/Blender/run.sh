#!/usr/bin/env bash
# Builds one item in Blender, checks it, writes it for the kit and takes pictures. One Blender at a time on this PC: the others wait in a line.
#   bash run.sh phones dialtone500                         six pictures: real, fake, front, back, side, from above -> Studio/Export/blender/dialtone500.jpg, and the .blend file
#   bash run.sh phones dialtone500 close 20 10 3 0 8 2      one big picture: azimuth, height angle, zoom, point to look at (x y z). "fake" at the end = the fake
#   bash run.sh phones dialtone500 quick                    only build and check, no picture
cd "$(dirname "$0")" || exit 1
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
LOCK="${TEMP:-/tmp}/rof_blender.lock"
for ((i = 0; i < 400; i++)); do
	if mkdir "$LOCK" 2> /dev/null; then echo $$ > "$LOCK/pid"; break; fi
	old=$(cat "$LOCK/pid" 2> /dev/null); age=$(( $(date +%s) - $(stat -c %Y "$LOCK" 2> /dev/null || date +%s) ))
	if [ "$age" -gt 240 ] || { [ -n "$old" ] && [ "$age" -gt 5 ] && ! kill -0 "$old" 2> /dev/null; }; then rm -f "$LOCK/pid"; rmdir "$LOCK" 2> /dev/null; continue; fi
	sleep 0.5
done
[ "$(cat "$LOCK/pid" 2> /dev/null)" = $$ ] || { echo "Blender is busy for too long"; exit 1; }
trap 'rm -f "$LOCK/pid"; rmdir "$LOCK" 2> /dev/null' EXIT
timeout 200 "$B" -b --factory-startup -noaudio --python-exit-code 1 -P "$(cygpath -w "$PWD/rof.py")" -- "$@" < /dev/null 2>&1 | grep -v "^Blender \|^$\|render  \|Read prefs\|Saved:\|Info: \|reports  \|^Color management" | cut -c1-400
