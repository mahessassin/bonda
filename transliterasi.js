/*!
 * Alih aksara Bonda: mesin alih aksara Latin ⇄ aksara Bonda (aksara Suwawa)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/bonda
 */
// Aksara Bonda (aksara Suwawa, aksara Suwawa-Gorontalo) berasal dari Suwawa, Bone Bolango, Gorontalo, dan dipakai
// untuk menulis bahasa Suwawa dan bahasa Gorontalo. Aksara ini alfabet: satu bunyi = satu huruf, ditulis dari kiri ke
// kanan, dan vokal ditulis sesudah konsonan seperti huruf Latin. Ada 5 huruf vokal (a i u e o) dan 15 huruf konsonan
// (b d g h j k l m n p r s t w y). Huruf c, f, v, q, x, z tidak ada: ditulis s, p, b, k, ks, s. Semua bunyi e (é, è, ê)
// ditulis dengan satu huruf e.
// Aksara ini BELUM ada di Unicode: hurufnya ditaruh di Area Penggunaan Pribadi U+E2B0–U+E2CF dan hanya tampil
// dengan font Lombongo. Angka dan tanda baca tetap Latin.
(function (root) {
  const VOKAL = ['a', 'i', 'u', 'e', 'o'];
  const KONSONAN = ['b', 'd', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'p', 'r', 's', 't', 'w', 'y'];
  const TANPA_TITIK = ['b', 'd', 'g', 'h', 'w'];
  const HURUF = {};
  VOKAL.forEach((l, i) => { HURUF[l] = String.fromCharCode(0xE2B0 + i); });
  KONSONAN.forEach((l, i) => { HURUF[l] = String.fromCharCode(0xE2B8 + i); });
  const SERAPAN = { c: 's', f: 'p', v: 'b', q: 'k', x: 'ks', z: 's' };

  const TOKEN = /\^|[a-z]|[\s\S]/gi;

  function siapkan(teks) {
    return String(teks).normalize('NFC')
      .replace(/[éèêëēĕə]/g, 'e').replace(/[ÉÈÊËĒĔƏ]/g, 'E')
      .replace(/[ôōòóö]/g, 'o').replace(/[ÔŌÒÓÖ]/g, 'O').replace(/[āàâá]/g, 'a').replace(/[ĀÀÂÁ]/g, 'A')
      .replace(/[īìîí]/g, 'i').replace(/[ĪÌÎÍ]/g, 'I').replace(/[ūùûúü]/g, 'u').replace(/[ŪÙÛÚÜ]/g, 'U')
      .replace(/[ŋ]/g, 'ng').replace(/[Ŋ]/g, 'Ng').replace(/[ñ]/g, 'ny').replace(/[Ñ]/g, 'Ny')
      .replace(/[’‘`]/g, "'");
  }
  const latinRapi = t => t.replace(/\^/g, '');

  // Memecah teks menjadi huruf: [{a: aksara, l: bacaan Latin, k: keterangan}]
  function analisis(teks, { spasi = true } = {}) {
    let t = siapkan(teks).match(TOKEN) || [];
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === '\u00a0'));
    const seg = [];
    for (const x of t) {
      const kecil = x.toLowerCase();
      if (x === '^') continue;
      if (VOKAL.includes(kecil)) seg.push({ a: HURUF[kecil], l: x, k: `huruf vokal ${kecil}` });
      else if (kecil in HURUF) seg.push({ a: HURUF[kecil], l: x, k: `huruf ${kecil}` + (TANPA_TITIK.includes(kecil) ? '' : ' (bertitik)') });
      else if (kecil in SERAPAN) {
        const ganti = SERAPAN[kecil];
        seg.push({ a: [...ganti].map(h => HURUF[h]).join(''), l: x, k: `huruf ${kecil} tidak ada, ditulis ${ganti}` });
      }
      else seg.push({ a: x, l: x, k: '' });
    }
    return seg;
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara → Latin. Awal kalimat diberi huruf kapital.
  const BALIK = {};
  for (const [l, a] of Object.entries(HURUF)) BALIK[a] = l;
  function balik(teks) {
    const out = [...String(teks).normalize('NFC')].map(c => BALIK[c] ?? c).join('');
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Bonda',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/bonda',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraBonda = { alihAksara, analisis, balik, siapkan, latinRapi, HURUF, VOKAL, KONSONAN, TANPA_TITIK, SERAPAN, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraBonda;
})(typeof window !== 'undefined' ? window : globalThis);
