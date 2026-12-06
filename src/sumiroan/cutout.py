# -*- coding: utf-8 -*-
"""料理の写真の背景を、サイトの墨色にそろえる。img_src/（元の写真）→ img/（サイトで使う写真）。
料理（と器）を切り抜き、墨色の地の中央に同じ大きさの比率で置き直す。料理の色は変えない。
写真を足したら img_src/ に置き、CUT に名前を足して `python3 cutout.py` → `python3 build.py`。
切り抜きがうまくいかない写真（鍋や野菜まで写した全景など）は KEEP に入れて、撮ったままで使う。"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from pathlib import Path
from rembg import remove, new_session

SUMI = (14, 14, 13)
KEEP = ["hero", "lift", "og"]                 # 撮ったまま使う（湯気の立つ鍋。もともと暗い背景）
CUT = ["niku", "donabe", "buta", "toro", "steak", "tsukune", "katsu", "nankotsu", "kaki",
       "katsuo", "kibinago", "torisashi", "satsumaage", "kakuni", "warayaki", "gokai"]
SIZE, FILL = 1200, .84                         # 仕上がりの一辺、料理が占める割合

only = sys.argv[1:]
sessions = [new_session("u2net"), new_session("isnet-general-use")]
for name in CUT:
    if only and name not in only:
        continue
    im = Image.open(Path("img_src") / f"{name}.jpg").convert("RGB")
    im.thumbnail((1400, 1400))
    best = None
    for s in sessions:                          # 二つの切り抜きのうち、料理が広く残ったほうを使う
        a = np.asarray(remove(im, session=s, only_mask=True), dtype=np.float32) / 255
        if best is None or a.sum() > best.sum():
            best = a
    m = Image.fromarray((best * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    m = m.point(lambda v: 0 if v < 70 else v)         # うすく残った背景のかけらを消す
    ys, xs = np.where(np.asarray(m) > 120)
    box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    obj, mk = im.crop(box), m.crop(box)
    k = SIZE * FILL / max(obj.size)
    obj = obj.resize((round(obj.width * k), round(obj.height * k)), Image.LANCZOS); mk = mk.resize(obj.size, Image.LANCZOS)
    out = Image.new("RGB", (SIZE, SIZE), SUMI)
    out.paste(obj, ((SIZE - obj.width) // 2, (SIZE - obj.height) // 2), mk)
    out.save(Path("img") / f"{name}.jpg", quality=90)
    print(name, round(float(best.mean()), 2))
for name in KEEP:
    if not only:
        Image.open(Path("img_src") / f"{name}.jpg").convert("RGB").save(Path("img") / f"{name}.jpg", quality=90)
print("ok")
