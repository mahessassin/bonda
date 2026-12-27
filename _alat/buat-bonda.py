# Bangun ~/alih-aksara-bonda/index.html dari halaman Jawa (mengikuti buat-gayo.py)
# Aksara Bonda (aksara Suwawa) belum ada di Unicode: ditulis di Area Penggunaan Pribadi U+E2B0–U+E2CF
# dan ditampilkan dengan font Lombongo.
import json, re, subprocess, html, os, math

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
LEBAR = json.load(open(os.path.join(os.path.dirname(__file__), 'lebar.json')))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def gy(*teks):
    js = 'const K=require(%s);console.log(JSON.stringify(%s.map(t=>K.alihAksara(t))))' % (json.dumps(MESIN), json.dumps(list(teks)))
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

def lebar_em(t):
    return sum(LEBAR.get('%04X' % ord(c), 600) for c in t) / 1000

(SALAM, JUDUL, TERIMA, KATA_A, VOKAL_A, POLOS_A, TITIK_A, TANYA_A, GAMBAR_A) = gy(
    'Assalamualaikum', 'Aksara Bonda', 'Terima kasih', 'Gorontalo', 'Vokal', 'Tanpa titik', 'Bertitik', 'Tanya jawab', 'Gambar')
C_SUWAWA, C_GORONTALO, C_BK, C_DM, C_CENGKE, C_EEE, C_ADATI = gy(
    'Suwawa', 'Gorontalo', 'b k', 'd m', 'cengke', 'è é e', 'Adati hula-hula\'a to Sara\'a')
KA = '\uE2BD'   # huruf k, ikon merek
LANG = 'swu'
AKSEN, AKSEN_GELAP = '#7b3f6e', '#e3a6d4'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Bonda (aksara Suwawa) dari Gorontalo secara langsung, huruf demi huruf, lengkap dengan uraian tiap huruf. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Bonda · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Bonda Online: Latin ke Aksara Bonda (Aksara Suwawa) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Bonda: Latin ⇄ aksara Bonda (aksara Suwawa)')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/bonda')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/bonda'")
s = s.replace('aksara-jawa.png', 'aksara-bonda.png')
rep('content="#efe5d6" media', 'content="#efeaee" media')
rep('content="#1e1712" media', 'content="#130f12" media')
rep('content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', 'content="Alih aksara Bonda: tulisan aksara Bonda pada kain karawo Gorontalo"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/Lombongo-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Bonda (aksara Suwawa, aksara Suwawa-Gorontalo), aksara alfabet dari Suwawa, Bone Bolango, Gorontalo, untuk bahasa Suwawa dan Gorontalo, dan sebaliknya. Aksara Bonda belum ada di Unicode, jadi ditulis di Area Penggunaan Pribadi dan ditampilkan dengan font Lombongo buatan sendiri. Bentuk hurufnya garis bersudut seperti sandi kotak, sebagian bertitik. Ada 5 huruf vokal, 15 huruf konsonan, uraian tiap huruf, editor gambar, serta kata-kata budaya Gorontalo. Tampilannya berwarna ungu, dengan kain karawo bertulis aksara Bonda yang bergoyang mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Bonda';src:url('fonts/Lombongo-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:125%;unicode-range:U+E2B0-E2CF}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Bonda'")
s = s.replace('"Aksara Jawa"', '"Aksara Bonda"')

# Palet: ungu kain karawo, hijau perbukitan Bone Bolango
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#efeaee,#130f12);--g1:light-dark(#9fb79a,#34503a);--g2:light-dark(#b7cab1,#2a4230);--g3:light-dark(#cddbc8,#213426);--g4:light-dark(#e0e7da,#1a271d);\n'
       f' --aksen:light-dark({AKSEN},{AKSEN_GELAP});\n'
       ' --lempeng-garis:light-dark(#3a1d34,#7a5a70);--lempeng-isi:light-dark(#4a2241,#1f0f1b);--kilau:light-dark(#ffffff,#f7ecd2);--bulan:light-dark(#f7f4f6,#1c1519);--aksen-ink:light-dark(#ffffff,#1d0b18);\n'
       ' --kayu:light-dark(#7a4f2a,#8a6038);--kain-tinta:#f8ecf4;\n'
       ' --bg:light-dark(#f7f5f6,#0f0c0e);--card:light-dark(#ffffff,#1a1418);--ink:light-dark(#1f1a1d,#f0e8ec);\n'
       ' --soft:light-dark(#655b61,#b3a6ad);--line:light-dark(#e6dfe3,#332830);--hover:light-dark(#f3ecf0,#231a20);\n'
       ' --aks:light-dark(#1f1a1d,#f5edf1);')
for a, b in [('#3a2717', '#1f1a1d'), ('%233a2717', '%231f1a1d'), ('#8b5a2b', AKSEN), ('#e0b787', AKSEN_GELAP),
             ('#6e4520', '#3a1d34'), ('#f8f1e6', '#f6f1f4')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "jagung: ['#f1e4c0', '#d9b862']")
rep("sogan: ['#5a3518', '#26140a']", "karawo: ['#4a2241', '#1f0f1b']")
s = s.replace(f"['{AKSEN}', 'soga']", f"['{AKSEN}', 'ungu karawo']").replace("['#1f1a1d', 'cokelat sogan']", "['#1f1a1d', 'hitam']")

# ---------------- Hero: kain karawo bertulis aksara Bonda ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 46px}\n'
    '.lempeng-svg text{font-family:\'Aksara Bonda\',sans-serif;fill:var(--kain-tinta)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:52px;right:-18px;height:200px;width:auto;max-width:none}')

