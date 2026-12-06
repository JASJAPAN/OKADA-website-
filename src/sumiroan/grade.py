# -*- coding: utf-8 -*-
"""写真の地（卓・背景）を墨のサイトにそろえる。img_src/（元の写真）→ img/（サイトで使う写真）。
明るい木目や白い皿の外側を、周辺から墨色へ落とす。料理そのものの色は変えない。
写真を足したら img_src/ に置いて `python3 grade.py` を回してから build する。"""
import numpy as np
from PIL import Image, ImageEnhance
from pathlib import Path

SUMI = np.array([14, 14, 13], dtype=np.float32)
# 名前: (墨になりきる半径, 落とし始める半径, 中心x, 中心y)。None はそのまま使う。
P = {"hero": None, "lift": None, "og": None, "toro": (.9, .5, .5, .5), "steak": (.9, .5, .5, .5),
     "set": (.76, .36, .5, .55), "niku": (.78, .4, .5, .5), "donabe": (.76, .36, .5, .48), "buta": (.76, .36, .5, .5),
     "kibinago": (.8, .42, .5, .52), "katsuo": (.8, .4, .5, .52), "_": (.76, .34, .5, .52)}


def grade(im, a, start, cx, cy):
    """中心から外へ、墨色へ落とす。start＝落とし始める半径、a＝どこで墨になりきるか（辺の中央が約0.71、角が1）。"""
    x = np.asarray(im.convert("RGB"), dtype=np.float32)
    h, w = x.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx / w - cx) / .5) ** 2 + ((yy / h - cy) / .5) ** 2) / 1.414
    m = np.clip((r - start) / (a - start), 0, 1)
    m = m * m * (3 - 2 * m)                      # なめらかに
    x = x * (1 - m[..., None]) + SUMI * m[..., None]
    out = Image.fromarray(np.clip(x, 0, 255).astype(np.uint8))
    return ImageEnhance.Contrast(out).enhance(1.05)


for f in sorted(Path("img_src").glob("*.jpg")):
    p = P.get(f.stem, P["_"])
    im = Image.open(f)
    (im.convert("RGB") if p is None else grade(im, *p)).save(Path("img") / f.name, quality=88)
print("ok")
