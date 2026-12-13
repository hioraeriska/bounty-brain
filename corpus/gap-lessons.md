# Sanitized corpus: gap-lessons.md

Source material with credentials, local paths, addresses, and identifiers removed.

---
name: makefun-gap-lessons
description: >
  Make.fun Gap Lessons — 6 Kelas Kekurangan dari analisis 61 submit 1–2 Des 2026 (0 paid top, $0). Aturan permanen untuk SEMUA kerja make.fun: parent, builder, dan watch. Do NOT use for tasks outside this skill's purpose.
---
# Make.fun Gap Lessons — 6 Kelas Kekurangan + Checklist Wajib

Aturan permanen untuk SEMUA kerjaan make.fun, dari analisis user-ordered
2 Des 2026 (`[local path removed]`):
61 submit baru #341–#401 dalam ~36 jam, **0 masuk zona bayar, $0**.
Total sepanjang masa: 401 entri, $0. Mengikat chat utama dan semua
subagent builder; watch 5 menit memakainya setelah ditambahkan ke daftar
skill cron (butuh persetujuan user untuk edit cron). Kalau ada konflik
dengan instruksi lain, aturan ini menang bersama error-lessons.

## 1. Nembak blind di one-liner — tanpa studi teks pemenang per-bounty

- Builder nulis line dari intuisi "lucu" + 5 kriteria judge, tanpa pernah
  membaca line pemenang bounty ITU.
- Blind rounds memang nutup teks pemenang sampai deadline — tapi kita juga
  TIDAK PERNAH post-mortem bounty yang sudah tutup (teks pemenang jadi
  publik setelah deadline) untuk bounty one-liner berikutnya.
- Win-analysis 25 Nov sudah membuktikan pola pemenang itu SPESIFIK per
  bounty (judge-smile: bittersweet + detail konkret + sengatan; six-words:
  kematian + reversal kata akhir; witty: pitch literal terpendek; laugh:
  hinaan sehari-hari + simile vivid) — pola-pola itu tidak pernah masuk
  ke brief builder one-liner.
- Bukti: ~45 submit one-liner 1–2 Des, rank mentok R2 54 (judge-smile);
  sisanya 109–2.900. Zona bayar Top 1–6.
- ATURAN: brief builder one-liner/recipe WAJIB memuat pola pemenang dari
  `[local path removed]` untuk keluarga bounty yang
  sama. V1 boleh tetap jalan (free → gas); V2 pakai pola pemenang keluarga
  yang sama kalau teks pemenang masih ketutup (aturan 'V2 dilarang'
  DIHAPUS 5 Des 2026, user order).

## 2. Race mode pasif — hold statis kalah timing

- Semua race mode kita sejauh ini = beli di bar 0, hold sampai flatten.
- Bukti race BTC 24H 30 Nov (final leaderboard 5.976 entri, live):
  rank 1 +$38,27 (2 trade); cutoff bayar rank 50 +$21,25 (10 trade);
  KITA rank 157 +$16,61 (1 trade) — seri PnL persis dengan rank 156,
  kalah tie-break receipt. Pemenang bikin 2,3x PnL kita.
- Race window 24 jam punya ayunan intraday; mode yang cuma hold
  menyerahkan ayunan itu ke field.
- ATURAN: race mode WAJIB adaptif — 2–10 trade yang di-timing dari live
  bars (dip-buy / rip-sell), divalidasi di held-out halves (kedua paruh
  window tidak boleh blow guardrail). **Static hold DILARANG sebagai
  race mode.** Berlaku untuk BTC dan stocks (dan semua race berikutnya).

## 3. Kesimpulan "tidak ada sinyal" yang prematur

- Builder v1 stocks menguji 6 baseline generik (momentum, EMA-cross,
  ADX, RSI-Bollinger, spike-fade, DCA), semuanya kalah, lalu menyimpulkan
  "1-min noise di bawah cost, tidak ada sinyal" dan membangun drift-capture
  pasif (+$1,48).
- Di window yang SAMA, Top 1 bikin +$95,60 dengan 306 trade. Ada ~$94
  edge yang baseline generik tidak menemukan.
- ATURAN: klaim "tidak ada sinyal" HANYA sah setelah menguji hipotesis
  STRUKTURAL, bukan cuma baseline generik: (a) prediktabilitas
  open-vs-close (fingerprint opens[k]≠closes[k−1]); (b) momentum dengan
  leverage (max weight per posisi); (c) mean-reversion gap; (d) regime /
  volatility-scaled entry. "Semua baseline generik kalah" ≠ "tidak ada
  sinyal". Kalau tidak ada hipotesis struktural yang menang jelas,
  laporkan itu — jangan bangun v-pasif dan klaim tidak ada sinyal.

## 4. Optimasi buat dev, final menilai ulang dari nol

- News-image adalah bukti paling bersih: dev 973.506 → final 635.499
  (−35%); dev 980.933 → final 719.675. Final heat me-re-judge dari nol
  dengan skala berbeda. Skor dev TIDAK prediktif buat final.
