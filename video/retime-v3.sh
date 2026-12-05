#!/usr/bin/env bash
# v3 : recale la voix off « La vérification bloque l'envoi : quatre points… » (cue 02 · 01:03→ abs. 130,8 s).
#  - coupe 2 s d'écran figé (haut de la page « Vérification », 131,5→133,5 s)
#  - garde 2 s de plus la liste des 4 points visible (image figée à 137,2 s)
# Durée totale inchangée → tous les autres repères restent valables.
# Usage depuis soutenance/ :  bash video/retime-v3.sh
set -Eeuo pipefail
SRC="exports/final/Demo_FMFP_v2.mp4"
OUT="exports/final/Demo_FMFP_v3.mp4"
ffmpeg -y -loglevel error -i "$SRC" -filter_complex "
[0:v]split=4[a][b][c][d];
[a]trim=end=131.5,setpts=PTS-STARTPTS[s1];
[b]trim=start=133.5:end=137.2,setpts=PTS-STARTPTS[s2];
[c]trim=start=137.2:end=137.2334,setpts=PTS-STARTPTS,loop=loop=59:size=1:start=0,setpts=N/(30*TB)[hold];
[d]trim=start=137.2,setpts=PTS-STARTPTS[s3];
[s1][s2][hold][s3]concat=n=4:v=1:a=0[out]" \
 -map "[out]" -an -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -r 30 -movflags +faststart "$OUT"
ffprobe -v error -show_entries format=duration -of default=nw=1 "$OUT"
