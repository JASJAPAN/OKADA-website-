"""写真は切り抜かない。木目のテーブルだけを墨色に落として、地の色をそろえる。
皿・料理・影はそのまま残る。  python3 regrade.py [name ...]"""
import sys, os
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
from skimage import color
from rembg import remove, new_session

_S = {}
def fgmask(im):
    """料理（と器の一部）。ここは絶対に触らない"""
    ms = []
    for k in ("u2net", "isnet-general-use"):
        if k not in _S: _S[k] = new_session(k)
        ms.append(np.asarray(remove(im, session=_S[k], only_mask=True)) > 90)
    m = ms[0] if ms[0].sum() >= ms[1].sum() else ms[1]
    return ndi.binary_fill_holes(m)

ROOT = os.path.dirname(os.path.abspath(__file__))
WOOD = ["niku", "donabe", "buta", "tsukune", "nankotsu", "kaki", "satsumaage", "warayaki", "gokai", "set", "katsu"]
WHITE = []               # 白い皿を墨へ落とす加工。きびなごで試したが不自然で不採用（皿は撮ったまま使う）
# 木目と色が近い料理（出汁、えのき、白菜）を、形で守る。座標は画像の幅・高さに対する割合
PROTECT = {"set": [("ellipse", (-.06, -.01, .47, .405)),
                   ("poly", [(.695, 0), (.73, 0), (1, .085), (1, .60), (.965, .665), (.395, .44), (.395, .34), (.365, .30), (.38, .19), (.46, .155), (.555, .15), (.59, .135)])]}
# 器の釉薬が木目と似た色の写真は、卓が写っている隅だけを対象にする
ONLY = {"katsu": [[(0, 0), (.21, 0), (.12, .07), (0, .15)], [(.86, 0), (1, 0), (1, .11), (.93, .05)]]}
ALL_BG = ["donabe"]      # 布と木目が混ざる写真は、料理と器以外をすべて落とす
SUMI_L = 5.0          # 墨の明るさ（Lab の L）