# Tulisan di kain, dari atas ke bawah. Ukuran huruf dihitung dari lebar glif agar pas di dalam kain.
TEKS_KAIN = ["Adati hula-hula'a", "to Sara'a,", "Sara'a hula-hula'a", "to Kuru'ani", 'Mahesa Muhammad Elba', 'Allah subhanahu wa taala']
BARIS = gy(*TEKS_KAIN)
KAIN_Y = [232, 284, 336, 388, 440, 492]
X0, X1, Y0, Y1 = 140, 384, 96, 650
KAIN = f'M{X0},{Y0} L{X1},{Y0} L{X1},{Y1} L{X0},{Y1} Z'
LEBAR_TEKS = 206 * 125 / 125   # font memakai size-adjust 125%
MERAH, KUNING, HIJAU, PUTIH = '#e0598f', '#f0c64a', '#6cb38a', '#f8ecf4'
tulisan = ''.join(
    f'<text x="262" y="{y+8}" text-anchor="middle" font-size="{min(28, LEBAR_TEKS / lebar_em(BARIS[k])):.1f}">{BARIS[k]}</text>'
    for k, y in enumerate(KAIN_Y))
def kisi(y, ukuran, warna, lebar=1.6):
    """Deretan belah ketupat bersambung selebar kain, seperti kisi sulaman karawo."""
    d = ''
    n = 10; w = (X1 - X0 - 20) / n
    for i in range(n):
        x = X0 + 10 + i * w
        d += f'M{x:.1f},{y} L{x + w / 2:.1f},{y - ukuran} L{x + w:.1f},{y} L{x + w / 2:.1f},{y + ukuran} Z '
    return f'<path d="{d}" fill="none" stroke="{warna}" stroke-width="{lebar}" stroke-linejoin="round"/>'
def garis(y, warna, lebar=2.2):
    return f'<path d="M{X0 + 8},{y} L{X1 - 8},{y}" stroke="{warna}" stroke-width="{lebar}"/>'
