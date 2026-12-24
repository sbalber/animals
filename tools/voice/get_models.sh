#!/bin/sh
# Downloads the speech models (about 2.5 GB; 700 MB are kept) from their official GitHub releases. usage: get_models.sh DIR, then export VOICE_MODELS=DIR
# BlueTTS v2 (MIT, github.com/maxmelichov/BlueTTS): Hebrew speech. kNN-VC (MIT, github.com/bshall/knn-vc) with WavLM: voice conversion.
# Whisper turbo (MIT) and 3D-Speaker (Apache-2.0), packaged by k2-fsa/sherpa-onnx: checking only.
set -e
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$1/dl" "$1/asr"; cd "$1"
G=https://github.com; S=$G/k2-fsa/sherpa-onnx/releases/download
curl -fL -o dl/v2.zip $G/maxmelichov/BlueTTS/releases/download/V2.0.0/v2.zip
curl -fL -o vocab.json https://raw.githubusercontent.com/maxmelichov/BlueTTS/V2.5.0/src/blue_onnx/vocab.json
curl -fL -o dl/WavLM-Large.pt $G/bshall/knn-vc/releases/download/v0.1/WavLM-Large.pt
curl -fL -o dl/hifigan.pt $G/bshall/knn-vc/releases/download/v0.1/prematch_g_02500000.pt
curl -fL -o dl/whisper.tar.bz2 $S/asr-models/sherpa-onnx-whisper-turbo.tar.bz2
curl -fL -o asr/spk.onnx $S/speaker-recongition-models/3dspeaker_speech_eres2net_sv_en_voxceleb_16k.onnx
unzip -qo dl/v2.zip; tar xjf dl/whisper.tar.bz2 -C asr --strip-components=1
VOICE_MODELS="$PWD" python3.11 "$HERE/convert.py" pack
rm -r dl
