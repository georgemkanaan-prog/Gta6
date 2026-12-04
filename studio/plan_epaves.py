"""Nos cartes annotées (plans schématiques, pas à l'échelle) -> studio/assets/plans/*.png (1280x720)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
from cartes_guide import fond, police, ajuster, ROSE, CYAN, JAUNE, NUIT, VERT, ROUGE, W, H, B

def plan(sortie, titre, points, chemin=False, note="Schéma, pas à l'échelle"):
    im = fond().convert("RGBA"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 90), fill=CYAN)
    d.text((40, 45), titre.upper(), font=ajuster(d, titre.upper(), W - 80, 48, B), fill=NUIT, anchor="lm")
    # terre stylisée
    d.rounded_rectangle((60, 120, 820, 690), 60, fill=(40, 120, 90), outline=(90, 200, 150), width=4)
    d.ellipse((420, 400, 580, 560), fill=(30, 70, 110))        # marais / lac
    if chemin:
        d.line([(x, y) for _, x, y, _ in points], fill=JAUNE, width=8, joint="curve")
    for n, x, y, lab in points:
        d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=ROSE, outline=(255, 255, 255), width=5)
        d.text((x, y + 2), str(n), font=police(40), fill=(255, 255, 255), anchor="mm")
    y = 140
    for n, _, _, lab in points:
        d.rounded_rectangle((850, y, W - 30, y + 118), 18, fill=NUIT, outline=ROSE, width=3)
        d.ellipse((866, y + 34, 916, y + 84), fill=ROSE); d.text((891, y + 60), str(n), font=police(30), fill="white", anchor="mm")
        l1, l2 = lab.split("|")
        d.text((932, y + 38), l1, font=ajuster(d, l1, W - 30 - 950, 34, B), fill=JAUNE, anchor="lm")
        d.text((932, y + 82), l2, font=ajuster(d, l2, W - 30 - 950, 26, B), fill="white", anchor="lm")
        y += 132
    d.text((80, 668), note, font=police(22, B), fill=(220, 220, 220), anchor="ls")
    Path(sortie).parent.mkdir(parents=True, exist_ok=True)
    im.convert("RGB").save(sortie)

if __name__ == "__main__":
    plan("studio/assets/plans/mamba_4_epaves.png", "Mamba GT : les 4 épaves",
         [(1, 420, 190, "PONT EFFONDRÉ|Tout au nord"),
          (2, 230, 380, "GARAGE PRIVÉ|Kelly County, vers la prison"),
          (3, 660, 470, "MUD PARK|À droite du marais"),
          (4, 300, 610, "AMBROSIA|Porte blanche, ruelle")])
