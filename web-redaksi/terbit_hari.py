"""Tab Terbit: jumlah artikel per hari (terbit vs terjadwal) langsung dari WordPress. Hanya membaca, tanpa AI."""
import datetime as dt
import html
import threading
import time

import konfig
import terbit

E_ = html.escape
HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
_cache = {}
_kunci = threading.Lock()


def _post(tgl):
    """Post pada tanggal itu (cache 60 dtk; hari lampau 10 mnt)."""
    umur = 60 if tgl >= konfig.kini().date() else 600
    with _kunci:
        c = _cache.get(tgl)
        if c and time.time() - c[0] < umur:
            return c[1]
    p = [x for x in terbit.post_hari(tgl) if x["date"][:10] == tgl.isoformat()]
    with _kunci:
        _cache[tgl] = (time.time(), p)
    return p


def _tgl(t):
    return f"{HARI[t.weekday()]} {t.day:02d}/{t.month:02d}"


def halaman(q):
    if not terbit.siap():
        return '<div class="k">Akun WordPress belum diisi di Pengaturan.</div>', 0
    hari = konfig.kini().date()
    o = []
    try:
        ini = _post(hari)
        pub = [x for x in ini if x["status"] == "publish"]
        jad = [x for x in ini if x["status"] == "future"]
        o.append(f'<h2>Hari ini · {_tgl(hari)}</h2><div class="k"><span class="t g">terbit {len(pub)}</span>'
                 f'<span class="t y">terjadwal {len(jad)}</span><span class="t">total {len(ini)}</span>'
                 f'<div class="m">Sumber: WordPress langsung (terbit + terjadwal), bukan catatan agen. Dihitung per tanggal tayang, zona WIB.</div></div>')
        baris = []
        for x in ini:
            ok = x["status"] == "publish"
            baris.append(f'<div class="k"><span class="t {"g" if ok else "y"}">{"terbit" if ok else "terjadwal"}</span>'
                         f'<span class="t">{E_(x["date"][11:16])}</span> '
                         f'<a href="{E_(x["link"])}" target="_blank" rel="noopener noreferrer">{E_(html.unescape(x["title"]))}</a></div>')
        o.append("".join(baris) or '<div class="k">Belum ada artikel hari ini.</div>')
        o.append("<h2>Per hari</h2>")
        for d in range(-7, 8):
            t = hari + dt.timedelta(days=d)
            p = ini if d == 0 else _post(t)
            if not p and d > 0:
                continue
            a = sum(x["status"] == "publish" for x in p)
            b = sum(x["status"] == "future" for x in p)
            tanda = " (hari ini)" if d == 0 else ""
            o.append(f'<div class="k"><b>{_tgl(t)}{tanda}</b> <span class="t g">terbit {a}</span>'
                     f'<span class="t y">terjadwal {b}</span><span class="t">total {len(p)}</span></div>')
    except Exception as e:
        print("TERBIT-HARI:", type(e).__name__, konfig.samarkan(e), flush=True)
        o.append('<div class="k">Gagal membaca WordPress; coba muat ulang.</div>')
    return "".join(o), 60
