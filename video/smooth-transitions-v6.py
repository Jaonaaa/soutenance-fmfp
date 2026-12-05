"""v6 : adoucit les changements de section et de scène de la démonstration.

Dans la V5, chaque changement de page coupe net sur le voile gris de chargement
du portail (~0,3 s), puis la nouvelle page réapparaît. Ce script remplace chaque
intervalle [coupe, page stabilisée] par un fondu d'opacité : le contenu de
l'ancienne page s'efface vers le fond, puis la nouvelle page apparaît. Pas de
flash : sur les pages du portail, la barre latérale et la barre du haut restent
immobiles et seul le contenu s'efface vers le fond du portail ; pour un outil de
l'évaluateur, seule la zone de l'outil s'efface ; pour un changement de scène
(cartons, grandes fenêtres), toute l'image passe par le fond clair des cartons.
La durée de chaque intervalle est conservée : tous les repères de voix off restent
valables.

Usage depuis soutenance/ :
  uv run --no-project --isolated --with opencv-python-headless --with numpy \
    python video/smooth-transitions-v6.py
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

SRC = "exports/final/Demo_FMFP_v5_modules.mp4"
OUT = "exports/final/Demo_FMFP_v6_transitions.mp4"
FPS = 30
ZONE = (31.0, 170.0)          # partie « Dépôt et contrôles » (+ entrée et sortie des cartons)
SCENE_THRESHOLD = 0.2
KEEP = [(145.8, 147.2)]       # vraie boîte « Supprimer ce fichier ? » : garder son animation
# Secousse de la capture d'origine (réponse de l'assistant qui fait sauter le fil) :
# l'image d'avant est tenue, puis on passe net à la position finale.
FREEZE = [(284.40, 284.80)]
# Changements de scène ou d'outil hors de la partie dépôt (cartons, outils de l'évaluateur,
# retour à la page d'évaluation) : même fondu par le blanc.
# Morceau périmé de la fenêtre « Reformuler · Pertinence » resté affiché sous la
# fenêtre de résultat (défaut d'affichage de la capture) : on le recouvre avec la
# page telle qu'elle était juste avant l'ouverture de la fenêtre.
# (début, fin, x, y, largeur, hauteur, instant de l'image de fond)
PATCHES = [(312.50, 322.36, 925, 466, 495, 250, 303.8)]
# Appréciation complète : à l'enregistrement, l'application n'insérait que la rubrique
# « Pertinence » ; le code actuel insère toutes les rubriques non retirées. Les textes
# des cinq rubriques sont ceux du brouillon visible juste avant (5:24) ; le contenu de
# l'éditeur est rendu par l'application elle-même, le commentaire avec ses styles.
# (début, fin, x, y, image)
OVERLAYS = [
    (328.97, 333.24, 470, 342, "video/assets/overlays/appreciation-editeur-a.png"),
    (333.26, 336.20, 470, 342, "video/assets/overlays/appreciation-editeur-b.png"),
    (336.50, 345.10, 1224, 702, "video/assets/overlays/appreciation-commentaire.png"),
]
EXTRA_CUTS = [22.40, 29.40, 171.00, 252.03, 281.80, 336.17]
MIN_FADE, NO_FLASH_FADE, MAX_FADE = 0.3, 0.4, 3.0
MAX_FADE_FRAMES = 18          # fondu de 0,6 s au plus ; au-delà, la nouvelle page reste affichée
W, H = 1600, 900
PORTAL_CONTENT = (248, 55)    # pages du portail : barre latérale (x < 248) et barre du haut (y < 55)
PORTAL_BG = "0xF0F6F7"        # fond du contenu du portail
SCENE_BG = "0xF0F7F5"         # fond clair des cartons
SAME_PAGE = 6.0               # écart moyen (0-255) sous lequel la page n'a pas changé
PANEL_CUTS = [252.03, 281.80]  # changement d'outil dans l'espace d'aide à l'évaluation
PANEL_AREA = (300, 75, 1535, 875)  # zone de l'outil dans le panneau (x0, y0, x1, y1)


def run(cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout


def brightness():
    with tempfile.NamedTemporaryFile(suffix=".txt") as tmp:
        run(["ffmpeg", "-loglevel", "error", "-i", SRC, "-vf",
             "crop=1300:800:300:100,scale=160:90,signalstats,"
             f"metadata=print:key=lavfi.signalstats.YAVG:file={tmp.name}", "-an", "-f", "null", "-"])
        txt = Path(tmp.name).read_text()
    return [float(v) for v in re.findall(r"YAVG=([0-9.]+)", txt)]


def cuts():
    out = run(["ffmpeg", "-loglevel", "error", "-ss", str(ZONE[0]), "-t", str(ZONE[1] - ZONE[0]),
               "-i", SRC, "-vf", f"scale=400:225,select='gt(scene,{SCENE_THRESHOLD})',"
               "metadata=print:file=-", "-an", "-f", "null", "-"])
    times = [ZONE[0] + float(t) for t in re.findall(r"pts_time:([0-9.]+)", out)]
    times = sorted(times + EXTRA_CUTS)
    return [t for t in times if not any(a <= t <= b for a, b in KEEP)]


def recovery(y, i0):
    """Index of the first stable frame of the new page after the cut at i0."""
    flash = y[i0] < y[i0 - 1] - 25
    if not flash:
        return i0 + round(NO_FLASH_FADE * FPS)
    for j in range(i0 + 2, min(len(y) - 2, i0 + round(MAX_FADE * FPS))):
        if y[j] >= y[i0] + 20 and abs(y[j] - y[j - 1]) < 0.8 and abs(y[j + 1] - y[j]) < 0.8:
            return max(j, i0 + round(MIN_FADE * FPS))
    return i0 + round(0.6 * FPS)


def main():
    y = brightness()
    plan, last = [], -1
    for t in cuts():
        i0 = round(t * FPS)
        if i0 <= last:
            continue
        r = recovery(y, i0)
        plan.append(("fade", i0, r))
        last = r
    plan += [("freeze", round(a * FPS), round(b * FPS)) for a, b in FREEZE]
    plan.sort(key=lambda p: p[1])

    cap = cv2.VideoCapture(SRC)

    def frame(idx):
        cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
        ok, f = cap.read()
        if not ok:
            raise RuntimeError(f"cannot read frame {idx}")
        return f.astype(np.int16)

    def fade_target(i0, r):
        """Zone qui s'efface (x, y, w, h) et sa couleur de fond."""
        if any(abs(i0 / FPS - t) < 0.05 for t in PANEL_CUTS):
            x0, y0, x1, y1 = PANEL_AREA
            b, g, rr = frame(r)[y1 - 20, x1 - 40]
            print(f"  {i0 / FPS:7.2f} s  outil", end="")
            return (x0, y0, x1 - x0, y1 - y0), f"0x{rr:02X}{g:02X}{b:02X}", "outil"
        fa, fb = frame(i0 - 1), frame(r)
        sx, ty = PORTAL_CONTENT
        change = np.abs(fa[ty:, sx:] - fb[ty:, sx:]).mean()
        print(f"  {i0 / FPS:7.2f} s  écart avant/après = {change:5.1f}", end="")
        if change < SAME_PAGE:
            return None, None, "même page"
        side = np.abs(fa[:, :sx] - fb[:, :sx]).mean()
        top = np.abs(fa[:ty, :] - fb[:ty, :]).mean()
        if side < 6 and top < 6:
            return (sx, ty, W - sx, H - ty), PORTAL_BG, "contenu"
        return (0, 0, W, H), SCENE_BG, "image entière"

    labels, graph = [], []
    k = 0
    prev = 0

    def src():
        nonlocal k
        k += 1
        return f"[v{k - 1}]"

    def still(idx, count, label):
        graph.append(f"{src()}trim=start_frame={idx}:end_frame={idx + 1},setpts=PTS-STARTPTS,"
                     f"loop=loop={count - 1}:size=1:start=0,setpts=N/({FPS}*TB)[{label}]")

    for idx, (kind, i0, r) in enumerate(plan):
        graph.append(f"{src()}trim=start_frame={prev}:end_frame={i0},setpts=PTS-STARTPTS[s{idx}]")
        n = r - i0
        if kind == "freeze":
            still(i0 - 1, n, f"x{idx}")
        else:
            box, color, where = fade_target(i0, r)
            if box is None:
                # Voile de chargement sur la même page : on le retire, sans fondu.
                print("  -> même page, voile retiré sans fondu")
                still(i0 - 1, n, f"x{idx}")
                labels += [f"[s{idx}]", f"[x{idx}]"]
                prev = r
                continue
            print()
            (bx, by, bw, bh) = box
            f = min(n, MAX_FADE_FRAMES)
            h = f // 2
            print(f"  {i0 / FPS:7.2f} s  fondu d'opacité ({where}) {f / FPS:.2f} s")
            graph.append(f"{src()}trim=start_frame={i0 - 1}:end_frame={i0},setpts=PTS-STARTPTS,"
                         f"split=2[A{idx}][Ab{idx}]")
            graph.append(f"[A{idx}]loop=loop={h - 1}:size=1:start=0,setpts=N/({FPS}*TB)[a{idx}]")
            graph.append(f"[Ab{idx}]drawbox=x={bx}:y={by}:w={bw}:h={bh}:color={color}@1:t=fill,"
                         f"split=2[G{idx}][Gb{idx}]")
            graph.append(f"[G{idx}]loop=loop={h - 1}:size=1:start=0,setpts=N/({FPS}*TB)[g{idx}]")
            graph.append(f"[Gb{idx}]loop=loop={n - h - 1}:size=1:start=0,setpts=N/({FPS}*TB)[gg{idx}]")
            still(r, n - h, f"b{idx}")
            graph.append(f"[a{idx}][g{idx}]xfade=transition=fade:duration={h / FPS:.4f}:offset=0[p{idx}]")
            graph.append(f"[gg{idx}][b{idx}]xfade=transition=fade:duration={(f - h) / FPS:.4f}"
                         f":offset=0[q{idx}]")
            graph.append(f"[p{idx}][q{idx}]concat=n=2:v=1:a=0[x{idx}]")
        labels += [f"[s{idx}]", f"[x{idx}]"]
        prev = r
    graph.append(f"{src()}trim=start_frame={prev},setpts=PTS-STARTPTS[tail]")
    labels.append("[tail]")
    # Retouches appliquées à la source, avant les fondus : les images tenues des
    # fondus montrent donc déjà la version corrigée.
    extra_inputs, pre = [], []
    layers = []
    for j, (a, b, px, py, pw, ph, bg_t) in enumerate(PATCHES):
        crop = Path(tempfile.gettempdir()) / f"v6-patch-{j}.png"
        cv2.imwrite(str(crop), frame(round(bg_t * FPS))[py:py + ph, px:px + pw].astype(np.uint8))
        layers.append((a, b, px, py, str(crop)))
        print(f"  {a:7.2f} s → {b:7.2f} s  masque {pw}x{ph} en ({px},{py})")
    for a, b, px, py, path in OVERLAYS:
        layers.append((a, b, px, py, path))
        print(f"  {a:7.2f} s → {b:7.2f} s  incrustation {Path(path).name} en ({px},{py})")
    last = "0:v"
    for j, (a, b, px, py, path) in enumerate(layers):
        extra_inputs += ["-i", path]
        pre.append(f"[{last}][{j + 1}:v]overlay={px}:{py}:enable='between(t,{a},{b})'[r{j}]")
        last = f"r{j}"
    graph.insert(0, f"[{last}]split={k}" + "".join(f"[v{j}]" for j in range(k)))
    graph[0:0] = pre
    graph.append("".join(labels) + f"concat=n={len(labels)}:v=1:a=0[out]")

    run(["ffmpeg", "-y", "-loglevel", "error", "-i", SRC, *extra_inputs, "-filter_complex", ";\n".join(graph),
         "-map", "[out]", "-an", "-c:v", "libx264", "-crf", "16", "-preset", "medium",
         "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", OUT])
    print(run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "default=nw=1", OUT]).strip())


if __name__ == "__main__":
    sys.exit(main())