def bunga(cx, cy, r, warna):
    """Bunga karawo: empat kelopak dan titik di tengah."""
    out = ''.join(f'<ellipse cx="{cx + dx * r * .62:.1f}" cy="{cy + dy * r * .62:.1f}" rx="{r * (.36 if dx else .26):.1f}" ry="{r * (.26 if dx else .36):.1f}" fill="none" stroke="{warna}" stroke-width="1.6"/>'
                  for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)])
    return out + f'<circle cx="{cx}" cy="{cy}" r="{r * .18:.1f}" fill="{warna}"/>'
pita_atas = (garis(Y0 + 14, MERAH) + kisi(Y0 + 34, 12, KUNING) + kisi(Y0 + 34, 5, HIJAU, 1.2)
             + garis(Y0 + 54, PUTIH, 1.4) + garis(Y0 + 62, MERAH))
pita_bawah = (garis(Y1 - 62, MERAH) + garis(Y1 - 54, PUTIH, 1.4) + kisi(Y1 - 34, 12, KUNING)
              + kisi(Y1 - 34, 5, HIJAU, 1.2) + garis(Y1 - 14, MERAH))
awan = bunga(262, Y0 + 100, 14, PUTIH) + bunga(222, Y0 + 100, 8, KUNING) + bunga(302, Y0 + 100, 8, KUNING) + \
       bunga(262, Y1 - 100, 14, PUTIH) + bunga(222, Y1 - 100, 8, KUNING) + bunga(302, Y1 - 100, 8, KUNING)
rumbai = ''.join(f'<path d="M{x},{Y1} L{x},{Y1 + 26}" stroke="{MERAH if i % 2 else KUNING}" stroke-width="3" stroke-linecap="round"/>'
                 for i, x in enumerate(range(X0 + 6, X1 - 2, 12)))
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".35"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <clipPath id="atap-klip"><path d="{KAIN}"/></clipPath>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="360" r="236" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <!-- Air Lombongo: riak air di kaki kain -->
      <path d="M-40,700 C40,690 90,712 160,700 S280,688 340,700 S460,712 560,700"/>
      <path d="M20,730 C90,722 140,740 210,730 S330,720 400,730 S500,740 580,730"/>
      <path d="M-40,180 C40,166 90,192 160,180 S280,166 340,180"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Kain karawo Gorontalo tergantung pada sebatang kayu. Tulisannya dalam aksara Bonda:
           "Adati hula-hula'a to Sara'a, Sara'a hula-hula'a to Kuru'ani" (adat bersendi syarak, syarak bersendi
           Kitabullah), nama pembuat "Mahesa Muhammad Elba", dan nama Allah Subhanahu wa Ta'ala. -->
      <g id="lempeng" role="presentation">
        <path d="M262,46 L170,90 M262,46 L354,90" stroke="var(--kayu)" stroke-width="3" fill="none" stroke-linecap="round"/>
        <circle cx="262" cy="44" r="6" fill="none" stroke="var(--kayu)" stroke-width="3"/>
        {rumbai}
        <path d="{KAIN}" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2"/>
        {pita_atas}{pita_bawah}{awan}
        <path d="M{X0 + 8},{Y0 + 70} L{X0 + 8},{Y1 - 70} M{X1 - 8},{Y0 + 70} L{X1 - 8},{Y1 - 70}" stroke="{KUNING}" stroke-width="1.4" stroke-dasharray="6 5" opacity=".8"/>
        <g clip-path="url(#atap-klip)">{tulisan}
          <rect x="{X0 - 10}" y="{Y0 - 10}" width="{X1 - X0 + 20}" height="{Y1 - Y0 + 20}" fill="url(#kilau)" opacity=".9"/>
        </g>
        <path d="M{X0 - 22},{Y0 - 4} L{X1 + 22},{Y0 - 4}" stroke="var(--kayu)" stroke-width="11" stroke-linecap="round"/>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: kain karawo berayun dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik kain: kilau menyapu dari atas ke bawah")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * -3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 680;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Aksara Bonda';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../malesung/" title="Alih aksara Malesung">Aksara Malesung</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Bonda</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#kata-gorontalo">Kata Gorontalo</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SALAM}</span> Assalamualaikum</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Bonda</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#kata-gorontalo">Kata Gorontalo</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../malesung/">Aksara Malesung</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Aksara Bonda atau aksara Suwawa, dari Suwawa di Gorontalo. Ketik dalam huruf Latin, aksara Bonda langsung muncul, huruf demi huruf. <a href="#belum-unicode">Belum ada di Unicode</a>, jadi tulisannya hanya tampil dengan font Lombongo buatan situs ini.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const K=require(%s);console.log(JSON.stringify(K.analisis("Aksara Bonda").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Bonda di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Adati hula-hula'a to Sara'a,
