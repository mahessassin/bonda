# Membuat font "Lombongo" untuk aksara Bonda (aksara Suwawa, aksara Suwawa-Gorontalo) dari Suwawa, Bone Bolango, Gorontalo.
# Aksara ini belum ada di Unicode. Huruf disimpan di Private Use Area U+E2B0–U+E2CF (tidak bertabrakan dengan
# Tambo Alam U+E000, Adil Talino U+E100, Lut Tawar U+E140, Nunusaku U+E180, Batang Ai U+E1C0, Pesagi U+E200,
# dan Pinawetengan U+E240). Bentuknya digambar ulang dari tabel huruf vokal dan konsonan di Wikimedia Commons
# (Fiqhi Rizky, CC BY-SA 4.0, disalin dari catatan resmi Bapak Tajabu, 1997).
# Aksara Bonda adalah alfabet: 5 huruf vokal dan 15 huruf konsonan, bentuknya garis-garis bersudut seperti sandi
# kotak: sudut, kotak terbuka, kotak tertutup, dan siku, sebagian dengan titik di tengah.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, json

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 54
SISI = 70
f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'Lombongo-Regular', 'Lombongo', 'Lombongo Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '1.0'
f.em = 1000
f.ascent, f.descent = 900, 300
f.os2_winascent, f.os2_windescent = 960, 320
f.hhea_ascent, f.hhea_descent = 960, -320
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 900, -300, 0

# Kotak dasar
L, R, B, T = 60, 420, 0, 400
TX, TY = (L + R) / 2, (B + T) / 2           # titik tengah
SUDUT = {
    'kiri-atas':   [(R, T), (L, T), (L, B)],          # ┌
    'kanan-bawah': [(R, T), (R, B), (L, B)],          # ┘
    'kanan-atas':  [(L, T), (R, T), (R, B)],          # ┐
    'kiri-bawah':  [(L, T), (L, B), (R, B)],          # └
    'buka-kanan':  [(R, T), (L, T), (L, B), (R, B)],  # ⊏
    'buka-kiri':   [(L, T), (R, T), (R, B), (L, B)],  # ⊐
    'buka-atas':   [(L, T), (L, B), (R, B), (R, T)],  # ⊔
    'buka-bawah':  [(L, B), (L, T), (R, T), (R, B)],  # ⊓
    'kotak':       [(L, B), (L, T), (R, T), (R, B), (L, B)],  # □
    'kurang':      [(R, T), (L, TY), (R, B)],         # <
    'lebih':       [(L, T), (R, TY), (L, B)],         # >
    'atap':        [(L - 10, 70), (TX, T), (R + 10, 70)],   # ^
    'cawan':       [(L - 10, T), (TX, 70), (R + 10, T)],    # v
}
HURUF = {
    # nama: (kode, bentuk, titik (x, y) atau None)
    'a': (0xE2B0, 'kanan-bawah', None),
    'i': (0xE2B1, 'kiri-atas', None),
    'u': (0xE2B2, 'kurang', None),
    'e': (0xE2B3, 'kotak', None),
    'o': (0xE2B4, 'buka-kanan', None),
    'b': (0xE2B8, 'buka-atas', None),
    'd': (0xE2B9, 'buka-kiri', None),
    'g': (0xE2BA, 'kanan-atas', None),
    'h': (0xE2BB, 'buka-bawah', None),
    'j': (0xE2BC, 'atap', (TX, 165)),
    'k': (0xE2BD, 'buka-atas', (TX, TY)),
    'l': (0xE2BE, 'kiri-bawah', (TX, TY)),
    'm': (0xE2BF, 'buka-kiri', (TX, TY)),
    'n': (0xE2C0, 'kotak', (TX, TY)),
    'p': (0xE2C1, 'kanan-atas', (TX, TY)),
    'r': (0xE2C2, 'kiri-atas', (TX, TY)),
    's': (0xE2C3, 'lebih', (190, TY)),
    't': (0xE2C4, 'cawan', (TX, 300)),
    'w': (0xE2C5, 'lebih', None),
    'y': (0xE2C6, 'kanan-bawah', (TX, TY)),
}


def gambar(g, titik_titik):
    pen = g.glyphPen()
    tutup = titik_titik[0] == titik_titik[-1]
    pts = titik_titik[:-1] if tutup else titik_titik
    pen.moveTo(pts[0])
    for p in pts[1:]:
        pen.lineTo(p)
    if tutup: pen.closePath()
    else: pen.endPath()
    pen = None
    g.stroke('circular', TEBAL, 'butt', 'miter')
    g.removeOverlap()


def titik(g, x, y, r=46):
    pen = g.glyphPen(replace=False); k = r * 0.5523
    pen.moveTo((x, y + r)); pen.curveTo((x + k, y + r), (x + r, y + k), (x + r, y)); pen.curveTo((x + r, y - k), (x + k, y - r), (x, y - r))
    pen.curveTo((x - k, y - r), (x - r, y - k), (x - r, y)); pen.curveTo((x - r, y + k), (x - k, y + r), (x, y + r)); pen.closePath()
    pen = None


for nama, (kode, bentuk, tt) in HURUF.items():
    g = f.createChar(kode, 'bnd.' + nama)
    gambar(g, SUDUT[bentuk])
    if tt:
        titik(g, *tt); g.removeOverlap()
    g.left_side_bearing = SISI; g.right_side_bearing = SISI
    g.correctDirection()

sp = f.createChar(0x20, 'space'); sp.width = 320
nb = f.createChar(0xA0, 'nbspace'); nb.width = 320

json.dump({'%04X' % g.unicode: g.width for g in f.glyphs() if g.unicode > 0}, open(os.path.join(AKAR, '_alat', 'lebar.json'), 'w'))
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
f.generate(os.path.join(AKAR, 'fonts', 'Lombongo-Regular.ttf'))
f.generate(os.path.join(AKAR, 'fonts', 'Lombongo-Regular.woff2'))
print('selesai', len([g for g in f.glyphs() if g.isWorthOutputting()]), 'glif')
