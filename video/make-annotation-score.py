"""Légende pédagogique posée sous l'écran « Détail des scores » (n'altère aucune valeur affichée)."""
from PIL import Image, ImageDraw, ImageFont
import sys
out = sys.argv[1]
text = "100 : probabilité du modèle, arrondie   ·   89 : après les règles du FMFP   ·   29/50 : note de la grille   ·   aucune n’est la décision"
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 23)
probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
w = int(probe.textlength(text, font=font)) + 56
h = 54
img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rounded_rectangle((0, 0, w - 1, h - 1), radius=27, fill=(14, 46, 86, 240))
d.text((28, h // 2), text, font=font, fill=(255, 255, 255, 255), anchor="lm")
img.save(out)
print(w, h)