Sara'a hula-hula'a to Kuru'ani.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Kata acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Bonda yang disalin dari situs ini. Awal kalimat otomatis diberi huruf kapital.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Aksara Bonda adalah alfabet: satu bunyi, satu huruf, dan vokal ditulis sesudah konsonan seperti huruf Latin. '
       f'Bentuknya garis bersudut seperti sandi kotak; titik di tengah membedakan pasangan huruf, misalnya <b>b</b> dan <b>k</b> → <span class="aks">{C_BK}</span>. '
       f'Semua bunyi e (è, é, e) ditulis dengan satu huruf e. Huruf c, f, v, q, x, z tidak ada dan ditulis s, p, b, k, ks, s: <b>cengke</b> → <span class="aks">{C_CENGKE}</span>. '
       f'Angka dan tanda baca tetap.</p>')
rep('<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Bonda</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata">', '<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata" style="display:none">')
rep('<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris">', '<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris" style="display:none">')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Bonda di aplikasi lain?</b> Aksara Bonda belum ada di Unicode, jadi teks yang disalin hanya tampil bila font Lombongo terpasang; tanpa font itu tampil kotak-kotak. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/Lombongo-Regular.ttf" download>Unduh font Lombongo</a>')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Bonda',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')
s = s.replace('Sorot atau sentuh suku kata untuk melihat cara membacanya.', 'Sorot atau sentuh huruf untuk melihat cara membacanya.')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, HURUF, VOKAL, KONSONAN, TANPA_TITIK } = window.AksaraBonda;")
s = s.replace("'aksj-'", "'aksbnd-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Bonda')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Bonda';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Bonda' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'swu' : 'swu-Latn';\n    latin.lang = a === 'maju' ? 'swu-Latn' : 'swu';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Suwawa', 'Bone Bolango', 'Gorontalo', 'Lombongo', 'Pinogu', 'Karawo', 'Tumbilotohe', 'Binte biluhuta', 'Polopalo', 'Nani Wartabone'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(true);")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  $('g-wyanjana').innerHTML = VOKAL.map(l => tile(HURUF[l], l, '')).join('');
  $('g-ngimbang').innerHTML = TANPA_TITIK.map(l => tile(HURUF[l], l, '')).join('');
  $('g-sandhangan').innerHTML = KONSONAN.filter(l => !TANPA_TITIK.includes(l)).map(l => tile(HURUF[l], l, '')).join('');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Teks tampil sebagai aksara Bonda hanya bila font Lombongo terpasang, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Kata-kata Gorontalo (pengganti paribasan) ----------------
