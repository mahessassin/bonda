# Alih Aksara Bonda

Kode sumber situs **[aksara.terus.in/bonda](https://aksara.terus.in/bonda/)**: alat gratis untuk menulis aksara Bonda (aksara Suwawa, aksara Suwawa-Gorontalo), aksara alfabet dari Suwawa, Kabupaten Bone Bolango, Gorontalo, untuk bahasa Suwawa dan bahasa Gorontalo.

Aksara Bonda ditulis dari kiri ke kanan, satu bunyi satu huruf: 5 huruf vokal (a i u e o) dan 15 huruf konsonan (b d g h j k l m n p r s t w y). Bentuknya garis lurus bersudut seperti sandi kotak; titik di tengah membedakan dua huruf yang bentuknya sama (b/k, d/m, g/p, e/n, i/r, a/y, w/s). Huruf c, f, v, q, x, z ditulis s, p, b, k, ks, s.

Aksara Bonda **belum ada di Unicode**. Hurufnya ditaruh di Area Penggunaan Pribadi (Private Use Area) dan hanya tampil dengan font **Lombongo** buatan situs ini. Di perangkat tanpa font itu, teks yang disalin tampil sebagai kotak.

- **Alih aksara**: ubah tulisan Latin ke aksara Bonda dan sebaliknya.
- **Editor gambar**: jadikan tulisan sebagai gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Bonda, sisipkan gambar, lalu cetak atau simpan PDF.
- **Kata-kata Gorontalo**: falsafah adat, tempat, tokoh, kain, tradisi, dan makanan dari Suwawa dan Gorontalo.

## Font Lombongo

| Kode | Huruf |
|---|---|
| U+E2B0–U+E2B4 | vokal a, i, u, e, o |
| U+E2B8–U+E2C6 | konsonan b, d, g, h, j, k, l, m, n, p, r, s, t, w, y |

Bentuk hurufnya mengikuti tabel huruf vokal, huruf konsonan, dan contoh suku kata aksara Suwawa-Gorontalo di Wikimedia Commons (Fiqhi Rizky, CC BY-SA 4.0, disalin dari catatan resmi Bapak Tajabu, 1997). Fontnya dibangun oleh `_alat/buat-font.py` dengan FontForge (`fontforge -lang=py -script _alat/buat-font.py`). Rentang U+E2B0 dipilih agar tidak bertabrakan dengan font PUA lain di aksara.terus.in (Tambo Alam, Adil Talino, Lut Tawar, Nunusaku, Batang Ai, Pesagi, Pinawetengan). Nama font diambil dari Lombongo, air terjun dan pemandian air panas di Suwawa.

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraBonda.alihAksara(teks)`, `AksaraBonda.analisis(teks)`, `AksaraBonda.balik(aksara)`). `index.html` dibangun oleh `_alat/buat-bonda.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Lombongo**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
