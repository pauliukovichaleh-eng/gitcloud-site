"""Kadry pulpitu na telefon (pola "tel" galerii): wycinki pełnych zrzutów 1920×1080 scenariusza, jeden pod drugim.
Każdy wycinek ma szerokość WIDTH: im węższa ramka, tym większe pismo na telefonie.
  uv run --with pillow python tools/pulpit/tel.py KATALOG_ZRZUTOW      (ZRZUTY=KAT w scenariusz.py)"""
import sys
from pathlib import Path
from PIL import Image

WIDTH, GAP = 670, 8
KADRY = {  # obraz galerii: (zrzut, ramki od góry)
    "pulpit-pliki": ("przeciagniete", [(0, 0, 1920, 1080), (517, 158, 1060, 600)]),   # cały pulpit, potem okno Plików
    "pulpit-media": ("media", [(103, 76, 545, 112), (100, 390, 765, 745)]),           # nagłówek z kodekiem, potem film
    "pulpit-szukaj": ("szukaj", [(440, 180, 920, 657)]),
}
out = Path(__file__).resolve().parents[2] / "public/img/projekty"
for name, (shot, boxes) in KADRY.items():
    src = Image.open(Path(sys.argv[1]) / f"{shot}.png").convert("RGB")
    parts = [src.crop(b) for b in boxes]
    parts = [p.resize((WIDTH, round(p.height * WIDTH / p.width)), Image.LANCZOS) for p in parts]
    sheet = Image.new("RGB", (WIDTH, sum(p.height for p in parts) + GAP * (len(parts) - 1)), (3, 4, 8))
    y = 0
    for p in parts:
        sheet.paste(p, (0, y))
        y += p.height + GAP
    sheet.save(out / f"{name}-tel.webp", quality=84, method=6)
    print(name, sheet.size)
