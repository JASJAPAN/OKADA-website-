# -*- coding: utf-8 -*-
"""写真の地（卓・背景）を墨のサイトになじませる。img_src/（元の写真）→ img/（サイトで使う写真）。
明るい木目や白い背景を、周辺から墨色へ落とし、全体を少しだけ締める。料理そのものの色は変えない。
写真を足したら img_src/ に置いて `python3 grade.py` を回す。"""
import numpy as np
from PIL import Image, ImageEnhance
from pathlib import Path

SUMI = np.array([28, 26, 23], dtype=np.float32)
# 名前: (周辺の落とし方の強さ, 落とし始める位置 0〜1, 中心x, 中心y)。None はそのまま使う。
P = {"kamameshi": None, "room": None, "og": None,
     "kakuni": (.8, .6, .5, .5), "torisashi": (.85, .55, .5, .5), "katsuo": (.85, .55, .5, .5),
     "kibinago": (.9, .5, .5, .52), "satsumaage": (.9, .5, .5, .52), "shabu": (.6, .52, .5, .56),
     "spread": (.55, .56, .5, .5), "wagyu": (.62, .48, .5, .52), "_": (.58, .52, .5, .5)}


def grade(im, a, start, cx, cy):
    x = np.asarray(im.convert("RGB"), dtype=np.float32)
    h, w = x.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx / w - cx) / .5) ** 2 + ((yy / h - cy) / .5) ** 2) / 1.414
    m = np.clip((r - start * .7) / (1 - start * .7), 0, 1) ** 1.6 * a
    x = x * (1 - m[..., None]) + SUMI * m[..., None]
    out = Image.fromarray(np.clip(x, 0, 255).astype(np.uint8))
    out = ImageEnhance.Brightness(out).enhance(.95)
    return ImageEnhance.Contrast(out).enhance(1.05)


for f in sorted(Path("img_src").glob("*.jpg")):
    p = P.get(f.stem, P["_"])
    im = Image.open(f)
    (im if p is None else grade(im, *p)).save(Path("img") / f.name, quality=88)

# 黒豚しゃぶしゃぶ：肉が主役に見えるよう、皿の手前（肉）を大きく切り出した横長の一枚
s = Image.open("img_src/shabu.jpg").crop((0, 350, 1100, 1100))
grade(s, .9, .5, .5, .62).save("img/shabuniku.jpg", quality=88)
print("ok")
