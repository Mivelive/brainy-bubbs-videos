#!/bin/bash
# usage: make.sh out.mp4 key1 key2 ...
out=$1; shift
S=/home/user/brainy-bubbs-videos/songs
args=(); fc=""; i=0
for k in "$@"; do args+=(-i "$S/bubbs-and-friends-$k.mp4"); fc+="[$i:v]setsar=1,fps=30,format=yuv420p[v$i];[$i:a]aformat=sample_rates=48000:channel_layouts=stereo[a$i];"; i=$((i+1)); done
for ((j=0;j<i;j++)); do fc+="[v$j][a$j]"; done
fc+="concat=n=$i:v=1:a=1[v][a]"
ffmpeg -nostdin -y "${args[@]}" -filter_complex "$fc" -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 21 -c:a aac -b:a 160k -movflags +faststart "$out"
