#!/bin/sh
# Run from video-work/ after "film.py render". Makes the two published versions; they differ on purpose, so one can work where the other fails.
set -e
OUT=../assets/video
gst-launch-1.0 -q webmmux name=m ! filesink location=$OUT/camel-film-2.webm \
  filesrc location=out/camel-film.webm ! matroskademux ! vp9dec threads=4 ! queue ! \
  vp8enc deadline=1 cpu-used=6 threads=8 token-partitions=3 end-usage=cq cq-level=14 target-bitrate=2200000 keyframe-max-dist=96 ! queue ! m. \
  filesrc location=out/sound.wav ! wavparse ! audioconvert ! audioresample ! audio/x-raw,channels=2 ! vorbisenc quality=0.4 ! queue ! m.
ffmpeg -v error -y -i out/camel-film.webm -i out/sound.wav -map 0:v -map 1:a -c:v copy -tag:v vp09 -c:a aac -b:a 128k -movflags +faststart -map_metadata -1 $OUT/camel-film-2.mp4
