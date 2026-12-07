#!/usr/bin/env python3
"""kalibrasi_lint.py - uji lint pada paket slot ronde (naskah penulis = final.html) dan naskah sesudah Pemred.

Naskah 'sesudah' = isi WordPress publik bila post sudah terbit (cache --after DIR berisi <id>.json),
selain itu final.html dengan penggantian old->new dari <slot>/pemred.json (perkiraan; tidak memuat perubahan judul/gambar/pengganti besar).
Keluaran: recall terhadap penggantian Pemred (per kelas), jumlah tanda palsu, dan daftar temuan pada naskah sesudah.
Pemakaian: python3 tools/kalibrasi_lint.py ronde-a-1205 ronde-b-1205 ronde-a-1206 ronde-b-1206 [--after DIR] [--sebelum]
"""
import argparse, glob, json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lint_artikel as L

R = L.REPO + "/"


def toks(s): return L.kata(L.bersih(s))
def gram(w, n=4): return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


def sesudah(slot, after):
    html_, meta = L.baca_slot(slot)
    pid = meta.get("post_id")
    f = os.path.join(after or "", f"{pid}.json")
    if after and os.path.exists(f):
        d = json.load(open(f, encoding="utf-8"))
        g = lambda v: v.get("rendered") if isinstance(v, dict) else v
        m2 = dict(meta); m2.update(title=g(d["title"]), excerpt=g(d["excerpt"]), category=d.get("categories"), tags=d.get("tags"))
        return g(d["content"]), m2, "WP"
    pm = os.path.join(slot, "pemred.json")
    if os.path.exists(pm):
        p = json.load(open(pm, encoding="utf-8"))
        for r in p.get("replacements") or []:
            html_ = html_.replace(r["old"], r["new"])
        m2 = dict(meta)
        if p.get("title_new"): m2["title"] = p["title_new"]
        if p.get("excerpt_new"): m2["excerpt"] = p["excerpt_new"]
        return html_, m2, "REPL"
    return html_, meta, "ASLI"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ronde", nargs="+"); ap.add_argument("--after")
    ap.add_argument("--tanpa-salinan", action="store_true")
    a = ap.parse_args()
    slots = []
    for r in a.ronde:
        slots += sorted(glob.glob(os.path.join(r, "[0-9][0-9][0-9][0-9]")))
    tot_rep = hit = 0
    per = collections.Counter(); sebelum_fail = collections.Counter(); sesudah_fail = collections.Counter()
    rep_detail = []
    sesudah_temuan = []
    for sl in slots:
        html0, meta0 = L.baca_slot(sl)
        T0, _ = L.cek(html0, meta0, sl, salinan=not a.tanpa_salinan)
        for k, l, p, q in T0: sebelum_fail[(k, l)] += 1
        pm = os.path.join(sl, "pemred.json")
        reps = json.load(open(pm)).get("replacements") or [] if os.path.exists(pm) else []
        for r in reps:
            ow = toks(r["old"]); og = gram(ow); tot_rep += 1
            hits = [k for k, l, p, q in T0 if (og and og & gram(toks(q))) or (len(ow) < 4 and " ".join(ow) in " ".join(toks(q)))]
            if hits: hit += 1
            rep_detail.append((sl, r["old"][:90], hits))
        h1, m1, src = sesudah(sl, a.after)
        T1, _ = L.cek(h1, m1, sl, salinan=not a.tanpa_salinan)
        for k, l, p, q in T1:
            sesudah_fail[(k, l)] += 1; sesudah_temuan.append((sl, src, k, l, p, q[:110]))
    print(f"POST diuji: {len(slots)}; penggantian Pemred: {tot_rep}; tertandai lint: {hit} ({100*hit/max(1,tot_rep):.0f}%)")
    print("TEMUAN lint pada naskah penulis:", dict(sorted((f"{k}/{l[0]}", v) for (k, l), v in sebelum_fail.items())))
    print("TEMUAN lint pada naskah sesudah Pemred:", dict(sorted((f"{k}/{l[0]}", v) for (k, l), v in sesudah_fail.items())))
    for sl, src, k, l, p, q in sesudah_temuan:
        print(f"  [{src}] {sl[-9:]} {l} {k}: {p} :: {q}")
    json.dump(rep_detail, open("/tmp/rep_detail.json", "w"), ensure_ascii=False)


if __name__ == "__main__":
    main()
