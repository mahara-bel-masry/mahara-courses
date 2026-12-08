#!/bin/sh
set -e
# شغّله من فولدر فيه m65a-p00..p02.mp4 ؛ CONCAT-parts-l65a.txt مسارات الأجزاء جواه
ffmpeg -y -v error -f concat -safe 0 -i CONCAT-parts-l65a.txt -c copy -fflags +bitexact tmp-concat.mp4
ffmpeg -y -v error -i tmp-concat.mp4 -c copy -bsf:v setts=ts=N*512 -video_track_timescale 12800 -fflags +bitexact master-plain.mp4
ffmpeg -y -v error -i master-plain.mp4 -i meta.txt -map 0:v:0 -map 0:a:0 -map_metadata 1 -map_chapters 1 -codec copy -fflags +bitexact master-final.mp4
rm -f tmp-concat.mp4
sha256sum master-plain.mp4 master-final.mp4
