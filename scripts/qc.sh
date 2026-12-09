#!/bin/bash
# usage: bash qc.sh <out_dir> video1.mp4 [video2.mp4 ...]
# writes <name>_sheet.jpg (8 frames) and prints motion smoothness (lower jerk = smoother)
FF=${FFMPEG:-ffmpeg}
out=$1; shift; mkdir -p "$out"
for f in "$@"; do
  n=$(basename "$f" .mp4)
  dur=$("$FF" -i "$f" 2>&1 | grep -o "Duration: [0-9:.]*" | cut -d' ' -f2)
  secs=$(echo "$dur" | awk -F: '{print $1*3600+$2*60+$3}')
  "$FF" -y -loglevel error -i "$f" -vf "fps=8/$secs,scale=640:-1,tile=4x2" -frames:v 1 "$out/${n}_sheet.jpg"
  j=$("$FF" -loglevel error -i "$f" -vf "scale=320:-1,format=gray,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-" -f null - | grep -o "YAVG=[0-9.]*" | cut -d= -f2 | awk '{v[NR]=$1} END{for(i=2;i<=NR;i++){d=v[i]-v[i-1];if(d<0)d=-d;if(d>m)m=d;s+=d} printf "jerk_mean=%.2f jerk_max=%.2f", s/(NR-1), m}')
  echo "$f  dur=${secs}s  $j  sheet=$out/${n}_sheet.jpg"
done
