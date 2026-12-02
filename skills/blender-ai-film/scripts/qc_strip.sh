#!/bin/bash
# Build a timestamped strip of frames from a rendered take, for checking motion and continuity.
#
# usage: qc_strip.sh NAME URL_OR_DASH [FPS] [COLS] [ROWS] [WIDTH]
#   NAME         short name; the video is saved as NAME.mp4 and the strip as q_NAME.jpg
#   URL_OR_DASH  result URL to download, or "-" to use an existing NAME.mp4
#   FPS          frames per second to sample (default 4)
#   COLS ROWS    grid size (default 8 x 5; needs COLS*ROWS >= seconds*FPS)
#   WIDTH        width of each frame in pixels (default 300)
#
# Prints the duration, the size of the strip and the times of any cuts found inside the take.
# A single continuous take should list no cuts.
set -e
N=$1
[ -n "$2" ] && [ "$2" != "-" ] && curl -sf -o "$N.mp4" "$2"
FPS=${3:-4}; COLS=${4:-8}; ROWS=${5:-5}; W=${6:-300}
ffmpeg -v error -y -i "$N.mp4" -vf "fps=$FPS,scale=$W:-1,drawtext=text='%{pts\:hms}':x=3:y=3:fontsize=13:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=${COLS}x${ROWS}" -frames:v 1 -q:v 7 "q_$N.jpg"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$N.mp4")
CUTS=$(ffmpeg -hide_banner -nostats -i "$N.mp4" -vf "select='gt(scene,0.3)',showinfo" -an -f null - 2>&1 | grep -o 'pts_time:[0-9.]*' | cut -d: -f2 | tr '\n' ' ')
echo "$N ${DUR}s strip=$(stat -c %s "q_$N.jpg")B cuts: ${CUTS:-none}"
