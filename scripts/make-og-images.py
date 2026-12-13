"""SNS 共有用の OGP 画像（1200x630）を作る。ロゴ（左上）+ ページ名 + ガルちゃん + そのページらしいキャラクター。

使い方: python3 scripts/make-og-images.py [設定JSON] [出力先]
  設定JSON の既定は scripts/og-images.json、出力先の既定は JSON の "out"（このファイルから見た相対パス）。

設定JSON:
{
  "out": "../public/og",
  "logo": {"icon": "../public/icon.png", "text": "Garoop（ガループ）"}   # または {"image": "../public/logo.png"}（横長ロゴ）
  "images": [
    {"slug": "home", "bg": "#d9f2ff", "accent": "#00a7ea", "kicker": "RECRUIT", "title": "採用情報",
     "sub": "1行目\\n2行目\\n3行目", "url": "garoop.jp/recruit", "bubble": "いっしょに はたらこう！",
     "extras": [{"img": "hatch-pet:nyacoco", "h": 105, "x": 690, "y": 300}]}
  ]
}
画像のパスは、このファイルから見た相対パスか絶対パス。"hatch-pet:<id>" は garoop-data のキャラクター、
"garoop-data:<path>" は garoop-data/public 以下の画像。garoop-data はリポジトリと同じ階層に置く
（別の場所なら環境変数 GAROOP_DATA に garoop-data/public のパスを入れる）。
フォントは macOS のヒラギノ角ゴシックを使う。
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1200, 630
HERE = os.path.dirname(os.path.abspath(__file__))
F = "/System/Library/Fonts/ヒラギノ角ゴシック W{}.ttc"


def find_data_dir():
    if os.environ.get("GAROOP_DATA"):
        return os.environ["GAROOP_DATA"]
    d = HERE
    for _ in range(6):
        cand = os.path.join(d, "garoop-data", "public")
        if os.path.isdir(cand):
            return cand
        d = os.path.dirname(d)
    sys.exit("garoop-data/public が見つかりません（リポジトリと同じ階層に置いてください）")


DATA = find_data_dir()


def resolve(path, base):
    if path.startswith("hatch-pet:"):
        return f"{DATA}/hatch-pets/{path.split(':', 1)[1]}/icon.webp"
    if path.startswith("garoop-data:"):
        return f"{DATA}/{path.split(':', 1)[1].lstrip('/')}"
    return path if os.path.isabs(path) else os.path.normpath(os.path.join(base, path))


def font(w, size):
    return ImageFont.truetype(F.format(w), size)


def load(path, h=None, w=None):
    im = Image.open(path).convert("RGBA")
    im = im.crop(im.getbbox())
    if w is not None and (h is None or im.width * h / im.height > w):
        return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def gradient_text(img, xy, text, fnt, c1, c2):
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).text(xy, text, font=fnt, fill=255)
    box = mask.getbbox()
    grad = Image.new("RGBA", img.size)
    gd = ImageDraw.Draw(grad)
    a, b = rgb(c1), rgb(c2)
    for x in range(box[0], box[2] + 1):
        t = (x - box[0]) / max(1, box[2] - box[0])
        gd.line([(x, box[1]), (x, box[3])], fill=tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (255,))
    img.paste(grad, (0, 0), mask)


def shadowed(base, im, xy, blur=10, alpha=60):
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.putalpha(im.getchannel("A").point(lambda v: v * alpha // 255))
    pad = Image.new("RGBA", (im.width + blur * 4, im.height + blur * 4), (0, 0, 0, 0))
    pad.paste(sh, (blur * 2, blur * 2))
    pad = pad.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(pad, (xy[0] - blur * 2, xy[1] - blur * 2 + 8))
    base.alpha_composite(im, xy)


def fit_font(d, text, weight, size, max_w, min_size):
    while size > min_size and d.textlength(text, font=font(weight, size)) > max_w:
        size -= 2
    return font(weight, size)


def draw_logo(img, logo, base):
    if "image" in logo:
        im = load(resolve(logo["image"], base), h=logo.get("h", 70), w=480)
        img.alpha_composite(im, (60, 52 + (78 - im.height) // 2))
        return
    tile = Image.new("RGBA", (78, 78), (0, 0, 0, 0))
    ImageDraw.Draw(tile).rounded_rectangle([0, 0, 77, 77], radius=20, fill=(255, 244, 244, 255), outline=(255, 214, 216, 255), width=2)
    icon = load(resolve(logo.get("icon", "garoop-data:garuchan.webp"), base), h=66, w=66)
    tile.alpha_composite(icon, ((78 - icon.width) // 2, (78 - icon.height) // 2 + 2))
    img.alpha_composite(tile, (60, 52))
    d = ImageDraw.Draw(img)
    fnt = fit_font(d, logo["text"], 7, 40, 520, 26)
    gradient_text(img, (154, 91 - fnt.size // 2 - 4), logo["text"], fnt, logo.get("from", "#ff8a95"), logo.get("to", "#f6a58e"))


def make(spec, logo, out, base):
    img = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(img)
    top = rgb(spec.get("bg", "#d9f2ff"))
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(round(top[i] + (255 - top[i]) * t * 0.85) for i in range(3)) + (255,))

    deco = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(deco)
    for cx, cy, r in [(980, 360, 300), (90, 600, 140), (640, -40, 110)]:
        dd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, 120))
    img.alpha_composite(deco)

    draw_logo(img, spec.get("logo", logo), base)

    d = ImageDraw.Draw(img)
    accent = rgb(spec.get("accent", "#00a7ea"))
    d.text((64, 196), spec.get("kicker", ""), font=font(7, 26), fill=accent)
    tf = fit_font(d, spec["title"], 8, 96, 600, 40)
    d.text((60, 232), spec["title"], font=tf, fill=(34, 34, 34))
    y = 232 + tf.size + 34
    for line in spec.get("sub", "").split("\n")[:3]:
        d.text((64, y), line, font=fit_font(d, line, 6, 31, 600, 22), fill=(85, 85, 85))
        y += 50
    url = spec.get("url")
    if url:
        uf = font(6, 24)
        d.rounded_rectangle([64, 540, 64 + 44 + d.textlength(url, font=uf), 586], radius=23, fill=(255, 255, 255, 230))
        d.text((86, 549), url, font=uf, fill=accent)

    garu = load(resolve(spec.get("garuchan", "garoop-data:garuchan_stand.webp"), base), h=430)
    for ex in spec.get("extras", []):
        shadowed(img, load(resolve(ex["img"], base), h=ex.get("h", 100), w=ex.get("w")), (ex["x"], ex["y"]), blur=6, alpha=40)
    shadowed(img, garu, (940 - garu.width // 2, H - garu.height - 22))

    bubble = spec.get("bubble")
    if bubble:
        bf = fit_font(d, bubble, 7, 27, 420, 20)
        tw = d.textlength(bubble, font=bf)
        bx2, by1 = 1150, 40
        bx1, by2 = bx2 - tw - 56, by1 + 64
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle([bx1, by1, bx2, by2], radius=32, fill=(255, 255, 255, 255), outline=(255, 182, 196, 255), width=3)
        tx = max(bx1 + 40, 820)
        ld.polygon([(tx, by2 - 3), (tx + 30, by2 - 3), (tx + 4, by2 + 26)], fill=(255, 255, 255, 255))
        ld.line([(tx, by2 - 1), (tx + 4, by2 + 26), (tx + 30, by2 - 1)], fill=(255, 182, 196, 255), width=3)
        ld.text((bx1 + 28, by1 + 32 - bf.size // 2 - 3), bubble, font=bf, fill=(224, 85, 131))
        img.alpha_composite(layer)

    fmt = spec.get("format", "png")
    path = os.path.join(out, f"{spec['slug']}.{fmt}")
    rgbimg = img.convert("RGB")
    if fmt in ("jpg", "jpeg"):
        rgbimg.save(path, quality=88, optimize=True)
    elif fmt == "webp":
        rgbimg.save(path, quality=90, method=6)
    else:
        rgbimg.save(path, optimize=True)
    return path


def main():
    cfg_path = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, "og-images.json")
    base = os.path.dirname(cfg_path)
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    out = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else resolve(cfg["out"], base)
    os.makedirs(out, exist_ok=True)
    for spec in cfg["images"]:
        print(make(spec, cfg.get("logo", {"text": "Garoop（ガループ）"}), out, base))


if __name__ == "__main__":
    main()
