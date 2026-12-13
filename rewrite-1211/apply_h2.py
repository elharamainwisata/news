import json,subprocess,sys,re,shutil
PLAN={
 21422:[(5,"Danantara Ingin Indonesia Punya Kehadiran di Makkah")],
 21431:[(3,"Jemaah Dianjurkan Membaca Ayat dan Zikir di Safa")],
 21441:[(6,"Waktu Isra Mikraj Diperselisihkan Para Ulama")],
 21445:[(5,"Para Ulama Berbeda Pandangan soal Puasa Rajab")],
 21447:[(6,"Kemenhaj Sarankan Jemaah Minta Rincian Biaya Lengkap")],
 22253:[(5,"Kemenhaj Siapkan Rekening Penampungan Dana Jemaah")],
 22261:[(5,"PPIU Bermasalah Akan Diblokir Sesuai Kriteria")],
 22263:[(7,"Jemaah Dianjurkan Membawa Kartu Nusuk Setiap Saat")],
 22269:[(6,"Kesehatan, Tanda Pengenal, dan Bekal Manasik Perlu Disiapkan")],
 22271:[(3,"Hadis Jabir Gambarkan Tata Cara Sa’i Nabi SAW"),(7,"Kementerian Haji Arab Saudi Jelaskan Aturan Sa’i")],
 22273:[(5,"Berhaji Tanpa Visa Haji Berisiko Deportasi dan Larangan Masuk")],
 22279:[(3,"Pekerja Dikumpulkan dari Syam hingga Bashrah")],
 22281:[(5,"Escrow Tetap Disiapkan Bersama Moratorium Izin PPIU Baru")],
}
for id,items in PLAN.items():
    raw=json.load(open(f'rewrite-1211/raw-{id}.json'))
    shutil.copy(f'rewrite-1211/raw-{id}.json',f'rewrite-1211/pre-h2-{id}.json')
    c=raw['data']['content']
    blocks=c.split('\n\n')
    for idx,t in sorted(items,reverse=True):
        assert 4<=len(t.split())<=9,t
        h=f'<!-- wp:heading -->\n<h2 class="wp-block-heading"><strong>{t}</strong></h2>\n<!-- /wp:heading -->'
        blocks.insert(idx,h)
    new='\n\n'.join(blocks)
    open(f'rewrite-1211/new-{id}.html','w').write(new)
    params=json.dumps({"id":id,"content":new},ensure_ascii=False)
    r=subprocess.run(['python3','backup/wp.py','posts.update',params],capture_output=True,text=True)
    print(id,r.returncode,r.stderr[:200],r.stdout[:80].replace('\n',' '))
