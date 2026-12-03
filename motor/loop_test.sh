#!/bin/bash
# Uso: bash loop_test.sh video.mp4
# Junta o vídeo 3 vezes, gera um sheet das emendas e checa silêncio na emenda.
set -e
V="$1"; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
printf "file '%s'\nfile '%s'\nfile '%s'\n" "$(realpath $V)" "$(realpath $V)" "$(realpath $V)" > /tmp/loop_list.txt
ffmpeg -v error -y -f concat -safe 0 -i /tmp/loop_list.txt -c copy loop_test.mp4
S=$(python3 -c "print(max(0,$D-1.5))")
ffmpeg -v error -y -ss $S -i loop_test.mp4 -t 3 -vf "fps=6,scale=216:384,tile=6x3" -frames:v 1 loop_seam.jpg
echo "Emenda em ${D}s. Olhe loop_seam.jpg: os quadros antes e depois da emenda devem parecer continuação."
ffmpeg -v error -ss $S -i loop_test.mp4 -t 3 -af silencedetect=n=-35dB:d=0.3 -f null - 2>&1 | grep silence_ || echo "OK: sem silêncio na emenda."
