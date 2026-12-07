#!/usr/bin/env python3
"""Infografis 4 artikel haji khusus 7 Des: HTML+SVG lokal -> PNG 1080x1350 (cadangan saat image_generate kena limit)."""
import subprocess, tempfile, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAVY, GOLD, BLUE = "#0d2a5c", "#d4a84a", "#2457a6"


def svg(body, size=120):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 100 100">{body}</svg>'


I = {
    "orang": f'<circle cx="34" cy="30" r="15" fill="#f1c7a0"/><path d="M12 90c0-26 10-40 22-40s22 14 22 40z" fill="#eef1f6" stroke="{BLUE}" stroke-width="3"/><circle cx="70" cy="36" r="19" fill="#fff" stroke="{BLUE}" stroke-width="3"/><circle cx="70" cy="38" r="11" fill="#f1c7a0"/><path d="M50 90c0-24 9-36 20-36s20 12 20 36z" fill="#fff" stroke="{BLUE}" stroke-width="3"/>',
    "kursi": f'<rect x="30" y="8" width="36" height="56" rx="12" fill="{BLUE}"/><rect x="22" y="56" width="56" height="18" rx="8" fill="{NAVY}"/><rect x="16" y="44" width="10" height="30" rx="5" fill="#aab4c6"/><rect x="74" y="44" width="10" height="30" rx="5" fill="#aab4c6"/><path d="M34 74l-6 20M66 74l6 20" stroke="#8c97ab" stroke-width="6" stroke-linecap="round"/>',
    "kalender": f'<rect x="10" y="18" width="80" height="74" rx="9" fill="#fff" stroke="{NAVY}" stroke-width="4"/><rect x="10" y="18" width="80" height="22" rx="9" fill="{BLUE}"/><path d="M30 8v18M70 8v18" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/>' + "".join(f'<rect x="{x}" y="{y}" width="12" height="10" rx="2" fill="{GOLD if (x, y) == (62, 66) else "#c3d0e8"}"/>' for x in (22, 42, 62) for y in (50, 66)),
    "cari": f'<circle cx="42" cy="42" r="28" fill="#e8f0fc" stroke="{NAVY}" stroke-width="7"/><path d="M63 63l26 26" stroke="{GOLD}" stroke-width="12" stroke-linecap="round"/><path d="M29 43l9 9 18-19" fill="none" stroke="{BLUE}" stroke-width="7"/>',
    "dompet": f'<rect x="10" y="26" width="80" height="60" rx="11" fill="{BLUE}"/><path d="M18 26l50-14 6 14" fill="{GOLD}"/><rect x="58" y="44" width="36" height="24" rx="7" fill="{NAVY}"/><circle cx="70" cy="56" r="5" fill="{GOLD}"/>',
    "paspor": f'<rect x="20" y="8" width="60" height="84" rx="8" fill="{NAVY}"/><circle cx="50" cy="42" r="18" fill="none" stroke="{GOLD}" stroke-width="4"/><path d="M32 42h36M50 24c-11 10-11 26 0 36M50 24c11 10 11 26 0 36" fill="none" stroke="{GOLD}" stroke-width="3"/><rect x="34" y="72" width="32" height="6" rx="3" fill="{GOLD}"/>',
    "sehat": f'<path d="M50 88C20 68 8 50 12 34c5-20 29-22 38-5 9-17 33-15 38 5 4 16-8 34-38 54z" fill="{BLUE}"/><path d="M18 50h18l7-14 12 28 8-14h19" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>',
    "berkas": f'<path d="M20 8h42l20 20v64H20z" fill="#fff" stroke="{NAVY}" stroke-width="4"/><path d="M62 8v20h20" fill="{GOLD}"/><path d="M32 46h36M32 60h36M32 74h24" stroke="{BLUE}" stroke-width="6" stroke-linecap="round"/>',
    "hati": f'<path d="M50 86C22 67 10 50 14 34c5-19 28-21 36-4 8-17 31-15 36 4 4 16-8 33-36 52z" fill="{BLUE}"/>',
    "buku": f'<path d="M8 22c16-8 30-6 42 4 12-10 26-12 42-4v60c-16-6-30-4-42 6-12-10-26-12-42-6z" fill="#fff" stroke="{NAVY}" stroke-width="5"/><path d="M50 26v62" stroke="{NAVY}" stroke-width="4"/><path d="M18 40h22M18 54h22M60 40h22M60 54h22" stroke="{GOLD}" stroke-width="5"/>',
    "doa": f'<path d="M46 90V40c0-8-10-8-11 0l-3 22-14 12v16z" fill="#f1c7a0" stroke="{NAVY}" stroke-width="3"/><path d="M54 90V40c0-8 10-8 11 0l3 22 14 12v16z" fill="#f1c7a0" stroke="{NAVY}" stroke-width="3"/><path d="M50 6v14M32 12l7 12M68 12l-7 12" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>',
    "salam": f'<circle cx="28" cy="30" r="14" fill="{BLUE}"/><circle cx="72" cy="30" r="14" fill="{GOLD}"/><path d="M8 86c0-24 8-36 20-36s20 12 20 36z" fill="{BLUE}"/><path d="M52 86c0-24 8-36 20-36s20 12 20 36z" fill="{GOLD}"/>',
    "masjid": f'<path d="M22 88V52c0-12 14-22 28-34 14 12 28 22 28 34v36z" fill="{BLUE}"/><rect x="8" y="34" width="9" height="54" fill="{NAVY}"/><rect x="83" y="34" width="9" height="54" fill="{NAVY}"/><path d="M12 20l7 15H5zM88 20l7 15H81z" fill="{GOLD}"/><path d="M42 88V70c0-12 16-12 16 0v18z" fill="#fff"/>',
}

