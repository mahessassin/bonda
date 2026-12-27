# Bangun ~/alih-aksara-bonda/dokumen/index.html dari halaman Dokumen Kawi
# Aksara Bonda (aksara Suwawa) ditulis di Area Penggunaan Pribadi U+E2B0–U+E2CF dan ditampilkan dengan font Lombongo
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js|fitur\.js))\?v=[0-9a-f]+', r'\1', s)
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Aksara Bonda: Tulis dalam Latin, Jadi Aksara Bonda, Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam aksara Bonda (aksara Suwawa) dari Gorontalo langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis huruf demi huruf. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#efeaee" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#130f12" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/Lombongo-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Bonda';src:url('../fonts/Lombongo-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:125%;unicode-range:U+E2B0-E2CF}")
# Palet ungu karawo dari halaman alih aksara Bonda
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#efeaee,#130f12);--g1:light-dark(#9fb79a,#34503a);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#7b3f6e,#e3a6d4);--aksen-ink:light-dark(#ffffff,#1d0b18);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#f7f5f6,#0f0c0e);--card:light-dark(#ffffff,#1a1418);--ink:light-dark(#1f1a1d,#f0e8ec);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#655b61,#b3a6ad);--line:light-dark(#e6dfe3,#332830);--hover:light-dark(#f3ecf0,#231a20);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#1f1a1d,#f5edf1);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#ebe5e9,#090608);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#1f1a1d').replace('#c98a66', '#b77aa8').replace('#d9bba8', '#dcc0d4').replace('#f6ede6', '#f3ecf0').replace('#55443a', '#584452')
# Glif Lombongo pendek: baris kertas bisa lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">\uE2BD</span><h1>Dokumen aksara Bonda</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Kata disambung tanpa spasi"')
rep('<div class="seg seg-mati" role="group" aria-label="Spasi antarkata">', '<div class="seg seg-mati" role="group" aria-label="Spasi antarkata" style="display:none">')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan tanda" hidden></div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat">Satu huruf Latin menjadi satu huruf Bonda; semua bunyi e ditulis dengan satu huruf. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Karawo Gorontalo"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam aksara Bonda di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Aksara Bonda adalah alfabet: satu huruf Latin menjadi satu huruf Bonda, dan vokal ditulis sesudah konsonan: <i>Suwawa</i> → <span class="aks" data-aks="Suwawa"></span>.</li>
      <li>Semua bunyi e (è, é, e) ditulis dengan satu huruf: <span class="aks" data-aks="è é e"></span>. Titik di tengah membedakan dua huruf yang bentuknya sama, misalnya b dan k: <span class="aks" data-aks="b k"></span>.</li>
      <li>Huruf c, f, v, q, x, z ditulis s, p, b, k, ks, s. Angka dan tanda baca tetap.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dengan kode Area Penggunaan Pribadi, karena aksara Bonda belum ada di Unicode. Di Word, pasang font <a href="../fonts/Lombongo-Regular.ttf" download>Lombongo</a> agar tampil sebagai aksara Bonda; dengan font lain, teksnya tampil sebagai kotak. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka biasa, misalnya 1, 2.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraBonda;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // di antara huruf Bonda (Area Penggunaan Pribadi)
  const putus = t => t.replace(/(?<=[^\\s])(?=\\p{Co})/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Lombongo' },
      { id: idBaru(), jenis: 'paragraf', teks: "Adati hula-hula'a to Sara'a, Sara'a hula-hula'a to Kuru'ani." },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Bonda. Tulis dengan huruf Latin, aksaranya langsung muncul huruf demi huruf.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin. Di Word, pakai font Lombongo agar tampil sebagai aksara Bonda.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraBonda;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks); el.lang = 'swu';")

rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi });")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Bonda'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'beraksara Bonda').replace('angka Kawi', 'angka biasa')
s = s.replace('Alih aksara Kawi', 'Alih aksara Bonda').replace('aksara Kawi', 'aksara Bonda').replace('Aksara Kawi', 'Aksara Bonda')
s = s.replace('/kawi/', '/bonda/').replace('aksara-kawi', 'aksara-bonda').replace('dokumen-kawi', 'dokumen-bonda')
s = s.replace('kaw-Kawi', 'swu').replace('kaw-Latn', 'swu-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "swu", "gor"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
import versi
versi.pasang()