- ATURAN: untuk bounty judge-scored ber-round, JANGAN bakar kuota untuk
  tuning skor dev. Dev dipakai hanya sebagai gate lolos/tidak — bukan
  sebagai target optimasi. Iterasi hanya kalau ada bukti komponen skor
  dari artefak top live (error-lessons 1).

## 5. Kuota reputasi memblokir iterasi di bounty yang justru paling dekat

- Vibration (rank 7, Top 1 doang): can_submit FALSE. Judge-smile
  (R2 54, Top 3): can_submit FALSE. Dua bounty dengan jarak terdekat
  justru tidak bisa di-iterate.
- ATURAN: cek kuota live SEBELUM dispatch builder (error-lessons 10/11).
  Kalau can_submit FALSE, JANGAN bangun — catat di daily log dan cek lagi
  tiap run (reset 07:00 WIB / re-weighing akun tidak bisa diprediksi).
  Jangan biarkan bounty dekat mati karena tidak terpantau kuotanya.

## 6. Volume di atas edge

- 61 submit dalam 36 jam, tapi hampir tidak ada yang di-benchmark lawan
  Top 1 sampai yakin menang sebelum submit. Mandat Point 3 (loop maksimal)
  + order "free → gas" mendorong jumlah submit.
- ATURAN: submit HANYA kalau benchmark lokal membuktikan versi baru
  mengalahkan versi terbaik sebelumnya (mandat Point 2) — dan untuk
  bounty baru, benchmark itu harus melawan top rank reward live, bukan melawan
  baseline generik. Jumlah submit bukan metrik sukses; JARAK KE ZONA
  BAYAR adalah metriknya (user pivot 26 Nov).

## Checklist wajib SEBELUM dispatch builder / parent-finish

1. **One-liner/recipe:** apakah brief memuat pola pemenang dari
   `winners-postmortem.md` untuk keluarga bounty yang sama? Kalau belum
   ada pola untuk keluarga itu, tulis "belum ada pola" di brief — jangan
   pura-pura ada.
2. **Race:** apakah race mode adaptif (2–10 trade timing, halves
   tervalidasi)? Static hold = TOLAK.
3. **Klaim "no signal":** apakah hipotesis struktural (gap / leverage /
   regime) sudah diuji? Kalau belum, klaim itu tidak sah.
4. **Judge-scored ber-round:** apakah iterasi ini menargetkan final,
   bukan tuning dev? Kalau cuma tuning dev, TOLAK.
5. **Kuota:** can_submit + entries_made dicek live? FALSE = jangan
   dispatch.
6. **Edge:** apakah benchmark lokal mengalahkan top rank reward live (bukan
   cuma mengalahkan v-sebelumnya)? Kalau tidak, TOLAK.

## Protokol post-mortem pemenang (wajib, tiap bounty blind tutup)

1. Setelah deadline bounty blind lewat, fetch teks pemenang Top 5–10:
   `GET /api/submissions/<id>/artifact.txt?phase=final` (publik setelah
   deadline; sebelum deadline owner-only — jangan buang waktu mencoba).
2. Ekstrak POLA (bukan salin teks): struktur, nada, panjang, twist,
   detail konkret, apa yang membuat judge memilihnya.
3. Tulis polanya ke `[local path removed]` di bawah
   keluarga bounty itu, dengan tanggal + slug sumber. JANGAN PERNAH
   salin teks pemenang verbatim ke brief builder (plagiarisme) —
   yang masuk brief adalah POLANYA.
4. Kalau bounty berikutnya sekeluarga muncul, brief builder WAJIB
   memuat pola itu (checklist #1 di atas).

## Referensi

- Analisis sumber: `[local path removed]`
- Win analysis 25 Nov: `[local path removed]`
- BTC race study: `[local path removed]`
- Pola pemenang: `[local path removed]`
- Aturan pendamping: `makefun-error-lessons` (11 kelas + checklist),
  `makefun-submit-failures`, `bounty_audit_compliance`, `makefun_mandate`.

## Penegakan 3 Des 2026 (solusi analisa "kenapa 0 menang" dipraktekkan)

User order 3 Des 2026 11:57 WIB. Penegakan lengkap ada di
`makefun-rank-fixes` § PENEGAKAN 3 Des 2026 — F1 final-proofing DIHAPUS
5 Des 2026, larang dev rank sebagai bukti (tetap), alokasi builder S4
(Top 50 + pot gede + baru buka dulu; minis 1 submit), Gate 0 blocker
DIHAPUS 5 Des 2026 (Top 1 + cutoff tetap ditulis sebagai studi Rule 1),
velocity cutoff sebagai SINYAL (tetap), anggaran kuota: pakai maksimal
(cek live), mining pemenang saat tutup (tetap), brief minis/recipe P1–P3
(detail exact + scene + 2 beat; recipe coba Mandarin), race held-out +
pantau trade live (tetap). Checklist di atas tetap berlaku penuh.
