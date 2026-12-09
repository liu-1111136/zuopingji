# -*- coding: utf-8 -*-
"""挑选并压缩作品集图片，生成总览contact sheet"""
import os, json
from PIL import Image, ImageDraw, ImageFont

ROOT = r"C:\Users\Y\Desktop\个人简历网站资料\新整理作品集"
OUT = r"C:\Users\Y\Desktop\个人简历网站资料\作品集网站-Fuel风格\assets\p"
SHEET = r"C:\Users\Y\Desktop\个人简历网站资料\作品集网站-Fuel风格\tmp_sheet.jpg"
os.makedirs(OUT, exist_ok=True)

SLUGS = {
    "爱德福": "aidefu", "宝可梦": "baokemeng", "茶室": "chashi",
    "电竞酒店": "dianjing", "东北菜馆": "dongbei", "汉堡店": "hanbao",
    "华创天盛": "huachuang", "健身房": "jianshen", "律师事务所": "lvshi",
    "美式别墅": "bieshu", "摩亿姿女装店": "moyizi", "普拉提": "pulati",
    "山野优选": "shanye", "盛思梵美容馆": "shengsifan", "世豪02.026": "shihao",
    "台球厅": "taiqiu", "榆林好礼": "yulin", "知瑾": "zhijin",
    "中建": "zhongjian", "足疗店": "zuliao", "醉东湖": "zuidonghu",
}
MAX_PER = {"shihao": 8, "bieshu": 6, "zuidonghu": 7}
EXTS = {".jpg", ".jpeg", ".png", ".webp"}

def collect(folder):
    files = []
    for dp, dn, fn in os.walk(folder):
        for f in sorted(fn):
            if os.path.splitext(f)[1].lower() in EXTS:
                files.append(os.path.join(dp, f))
    return sorted(files)

manifest = {}
thumbs = []
for name in sorted(os.listdir(ROOT)):
    fp = os.path.join(ROOT, name)
    if os.path.isdir(fp):
        slug = SLUGS.get(name)
        if not slug:
            print("SKIP unknown folder:", name); continue
        files = collect(fp)
        # 全量收录：不再抽样，项目内所有效果图都进入详情
        outs = []
        for i, f in enumerate(files, 1):
            im = Image.open(f).convert("RGB")
            im.thumbnail((1600, 1600), Image.LANCZOS)
            out = os.path.join(OUT, f"{slug}-{i}.jpg")
            im.save(out, "JPEG", quality=78, optimize=True, progressive=True)
            outs.append({"file": f"assets/p/{slug}-{i}.jpg", "src": os.path.relpath(f, ROOT),
                         "w": im.width, "h": im.height})
        manifest[slug] = {"name": name, "images": outs}
        thumbs.append((name, os.path.join(OUT, f"{slug}-1.jpg")))
        print(slug, len(outs), "ok")
    elif name == "快闪展厅.jpg":
        im = Image.open(fp).convert("RGB")
        im.thumbnail((1600, 1600), Image.LANCZOS)
        out = os.path.join(OUT, "kuaishan-1.jpg")
        im.save(out, "JPEG", quality=78, optimize=True, progressive=True)
        manifest["kuaishan"] = {"name": "快闪展厅", "images": [
            {"file": "assets/p/kuaishan-1.jpg", "src": name, "w": im.width, "h": im.height}]}
        thumbs.append(("快闪展厅", out))
        print("kuaishan 1 ok")

with open(os.path.join(OUT, "..", "manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=1)

# contact sheet
CW, CH, LAB, COLS = 340, 240, 34, 6
rows = (len(thumbs) + COLS - 1) // COLS
sheet = Image.new("RGB", (CW * COLS, (CH + LAB) * rows), (24, 24, 24))
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 20)
except Exception:
    font = ImageFont.load_default()
for i, (name, path) in enumerate(thumbs):
    x, y = (i % COLS) * CW, (i // COLS) * (CH + LAB)
    im = Image.open(path); im.thumbnail((CW - 8, CH - 8), Image.LANCZOS)
    sheet.paste(im, (x + (CW - im.width) // 2, y + (CH - im.height) // 2))
    d.text((x + 8, y + CH + 4), f"{i+1}. {name}", fill=(255, 200, 120), font=font)
sheet.save(SHEET, "JPEG", quality=82)
total = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
print("TOTAL assets MB:", round(total / 1048576, 1), "| projects:", len(manifest))