MECCA = f'''<svg width="320" height="300" viewBox="0 0 320 300">
<g fill="#e3d6b8"><rect x="188" y="70" width="46" height="190"/><rect x="152" y="130" width="30" height="130"/><rect x="240" y="120" width="30" height="140"/><rect x="276" y="165" width="34" height="95"/><path d="M211 12l9 58h-18z"/></g>
<circle cx="211" cy="105" r="17" fill="#fff" stroke="{GOLD}" stroke-width="4"/><path d="M211 94v11l8 5" stroke="{NAVY}" stroke-width="3" fill="none"/>
<path d="M205 12a9 9 0 1012 0" fill="none" stroke="{GOLD}" stroke-width="4"/>
<path d="M40 165l62-18 88 14v103H40z" fill="#17171b"/><path d="M40 190l62-12 88 10v15l-88-11-62 12z" fill="{GOLD}"/><rect x="132" y="215" width="24" height="49" fill="{GOLD}"/></svg>'''

PETUGAS = f'''<svg width="170" height="190" viewBox="0 0 170 190">
<path d="M20 190c0-55 25-78 62-78s62 23 62 78z" fill="#fff"/><path d="M34 190c2-45 18-68 34-74l14 30 14-30c16 6 32 29 34 74z" fill="{BLUE}"/>
<circle cx="82" cy="70" r="40" fill="#f1c7a0"/><path d="M40 55c4-34 24-42 42-42s38 8 42 42c-26-10-58-10-84 0z" fill="{NAVY}"/>
<circle cx="68" cy="72" r="5" fill="#24160f"/><circle cx="96" cy="72" r="5" fill="#24160f"/><path d="M66 90c9 10 23 10 32 0" stroke="#8a3b2b" stroke-width="5" fill="none" stroke-linecap="round"/>
<rect x="94" y="150" width="22" height="28" rx="3" fill="#fff"/><path d="M82 146l22 6" stroke="{GOLD}" stroke-width="3"/></svg>'''

CSS = f'''*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;background:#fdfbf6;color:{NAVY};font-family:'Liberation Sans','DejaVu Sans',sans-serif;font-weight:700;display:flex;flex-direction:column}}
header{{height:300px;position:relative;flex:none}}
.ban{{position:absolute;left:0;top:0;width:800px;height:230px;background:{NAVY};border-radius:0 0 130px 0;border-bottom:10px solid {GOLD};color:#fff;display:flex;align-items:center;padding:0 50px;font-size:62px;line-height:1.12}}
.sub{{position:absolute;left:50px;top:248px;font-size:34px}}
.mec{{position:absolute;right:4px;top:0}}
main{{flex:1;display:flex;flex-direction:column;justify-content:space-between;padding:10px 36px 22px;min-height:0}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:22px}}
.card{{position:relative;background:#fff;border:3px solid #ead9ae;border-radius:30px;display:flex;align-items:center;gap:20px;padding:34px 24px 22px}}
.no{{position:absolute;left:14px;top:12px;width:54px;height:54px;border-radius:50%;background:{GOLD};color:{NAVY};font-size:32px;display:flex;align-items:center;justify-content:center}}
.card svg{{flex:none}}
.t{{font-size:30px;line-height:1.2}} .big{{font-size:62px;line-height:1.05;display:block}} .mid{{font-size:40px;line-height:1.15;display:block}}
.note{{background:#fdf0d2;border:3px solid {GOLD};border-radius:28px;padding:24px 34px}}
.note b{{display:block;font-size:42px;margin-bottom:8px}} .note span{{font-size:32px;line-height:1.28}}
footer{{height:150px;flex:none;background:{NAVY};border-top:9px solid {GOLD};position:relative}}
footer svg{{position:absolute;left:36px;bottom:0}}'''


