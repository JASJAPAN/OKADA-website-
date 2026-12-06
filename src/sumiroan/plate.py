"""きびなご：白い皿が画面いっぱいの写真。隣のかつおと同じ「黒い地に白い長皿」に見えるよう、
料理のない左上と右下の隅だけを墨の地にする。料理と皿の白はそのまま。  python3 plate.py"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

ROOT = os.path.dirname(os.path.abspath(__file__))
# 皿の縁（画像の幅・高さに対する割合）。二本は平行
TOP = ((0, .215), (.512, 0))
BOT = ((.59, 1), (1, .828))

def run(out=None):
    im = Image.open(os.path.join(ROOT, "img_src", "kibinago.jpg")).convert("RGB")
    W, H = im.size; S = 4
    m = Image.new("L", (W * S, H * S), 0); d = ImageDraw.Draw(m)
    d.polygon([(0, 0), (TOP[1][0] * W * S, 0), (0, TOP[0][1] * H * S)], fill=255)
    d.polygon([(W * S, H * S), (BOT[0][0] * W * S, H * S), (W * S, BOT[1][1] * H * S)], fill=255)
    bgm = np.asarray(m.resize((W, H), Image.LANCZOS), dtype=np.float32) / 255      # 1＝地
    dist_in = ndi.distance_transform_edt(bgm < .5)                                  # 皿の内側、縁からの距離
    dist_out = ndi.distance_transform_edt(bgm >= .5)
    a = np.asarray(im, dtype=np.float32)
    # 皿の縁の丸み：縁に近いほど少し陰る
    lip = 1 - .16 * np.exp(-dist_in / 16.0)
    a = a * lip[..., None]
    # 地：かつおの写真の黒い卓に近い、わずかに木目のある墨
    rng = np.random.default_rng(5)
    g = ndi.gaussian_filter(rng.normal(0, 1, (H, W)), (1.2, 40)); g = (g - g.min()) / (g.max() - g.min())
    base = np.stack([17 + 12 * g, 17 + 12 * g, 18 + 12 * g], -1)
    base *= (1 - .55 * np.exp(-dist_out / 26.0))[..., None]                        # 皿の影
    o = a * (1 - bgm[..., None]) + base * bgm[..., None]
    Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).save(out or os.path.join(ROOT, "img", "kibinago.jpg"), quality=90)

if __name__ == "__main__":
    run(os.environ.get("OUT"))
