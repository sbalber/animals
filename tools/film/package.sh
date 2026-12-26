#!/bin/sh
# usage: package.sh camel|whale|penguin|bear|pyramids|hippo|kangaroo|continents|opossum|jaguar|tarantula|rabbit|colosseum|temple [poster second]. Run from video-work/ after rendering. Makes the two published versions; they differ on purpose, so one can work where the other fails.
# Slow two-pass compression: about half the size of the first films (which used the fastest setting), and closer to the drawing. VP8 goes without hidden reference frames, for old players.
# SOUND_FROM=FILE (without ending) copies the sound of an existing pair of films as it is, instead of taking out/*-sound.wav.
set -e
IN=out/$1-film.yuv; OUT=../assets/video/$1-film-3; T=out/$1-film
[ -f "$IN" ] || { echo "no $IN: render the film first"; exit 1; }
SOUND=out/$1-sound.wav; [ "$1" = camel ] && SOUND=out/sound.wav
RAW="filesrc location=$IN blocksize=1382400 ! rawvideoparse width=1280 height=720 format=i420 framerate=24/1"
SET="deadline=1000000 threads=4 lag-in-frames=25 end-usage=cq target-bitrate=3000000 cpu-used=1"
if [ -n "$SOUND_FROM" ]; then V="filesrc location=$SOUND_FROM.webm ! matroskademux ! vorbisparse"; A="-i $SOUND_FROM.mp4 -map 0:v -map 1:a -c copy"
else V="filesrc location=$SOUND ! wavparse ! audioconvert ! audioresample ! audio/x-raw,channels=2 ! vorbisenc quality=0.4"; A="-i $SOUND -map 0:v -map 1:a -c:v copy -c:a aac -b:a 128k"; fi
vp8() { gst-launch-1.0 -q $RAW ! vp8enc $SET keyframe-max-dist=120 cq-level=30 auto-alt-ref=false multipass-cache-file=$T.8 "$@"; }
vp9() { gst-launch-1.0 -q $RAW ! vp9enc $SET keyframe-max-dist=120 cq-level=38 auto-alt-ref=true multipass-cache-file=$T.9 "$@"; }
(vp8 multipass-mode=first-pass ! fakesink && vp8 multipass-mode=last-pass ! queue ! webmmux name=m ! filesink location=$OUT.webm $V ! queue ! m.) &
vp9 multipass-mode=first-pass ! fakesink; vp9 multipass-mode=last-pass ! webmmux ! filesink location=$T.vp9.webm
ffmpeg -v error -y -i $T.vp9.webm $A -tag:v vp09 -movflags +faststart -map_metadata -1 $OUT.mp4
wait $!
[ -z "$2" ] || ffmpeg -v error -y -f rawvideo -pix_fmt yuv420p -s 1280x720 -r 24 -ss $2 -i $IN -frames:v 1 -q:v 4 ../assets/video/$1-film.jpg
rm -f $T.8 $T.9 $T.vp9.webm
[ -n "$KEEP" ] || rm -f $IN
# The picture and the sound must be equally long; if not, the soundtrack was built with old timing.
ffprobe -v error -show_entries stream=duration -of csv=p=0 $OUT.mp4 | awk '{d[NR]=$1} END{x=d[1]-d[2]; if(x<0)x=-x; if(x>.5){print "picture and sound differ by " x " s"; exit 1}}'