def card(n, icon, html, size=130):
    return f'<div class="card"><div class="no">{n}</div>{svg(I[icon], size)}<div class="t">{html}</div></div>'


def page(title, sub, main):
    return f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><header><div class="ban"><div>{title}</div></div><div class="mec">{MECCA}</div><div class="sub">{sub}</div></header><main>{main}</main><footer>{PETUGAS}</footer>'


def note(head, text):
    return f'<div class="note"><b>{head}</b><span>{text}</span></div>'


P = {}
P["1-pelunasan"] = page("Update Pelunasan<br>Haji Khusus 2027", "Data Kemenhaj per 7 Desember 2026",
    '<div class="grid" style="grid-auto-rows:312px">'
    + card(1, "orang", '<span class="big">13.203</span>jamaah sudah lunas<br>79,7% dari kuota pelunasan')
    + card(2, "kursi", 'Sisa<span class="big">3.370</span>kursi<br>Kuota pelunasan 16.573')
    + card(3, "kalender", 'Pelunasan Tahap 2<span class="mid">10–16<br>Desember 2026</span>')
    + card(4, "kalender", 'Pengisian sisa kuota<br>paling lambat<span class="mid">7 Januari 2027</span>')
    + '</div>' + note("Catatan Penting!", "Pelunasan atau status cadangan belum otomatis menjamin berangkat 2027."))

P["2-cadangan"] = page("Apa Itu Jamaah<br>Cadangan?", "Haji Khusus 2027 · data per 7 Desember 2026",
    '<div class="grid" style="grid-auto-rows:270px">'
    + card(1, "orang", '<span class="mid">Kuota Utama</span>Nomor porsi masuk urutan berangkat tahun itu')
    + card(2, "salam", '<span class="mid">Cadangan</span>Urutan berikutnya, mengisi kursi yang tidak dilunasi')
    + '</div><div class="note" style="background:#fff;text-align:center"><b style="font-size:36px">Sudah melunasi</b><div style="display:flex;justify-content:space-around"><div><span style="font-size:80px">7.450</span><br><span>Cadangan</span></div><div><span style="font-size:80px">5.753</span><br><span>Kuota utama</span></div></div></div>'
    + f'<div class="card" style="padding:18px 24px">{svg(I["cari"], 100)}<div class="t">Cek nomor porsi<span class="mid">haji.go.id/estimasi-keberangkatan</span></div></div>'
    + note("Catatan Penting!", "Melunasi sebagai cadangan belum otomatis menjamin berangkat 2027."))

rows = [("cari", "Cek nomor porsi berkala"), ("dompet", "Siapkan dana pelunasan"), ("paspor", "Pastikan paspor masih berlaku"), ("sehat", "Jaga kesehatan dan istithaah"), ("berkas", "Lengkapi dokumen")]
P["3-persiapan"] = page("5 Persiapan Menunggu<br>Panggilan Haji", "Haji Khusus",
    "".join(f'<div class="card" style="height:136px;padding:12px 30px 12px 92px;gap:34px"><div class="no" style="top:38px;left:20px">{n}</div>{svg(I[i], 100)}<div style="font-size:42px">{t}</div></div>' for n, (i, t) in enumerate(rows, 1))
    + note("Catatan Penting!", "Jangan sampai sudah dipanggil, tapi terlewat karena belum siap."))

six = [("hati", "Luruskan niat"), ("buku", "Pelajari manasik"), ("doa", "Perbanyak doa"), ("salam", "Selesaikan urusan dengan sesama"), ("masjid", "Biasakan ibadah harian"), ("sehat", "Jaga kesehatan")]
P["4-bekal"] = page("Bekal Menunggu<br>Panggilan ke Baitullah", "Menuju haji mabrur",
    '<div class="grid" style="grid-auto-rows:210px">' + "".join(card(n, i, f'<span style="font-size:36px">{t}</span>', 112) for n, (i, t) in enumerate(six, 1)) + '</div>'
    + '<div class="note" style="text-align:center"><span style="font-size:38px">“Haji mabrur tidak ada balasan baginya kecuali surga.”</span><br><span style="font-size:28px">(HR. Bukhari &amp; Muslim)</span></div>')

logo = HERE.parent / "routine/infografis-threads/tempel_logo.py"
tmp = Path(tempfile.mkdtemp(prefix="infog-"))
for name, html in P.items():
    h = tmp / f"{name}.html"
    h.write_text(html, encoding="utf-8")
    raw = tmp / f"{name}.png"
    subprocess.run(["google-chrome", "--headless=new", f"--user-data-dir={tmp}/profil", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1080,1350", f"--screenshot={raw}", h.as_uri()], check=True, capture_output=True, timeout=60)
    subprocess.run(["python3", str(logo), str(raw), str(HERE / f"infografis-{name}.png")], check=True)
shutil.rmtree(tmp, ignore_errors=True)
