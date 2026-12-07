#!/usr/bin/env python3
"""Tempel logo resmi Elharamain News DI DALAM gambar, dalam lencana putih di tengah bawah.
Ukuran gambar tidak berubah. Pakai: python3 tempel_logo.py masukan.png keluaran.png"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw

src, dst = sys.argv[1], sys.argv[2]
img = Image.open(src).convert("RGBA")
logo = Image.open(Path(__file__).with_name("logo-elharamain-news.png")).convert("RGBA")
logo = logo.crop(logo.getchannel("A").getbbox())
w, h = img.size
scale = min(w * 0.34 / logo.width, h * 0.048 / logo.height)
logo = logo.resize((round(logo.width * scale), round(logo.height * scale)), Image.LANCZOS)
px, py = round(w * 0.035), round(h * 0.008)
bw, bh = max(logo.width + 2 * px, round(w * 0.36)), logo.height + 2 * py
x, y = (w - bw) // 2, h - bh - round(h * 0.003)
ImageDraw.Draw(img).rounded_rectangle([x, y, x + bw, y + bh], radius=bh // 4, fill="white",
                                      outline=(212, 168, 74, 255), width=max(2, w // 300))
img.alpha_composite(logo, ((w - logo.width) // 2, y + py))
img.convert("RGB").save(dst)
print(dst, img.size)
