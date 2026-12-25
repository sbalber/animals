#!/bin/sh
# usage: package.sh camel|whale|penguin|bear|pyramids|hippo|kangaroo|continents|opossum|jaguar|tarantula|rabbit|colosseum|temple [poster second]. Run from video-work/ after rendering. Makes the two published versions; they differ on purpose, so one can work where the other fails.
set -e
case $1 in camel) NAME=camel-film-2; SOUND=sound.wav;; whale) NAME=whale-film; SOUND=whale-sound.wav;; penguin) NAME=penguin-film-2; SOUND=penguin-sound.wav;; bear) NAME=bear-film; SOUND=bear-sound.wav;; pyramids|hippo|kangaroo|continents|opossum|jaguar|tarantula|rabbit|colosseum|temple) NAME=$1-film; SOUND=$1-sound.wav;; *) echo "which film?"; exit 1;; esac
IN=out/$1-film.webm; OUT=../assets/video/$NAME
gst-launch-1.0 -q webmmux name=m ! filesink location=$OUT.webm \
  filesrc location=$IN ! matroskademux ! vp9dec threads=4 ! queue ! \
  vp8enc deadline=1 cpu-used=6 threads=8 token-partitions=3 end-usage=cq cq-level=14 target-bitrate=2200000 keyframe-max-dist=96 ! queue ! m. \
  filesrc location=out/$SOUND ! wavparse ! audioconvert ! audioresample ! audio/x-raw,channels=2 ! vorbisenc quality=0.4 ! queue ! m. &
ffmpeg -v error -y -i $IN -i out/$SOUND -map 0:v -map 1:a -c:v copy -tag:v vp09 -c:a aac -b:a 128k -movflags +faststart -map_metadata -1 $OUT.mp4
[ -z "$2" ] || ffmpeg -v error -y -ss $2 -i $IN -frames:v 1 -q:v 4 ../assets/video/$1-film.jpg
wait
# The picture and the sound must be equally long; if not, the soundtrack was built with old timing.
ffprobe -v error -show_entries stream=duration -of csv=p=0 $OUT.mp4 | awk '{d[NR]=$1} END{x=d[1]-d[2]; if(x<0)x=-x; if(x>.5){print "picture and sound differ by " x " s"; exit 1}}'
