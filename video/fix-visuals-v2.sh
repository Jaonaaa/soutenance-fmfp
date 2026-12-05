#!/usr/bin/env bash
# Correctifs visuels de la démo (nouvelle version, l'original n'est pas modifié).
# Lancer depuis soutenance/ :  bash video/fix-visuals-v2.sh
#  1. retire le texte de montage « Reconstitution de la fenêtre » (22,4 s à 29,4 s)
#  2. masque le bandeau « Documents soumis avec succès… dossier complet » (2:09-2:13 et 2:24-2:28)
#  3. masque la pastille de notification et floute le compte (côté évaluateur)
#  6. couverture (0 à 1 s, fondu) : la vidéo démarre vraiment à 1 s, sans décaler le reste
#  5. ajoute une légende sous « Détail des scores » (184,3 à 192,5 s) : les trois valeurs ne sont pas la décision
#  4. garde le texte court de la reformulation jusqu'à l'enregistrement (5:26 à 5:29)
set -Eeuo pipefail
SRC="exports/final/Demo_FMFP.mp4"
OUT="exports/final/Demo_FMFP_v2.mp4"
EDITOR_PNG="video/out/transitions/refinement-editor.png"
SCORE_PNG="video/out/transitions/annotation-score.png"
python3 video/make-annotation-score.py "$SCORE_PNG"
COVER_PNG="video/out/transitions/00-cover.png"
[ -f "$COVER_PNG" ] || (cd video && node render-cover.mjs)
BADGE_OPEN="between(t,163.9,169.5)+between(t,328.7,338.1)"
ffmpeg -y -loglevel error -i "$SRC" -i "$EDITOR_PNG" -i "$SCORE_PNG" -loop 1 -framerate 30 -t 1.2 -i "$COVER_PNG" -filter_complex "
[0:v]drawbox=x=20:y=847:w=210:h=38:color=0x0E2E56:t=fill:enable='between(t,22.3,29.5)',
drawbox=x=288:y=216:w=1275:h=70:color=0xF1F6F7:t=fill:enable='between(t,129.6,133.0)+between(t,144.9,147.8)',
drawbox=x=1397:y=7:w=31:h=17:color=0xFBFDFD:t=fill:enable='${BADGE_OPEN}',
drawbox=x=1403:y=24:w=25:h=13:color=0xFBFDFD:t=fill:enable='${BADGE_OPEN}',
drawbox=x=1399:y=21:w=5:h=8:color=0xFBFDFD:t=fill:enable='${BADGE_OPEN}'[x0];
[x0]split=3[x1][x2][x3];
[x2]crop=20:16:1359:7[p1];
[x3]crop=9:14:1370:23[p2];
[x1][p1]overlay=1397:7:enable='${BADGE_OPEN}'[x4];
[x4][p2]overlay=1408:23:enable='${BADGE_OPEN}'[x5];
[x5]split[y1][y2];
[y2]crop=24:12:1359:7[p3];
[y1][p3]overlay=1397:7:enable='between(t,169.5,328.7)'[y3];
[y3]split[c1][c2];
[c2]crop=141:26:1432:18,boxblur=luma_radius=8:luma_power=2:chroma_radius=3:chroma_power=2[cb];
[c1][cb]overlay=1432:18:enable='${BADGE_OPEN}'[b3];
[b3][2:v]overlay=(W-w)/2:808:enable='between(t,184.3,192.5)'[b3b];
[b3b][1:v]overlay=470:343:enable='between(t,326.233,328.35)'[b4];
[3:v]format=rgba,fade=t=out:st=0.5:d=0.4:alpha=1[cv];
[b4][cv]overlay=0:0:format=auto:eof_action=pass[b5];
[b5]split=3[s1][s2][s3];
[s1]trim=end=328.3,setpts=N/(30*TB)[a];
[s2]trim=start=328.3:end=328.334,setpts=N/(30*TB),loop=loop=23:size=1:start=0,setpts=N/(30*TB)[h];
[s3]trim=start=329.0933,setpts=N/(30*TB)[c];
[a][h][c]concat=n=3:v=1:a=0,setpts=N/(30*TB)[out]" \
 -map "[out]" -an -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -r 30 -movflags +faststart "$OUT"
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of default=nw=1 "$OUT"
