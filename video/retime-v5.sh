#!/usr/bin/env bash
# v5 : montre mieux la saisie du « Détail par module » du cahier des charges (V4 : défilement de ~0,6 s).
#  - pause 3,8 s à 73,10 s  : zoom ×1,6 avec cadre vert sur « Critères de mesure… au moins 9 contrôles
#    sur 10 » (0,5 s d'entrée, 2,8 s de lecture, 0,5 s de sortie)
#  - pause 1,8 s à 73,40 s  (répartition, niveau, formateur, organisme, catégorie, références, supports)
#  - pause 1,4 s à 73,60 s  (fin du formulaire et bouton « Enregistrer »)
# +7,0 s au total : tous les repères situés après 73,1 s glissent de 7 s (V4/V3 → V5).
# Usage depuis soutenance/ :  bash video/retime-v5.sh
set -Eeuo pipefail
# Source : V3 lissée par video/smooth-scroll.py (défilements rigides, sans déformation du texte).
SRC="video/out/v4c-defilement.mp4"
OUT="exports/final/Demo_FMFP_v5_modules.mp4"
# Coupes à l'image près : chaque pause répète la dernière image du segment qui la précède
# (images 2193, 2202 et 2208 à 30 i/s), sans retour en arrière.
ffmpeg -y -loglevel error -i "$SRC" -filter_complex "
[0:v]split=7[a][b][c][d][e][f][g];
[a]trim=start_frame=0:end_frame=2194,setpts=PTS-STARTPTS[s1];
[b]trim=start_frame=2193:end_frame=2194,setpts=PTS-STARTPTS,loop=loop=113:size=1:start=0,setpts=N/(30*TB),drawbox=x=345:y=378:w=960:h=88:color=0x2F9E5A@0.95:t=5:enable='between(n,12,101)',scale=4800:2700:flags=lanczos,zoompan=z='st(0,min(min(1,in/15),min(1,(113-in)/15)));1+0.6*ld(0)*ld(0)*(3-2*ld(0))':x='2460-iw/zoom/2':y='1266-ih/zoom/2':d=1:s=1600x900:fps=30,setpts=N/(30*TB),format=yuv420p[h1];
[c]trim=start_frame=2194:end_frame=2203,setpts=PTS-STARTPTS[s2];
[d]trim=start_frame=2202:end_frame=2203,setpts=PTS-STARTPTS,loop=loop=53:size=1:start=0,setpts=N/(30*TB)[h2];
[e]trim=start_frame=2203:end_frame=2209,setpts=PTS-STARTPTS[s3];
[f]trim=start_frame=2208:end_frame=2209,setpts=PTS-STARTPTS,loop=loop=41:size=1:start=0,setpts=N/(30*TB)[h3];
[g]trim=start_frame=2209,setpts=PTS-STARTPTS[s4];
[s1][h1][s2][h2][s3][h3][s4]concat=n=7:v=1:a=0[out]" \
 -map "[out]" -an -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -r 30 -movflags +faststart "$OUT"
ffprobe -v error -show_entries format=duration -of default=nw=1 "$OUT"