KATA_DATA = [
    {'l': "Adati hula-hula'a to Sara'a, Sara'a hula-hula'a to Kuru'ani",
     'a': 'Falsafah adat Gorontalo: adat bersendi syarak, syarak bersendi Kitabullah. Adat dijalankan dengan berpegang pada agama, dan agama berpegang pada Al-Qur\'an.',
     's': 'Falsafah adat'},
    {'l': 'Lombongo', 'a': 'Pemandian air panas dan air terjun di Suwawa, Bone Bolango, di tepi Taman Nasional Bogani Nani Wartabone. Font aksara Bonda di situs ini dinamai dari tempat ini.',
     's': 'Air terjun'},
    {'l': 'Nani Wartabone', 'a': 'Pahlawan nasional kelahiran Suwawa. Pada 23 Januari 1942 ia memimpin rakyat Gorontalo mengambil alih kekuasaan dari pemerintah Belanda, peristiwa yang diperingati sebagai Hari Patriotik.',
     's': 'Pahlawan'},
    {'l': 'Karawo', 'a': 'Sulaman khas Gorontalo: benang kain dicabut sebagian hingga membentuk kisi-kisi, lalu kisi itu disulam menjadi motif bunga dan geometris.',
     's': 'Kain dan sulaman'},
    {'l': 'Tumbilotohe', 'a': 'Tradisi memasang lampu minyak (tohe) di halaman, jalan, dan sawah pada tiga malam terakhir bulan Ramadan di seluruh Gorontalo.',
     's': 'Tradisi'},
    {'l': 'Binte biluhuta', 'a': 'Sup jagung khas Gorontalo dengan ikan atau udang, kelapa parut, cabai, dan daun kemangi. Binte berarti jagung.',
     's': 'Makanan'},
]
for k in KATA_DATA:
    k['x'] = gy(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="gor-Latn">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(KATA_DATA))
KATA_HTML = f'''<section class="kt" id="kata-gorontalo"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{KATA_A}</span> Hulontalo</p>
    <h2>Kata-kata Gorontalo</h2>
    <p class="isi">Falsafah adat, tempat, tokoh, kain, tradisi, dan makanan dari Suwawa dan Gorontalo, ditulis dalam aksara Bonda. Klik <b>Tulis di alat</b> untuk melihat uraian tiap hurufnya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', KATA_HTML)

KATA_CSS = '''
/* Kata-kata Gorontalo */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.6;color:var(--aks);margin:0;overflow-wrap:anywhere}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', KATA_CSS + '\n/* Arah & uraian */')