def regrade(name, out=None):
    im = Image.open(os.path.join(ROOT, "img_src", name + ".jpg")).convert("RGB")
    a = np.asarray(im, dtype=np.float32) / 255
    lab = color.rgb2lab(a)
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    hsv = color.rgb2hsv(a)
    h, s, v = hsv[..., 0] * 360, hsv[..., 1], hsv[..., 2]
    seed = (h > 20) & (h < 42) & (s > .2) & (s < .6) & (v > .6)
    # 画面の縁に近い種だけで木目の色を決める
    edge = np.zeros_like(seed); m = max(8, int(min(seed.shape) * .06))
    edge[:m] = edge[-m:] = True; edge[:, :m] = edge[:, -m:] = True
    px = np.stack([A[seed & edge], B[seed & edge]], 1)
    if len(px) < 500: px = np.stack([A[seed], B[seed]], 1)
    mu = px.mean(0); cov = np.cov(px.T) + np.eye(2) * 2.0
    d = np.stack([A - mu[0], B - mu[1]], -1)
    md = np.sqrt(np.einsum("...i,ij,...j->...", d, np.linalg.inv(cov), d))
    Lw = np.median(L[seed & edge]) if (seed & edge).sum() > 500 else np.median(L[seed])
    cand = (md < 3.2) & (L > Lw * .38)
    cand = ndi.binary_closing(np.pad(cand, 4, mode="edge"), iterations=2)[4:-4, 4:-4]
    lab_, n = ndi.label(cand)
    ids = set(np.unique(np.concatenate([lab_[0], lab_[-1], lab_[:, 0], lab_[:, -1]]))) - {0}
    sz = ndi.sum(cand, lab_, range(1, n + 1))
    bg = np.isin(lab_, [i for i in ids if sz[i - 1] > cand.size * .002])
    fg = fgmask(im)
    if name in PROTECT:
        pm = Image.new("L", im.size, 0); dr = ImageDraw.Draw(pm); W, H = im.size
        for kind, c in PROTECT[name]:
            if kind == "ellipse": dr.ellipse((c[0] * W, c[1] * H, c[2] * W, c[3] * H), fill=255)
            else: dr.polygon([(x * W, y * H) for x, y in c], fill=255)
        fg = fg | (np.asarray(pm) > 0)
    if name in WHITE:
        cand = (s < .13) & (v > .70)
        cand = ndi.binary_closing(np.pad(cand, 4, mode="edge"), iterations=2)[4:-4, 4:-4]
        lab_, n = ndi.label(cand)
        ids = set(np.unique(np.concatenate([lab_[0], lab_[-1], lab_[:, 0], lab_[:, -1]]))) - {0}
        white = np.isin(lab_, list(ids))
        Lw = np.median(L[white & ~fg])
        bg = ~ndi.binary_erosion(fg, iterations=2)            # 皿が画面いっぱいなので、料理以外はすべて皿
        alpha = ndi.gaussian_filter(bg.astype(np.float32), 1.0)
        rel = np.clip(L / Lw, 0, 1.03)
        dark = np.stack([SUMI_L * (.5 + 2.2 * rel ** 4), A * 0, B * 0 + .6], -1)   # 皿の陰影は残す
        outlab = lab * (1 - alpha[..., None]) + dark * alpha[..., None]
        rgb = np.clip(color.lab2rgb(outlab), 0, 1)
        Image.fromarray((rgb * 255).astype(np.uint8)).save(out or os.path.join(ROOT, "img", name + ".jpg"), quality=88)
        return round(float(bg.mean()), 2)
    if name in ALL_BG: bg = ~ndi.binary_dilation(fg, iterations=1)
    else: bg = ndi.binary_opening(bg & ~ndi.binary_dilation(fg, iterations=3), iterations=2)
    only = np.ones(bg.shape, bool)
    if name in ONLY:
        om = Image.new("L", im.size, 0); dr = ImageDraw.Draw(om); W, H = im.size
        for c in ONLY[name]: dr.polygon([(x * W, y * H) for x, y in c], fill=255)
        only = np.asarray(om) > 0; bg = bg & only
    if name not in ALL_BG:
        safe = ~ndi.binary_dilation(fg, iterations=3) & only
        deep = name in PROTECT                                # 影の深い木目まで拾う
        loose = (md < (8 if deep else 5.5)) & (L > Lw * (.12 if deep else .25)) & safe   # 器のきわに残る木目の色
        bg = bg | (ndi.binary_dilation(bg, iterations=30 if deep else 7) & loose)
        inv, k = ndi.label(~bg)                               # 木目に囲まれた小さな残り
        small = np.isin(inv, 1 + np.flatnonzero(ndi.sum(~bg, inv, range(1, k + 1)) < bg.size * .0006))
        bg = bg | (small & safe)
    alpha = ndi.gaussian_filter(ndi.binary_dilation(bg, iterations=2).astype(np.float32), 1.6)
    # 木目の濃淡と影は残したまま、明るさだけ墨へ
    rel = np.clip(L / max(Lw, 1), 0, 1.15)
    dark = np.stack([SUMI_L * (.35 + .65 * rel ** 1.6), A * .06, B * .10 + .6], -1)
    outlab = lab * (1 - alpha[..., None]) + dark * alpha[..., None]
    rgb = np.clip(color.lab2rgb(outlab), 0, 1)
    Image.fromarray((rgb * 255).astype(np.uint8)).save(out or os.path.join(ROOT, "img", name + ".jpg"), quality=88)
    return round(float(bg.mean()), 2)

if __name__ == "__main__":
    for n in (sys.argv[1:] or WOOD):
        print(n, regrade(n, f"/tmp/shots/rg_{n}.jpg" if os.environ.get("TRY") else None))