KATA_JS = '''<script>
{
  // Kata-kata Gorontalo: tulis ke alat atau jadikan gambar
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: true }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kata acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in KATA_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', KATA_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf aksara Bonda</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Bentuk huruf mengikuti tabel huruf vokal dan konsonan aksara Suwawa-Gorontalo yang disalin dari catatan Bapak Tajabu (1997). Kodenya di Area Penggunaan Pribadi Unicode, karena aksara Bonda belum ada di Unicode.</p>
  </div>
  <h3>Huruf vokal <span class="aks" aria-hidden="true">{VOKAL_A}</span><small>5 vokal; semua bunyi e ditulis dengan satu huruf</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Konsonan tanpa titik <span class="aks" aria-hidden="true">{POLOS_A}</span><small>b, d, g, h, w</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Konsonan bertitik <span class="aks" aria-hidden="true">{TITIK_A}</span><small>10 konsonan; c, f, v, q, x, z ditulis s, p, b, k, ks, s</small></h3>
  <div class="grid" id="g-sandhangan"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: tabel huruf vokal, huruf konsonan, dan contoh suku kata aksara Suwawa-Gorontalo oleh Fiqhi Rizky di Wikimedia Commons, disalin dari catatan resmi Bapak Tajabu, 1997 '
               '(<a href="https://commons.wikimedia.org/wiki/File:Huruf_Vokal_Aksara_Suwawa-Gorontalo.png">vokal</a>, '
               '<a href="https://commons.wikimedia.org/wiki/File:Huruf_Konsonan_Aksara_Suwawa-Gorontalo.png">konsonan</a>, '
               '<a href="https://commons.wikimedia.org/wiki/File:Contoh_Suku_Kata_Aksara_Suwawa-Gorontalo.png">suku kata</a>, CC BY-SA 4.0); '
               '<a href="https://id.wikipedia.org/wiki/Aksara_Bonda">Wikipedia: Aksara Bonda</a>; '
               '<a href="https://labbineka.kemdikbud.go.id/laman/aksara">Labbineka Kemendikbud, Data Aksara Daerah</a>.')
FAQ = [
    ('Apa itu aksara Bonda?',
     'Aksara Bonda, disebut juga aksara Suwawa atau aksara Suwawa-Gorontalo, adalah aksara dari Suwawa di Kabupaten Bone Bolango, Gorontalo. Aksara ini dipakai orang Suwawa untuk menulis bahasa Suwawa (bahasa Bonda) dan bahasa Gorontalo. Sekarang aksara ini sudah jarang dipakai dan hanya dikenal sebagian masyarakat Suwawa pedalaman. Aksara Bonda adalah alfabet: setiap bunyi ditulis dengan satu huruf, dari kiri ke kanan, dan vokal ditulis sesudah konsonan seperti huruf Latin.',
     'Aksara Bonda, disebut juga <b>aksara Suwawa</b> atau aksara Suwawa-Gorontalo, adalah aksara dari Suwawa di Kabupaten Bone Bolango, Gorontalo. Aksara ini dipakai orang Suwawa untuk menulis bahasa Suwawa (bahasa Bonda) dan bahasa Gorontalo. Sekarang aksara ini sudah jarang dipakai dan hanya dikenal sebagian masyarakat Suwawa pedalaman. Aksara Bonda adalah <b>alfabet</b>: setiap bunyi ditulis dengan satu huruf, dari kiri ke kanan, dan vokal ditulis sesudah konsonan seperti huruf Latin.'),
    ('Kenapa teks yang disalin tampil kotak-kotak?',
     'Aksara Bonda belum ada di Unicode, standar huruf komputer. Hurufnya ditaruh di Area Penggunaan Pribadi (Private Use Area) U+E2B0–U+E2CF dan hanya tampil dengan font Lombongo buatan situs ini. Di perangkat lain teksnya tampil sebagai kotak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor gambar. Fontnya bisa diunduh gratis dengan lisensi SIL Open Font License 1.1.',
     'Aksara Bonda belum ada di <b>Unicode</b>, standar huruf komputer. Hurufnya ditaruh di Area Penggunaan Pribadi (<i>Private Use Area</i>) U+E2B0–U+E2CF dan hanya tampil dengan font <b>Lombongo</b> buatan situs ini. Di perangkat lain teksnya tampil sebagai kotak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>. Fontnya bisa <a href="fonts/Lombongo-Regular.ttf" download>diunduh gratis</a> dengan lisensi SIL Open Font License 1.1.'),
    ('Apakah aksara Bonda aksara kuno?',
     'Belum bisa dipastikan. Usianya tidak diketahui, dan Labbineka Kemendikbud mencatat bahwa belum ada naskah atau catatan lama yang memakai aksara ini, sehingga belum bisa disebut aksara asli daerah. Tabel hurufnya yang beredar sekarang disalin dari catatan Bapak Tajabu tahun 1997. Situs ini menyajikan aksara Bonda seperti dalam tabel itu, tanpa mengambil sikap soal usianya.',
     'Belum bisa dipastikan. Usianya tidak diketahui, dan <a href="https://labbineka.kemdikbud.go.id/laman/aksara">Labbineka Kemendikbud</a> mencatat bahwa belum ada naskah atau catatan lama yang memakai aksara ini, sehingga belum bisa disebut aksara asli daerah. Tabel hurufnya yang beredar sekarang disalin dari catatan Bapak Tajabu tahun 1997. Situs ini menyajikan aksara Bonda seperti dalam tabel itu, tanpa mengambil sikap soal usianya.'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Bonda?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Aksara Bonda langsung muncul di sebelahnya. Sorot atau sentuh huruf untuk melihat uraiannya. Semua bunyi e (è, é, e) ditulis dengan satu huruf. Untuk arah sebaliknya, pilih Aksara → Latin.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Aksara Bonda langsung muncul di sebelahnya: <i>Suwawa</i> {A_(C_SUWAWA)}. Sorot atau sentuh huruf untuk melihat uraiannya. Semua bunyi e (è, é, e) ditulis dengan satu huruf {A_(C_EEE)}. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Apa yang khas dari huruf Bonda?',
     'Hurufnya hanya garis lurus bersudut, mirip sandi kotak: siku, kotak terbuka, kotak tertutup, dan sudut lancip. Labbineka menyebut polanya mirip huruf Braille. Titik di tengah membedakan pasangan huruf yang bentuknya sama: b dan k, d dan m, g dan p, e dan n, i dan r, a dan y, w dan s. Huruf c, f, v, q, x, z tidak ada di tabel; di situs ini ditulis s, p, b, k, ks, dan s.',
     f'Hurufnya hanya garis lurus bersudut, mirip sandi kotak: siku, kotak terbuka, kotak tertutup, dan sudut lancip. Labbineka menyebut polanya mirip huruf Braille. <b>Titik di tengah</b> membedakan pasangan huruf yang bentuknya sama: b dan k {A_(C_BK)}, d dan m {A_(C_DM)}, g dan p, e dan n, i dan r, a dan y, w dan s: <i>Gorontalo</i> {A_(C_GORONTALO)}. Huruf c, f, v, q, x, z tidak ada di tabel; di situs ini ditulis s, p, b, k, ks, dan s: <i>cengke</i> {A_(C_CENGKE)}.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Font Lombongo digambar oleh Mahesa Muhammad Elba dengan garis lurus bersudut, mengikuti tabel huruf vokal, huruf konsonan, dan contoh suku kata aksara Suwawa-Gorontalo yang diunggah Fiqhi Rizky ke Wikimedia Commons, disalin dari catatan resmi Bapak Tajabu tahun 1997. Pada tabel contoh suku kata, ji tertulis sama dengan ju; di sini ji ditulis j lalu i, sesuai tabel huruf. Nama font diambil dari Lombongo, air terjun dan pemandian air panas di Suwawa. Font ini berlisensi SIL Open Font License 1.1.',
     'Font <b>Lombongo</b> digambar oleh Mahesa Muhammad Elba dengan garis lurus bersudut, mengikuti tabel huruf vokal, huruf konsonan, dan contoh suku kata aksara Suwawa-Gorontalo yang diunggah Fiqhi Rizky ke Wikimedia Commons, disalin dari catatan resmi Bapak Tajabu tahun 1997. Pada tabel contoh suku kata, <i>ji</i> tertulis sama dengan <i>ju</i>; di sini <i>ji</i> ditulis j lalu i, sesuai tabel huruf. Nama font diambil dari Lombongo, air terjun dan pemandian air panas di Suwawa. Font ini berlisensi SIL Open Font License 1.1.<br><small>' + SUMBER_HTML + '</small>'),
    ('Apakah aksara Bonda punya angka dan tanda baca?',
     'Tabel aksara Bonda yang kami temukan tidak memuat angka maupun tanda baca. Di situs ini angka dan tanda baca Latin dibiarkan apa adanya.',
     'Tabel aksara Bonda yang kami temukan tidak memuat angka maupun tanda baca. Di situs ini angka dan tanda baca Latin dibiarkan apa adanya.'),
    ('Apakah alih aksara Bonda ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
AKSARA_LAIN = [('sunda', 'Sunda'), ('jawa', 'Jawa'), ('kawi', 'Kawi'), ('bali', 'Bali'), ('batak', 'Batak'), ('rejang', 'Rejang'), ('lontara', 'Lontara'),
               ('burung', 'Burung'), ('jawi', 'Jawi'), ('minang', 'Minangkabau'), ('pallawa', 'Pallawa'), ('incung', 'Incung'), ('bima', 'Bima'),
               ('kanayatn', 'Kanayatn'), ('bilang', 'Bilang-bilang'), ('sumbawa', 'Sumbawa'), ('sunda-kuno', 'Sunda Kuno'), ('lota', 'Lota'),
               ('gayo', 'Gayo'), ('alifuru', 'Alifuru'), ('iban', 'Iban'), ('lampung', 'Lampung'), ('malesung', 'Malesung')]
FONT_LAIN = 'Sunda Pasangan, Tambo Alam, Yupa, Tanjung Tanah, Sangaji Kai, Adil Talino, Elong Maliung, Lawas, Pakuan, Kelimutu, Lut Tawar, Nunusaku, Batang Ai, Pesagi, Pinawetengan, dan Lombongo'
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Bonda ini?'
PEMBUAT_TEKS = ('Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara ' + ', '.join(n for _, n in AKSARA_LAIN[:-1]) + ', dan ' + AKSARA_LAIN[-1][1] + ', '
                'serta font ' + FONT_LAIN + '.')

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1, 2) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara ' + ', '.join(f'<a href="../{k}/">{n}</a>' for k, n in AKSARA_LAIN[:-1]) + f', dan <a href="../{AKSARA_LAIN[-1][0]}/">{AKSARA_LAIN[-1][1]}</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Bonda</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/bonda/'; node['image'] = 'https://aksara.terus.in/bonda/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/bonda/#aplikasi'; node['name'] = 'Alih Aksara Bonda'
        node['url'] = 'https://aksara.terus.in/bonda/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/bonda/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Bonda (aksara Suwawa)', 'Alih aksara Bonda ke Latin', 'Lima huruf vokal dan lima belas huruf konsonan',
                               'Uraian tiap huruf', 'Editor gambar aksara Bonda', 'Kata-kata budaya Gorontalo', 'Font Lombongo']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/bonda/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Bonda di halaman ini ditampilkan dengan font <a href="fonts/Lombongo-Regular.ttf" download>Lombongo</a> (SIL Open Font License 1.1) di Area Penggunaan Pribadi Unicode.\n    Ingin menulis aksara lain? Buka alih aksara <a href="../malesung/">Malesung</a>, <a href="../lontara/">Lontara</a>, <a href="../bilang/">Bilang-bilang</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Lombongo © 2026 Mahesa Muhammad Elba, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Bonda%20(aksara%20Suwawa)')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fbonda%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraBonda')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Aksara Bonda belum ada di Unicode, jadi teks yang disalin ke WhatsApp atau Instagram tampil kotak-kotak. Agar tetap berbentuk aksara Bonda,')
rep('Agar tetap berbentuk aksara Bonda, Jadikan gambar saja:', 'Agar tetap berbentuk aksara Bonda, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraBonda.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Suwawa', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Lombongo',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Tumbilotohe', jenis: 'dua', ukuran: 80, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = '" + ''.join('\\u%04X' % c for c in list(range(0xE2B0, 0xE2B5)) + list(range(0xE2B8, 0xE2C7))) + "';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Bonda di aksara.terus.in/bonda';")
rep("document.fonts.load('400 100px \"Aksara Bonda\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Bonda\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Bonda\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Bonda\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Bonda').replace('alih aksara Jawa ini', 'alih aksara Bonda ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/bonda')
s = s.replace('aksara Jawa', 'aksara Bonda').replace('Aksara Jawa', 'Aksara Bonda')
s = s.replace('aksara <a href="../jawa/">Bonda</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor (tulisan selalu berspasi, jadi aturan suku kata tidak terpakai)
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /\\uE2CF/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian kata Gorontalo */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'bonda', '#1f1a1d')
rep('.lead{', '.lead a{color:var(--aksen)}\n#tik-e,#tik-e-hp{display:none!important}\n.lead{')
SISA = r'AksaraGayo|LutTawar|aksara\.terus\.in/gayo|Rasi Gayo|E140-E15F|kerawang|Kerawang'
assert not re.search(SISA, s), ('sisa Gayo', re.findall('.{40}(?:' + SISA + ').{20}', s)[:5])
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
