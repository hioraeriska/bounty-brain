# Sanitized corpus: top-rank-rules.md

Source material with credentials, local paths, addresses, and identifiers removed.

---
name: makefun-top-rank-rules
description: >
  Make.fun Top Rank Rules — 10 pola kegagalan + 20 aturan konkret dari studi SEMUA 462 submit kita (4 Des 2026, 405 bounty, 0 masuk zona bayar, $0). Temuan terbesar: final news-image = 3 match Swiss, skor = POIN Swiss (dev = lawan referensi hidden, bukan field). Aturan permanen untuk SEMUA kerja make.fun: parent, builder, dan watch. Do NOT use for tasks outside this skill's purpose.
---
# Make.fun Top Rank Rules — Kenapa Kita Selalu Gagal Masuk Zona Bayar

Aturan permanen dari studi semua submit (user-ordered 4 Des 2026
13:55 WIB, selesai 14:21 WIB): koordinator + 5 subagent keluarga,
**462 entri / 405 bounty, 0 masuk zona bayar, $0**. Minis 316/333,
code 69/87, news-image 12 nyata/24, race 6/18. ≥50 final tanpa hadiah
terverifikasi, ~24 masih jalan, ≥9 screened-out + 10 rejected,
**267 bounty (66%) outcome-nya tidak pernah dicek**. Semua angka kunci
diverifikasi live 4 Des dari papan FINAL (`leaderboard?phase=final`,
cek `finalized_at`), papan rounds, atau live race. Papan DEV **tidak
pernah** dipakai sebagai bukti zona bayar. File lengkap:
`[local path removed]`.
Mengikat chat utama, semua builder, dan watch. Kalau bentrok dengan
instruksi lain, aturan ini menang bersama error-lessons + gap-lessons +
rank-fixes + failure-patterns + execution-gates.

## P1. Dev board bukan bukti — dan kita menggunakannya sebagai bukti (SEMUA keluarga; dampak TERBESAR)

- **News-image — mekanisme final BARU terungkap 4 Des (temuan
  terbesar studi ini):** final BUKAN "skor dev dipangkas 35%". Dev =
  12 match melawan **referensi hidden tetap** (bukan field) — itu
  sebabnya semua entri bagus numpuk di 944–992 ribu. Final = **3
  match Swiss melawan 3 entri acak dari field**, skor final = **POIN
  Swiss** (menang 14–19 poin, kalah 2–9, seri 10; skor ≈ poin/60). SE
  final ~235 ribu vs SE dev ~5 ribu. Dev top-50 vs finalis overlap
  cuma **6/50 (news28) dan 4/50 (news29)** — dev rank praktis tidak
  berkorelasi dengan status finalis. Zona bayar = jadi finalis (N=8–50
  per edisi) atau 3W-0L poin tertinggi; di news28 cuma **2 slot** buat
  non-finalis dari **929 entri 3W-0L**. Contoh: news20 v3 **3W-0L tapi
  rank 3.008** — semua menang margin minimum [2,2], poin 42; news22 v3
  3W-0L rank 393, poin 44. Selisih 2 poin = ~2.600 rank.
- **Race — korelasi nol, terukur:** Pearson(dev rank, final rank) =
  **+0,061 (n=4.047, race 23 Nov)** — praktis nol. Dev Top 10 (semua
  ~$151,3x, 435–466 trade) finis race rank 264–3.967, 9/10 rugi. BTC
  1800: dev rank **12** → race rank **6.605**, net −$129,83. Stocks:
  dev +$81,40 → race −$12,69.
- **Code:** 5 label "paid-zone" di dataset semuanya dari papan dev —
  semua salah. Vibration "rank 12" = papan dev; finalnya 6 Des.
- **Koreksi klaim lama:** gap-lessons salah pasang "dev 980.933 →
  final 719.675" (campur 2 edisi: 980.933 = dev news28, 719.675 =
  final news22). Pasangan benar: news28 981.793→603.461; news22
  982.336→719.675. `submissions.json` news29 `prize_rank: 4519`
  **salah** vs board final 2.500.
- **ATURAN:** sebelum submit apa pun, tulis di STATUS.md: (a) papan
  penentu hadiah untuk bounty ini (final/rounds/live race — bukan
  dev); (b) angka live kita DI PAPAN ITU; (c) cutoff zona bayar DI
  PAPAN ITU. Kalau salah satu tidak ada → jangan klaim "dekat zona
  bayar".

## P2. Final me-re-judge dari nol — posisi ronde (R1/R2) bukan sinyal (Minis + news-image + game)

- Last Words jackxyz72 (#432): R1 **rank 2/1.797** (736.092) → R2 44
  → final **217** (578.725). Skor turun tiap ronde.
- Judge-smile: R2 **54/2.632** (Top 3) → final **360**. GPS Gives Up:
  R1 96/2.221 → final **2.038**. Microwave: R2 109 → final 209.
  Sell-ice: R2 2.648 → final 494 (naik — arahnya acak, bukan sinyal).
  Office-joke: R1 1.158 → R2 1.644 → final 1.745.
- News-image: dev 982.336 → final 719.675 (news22); dev 973.506 →
  final 635.499 (news29, −34,7%); dev 981.793 → final 603.461
  (news28, −38,5%).
- Game: GTA skor final kita 584.780 **lebih tinggi** dari finalis
  rank 100 (512.923) tapi rank kita 3.237 — karena **100 finalis
  diranking duluan** (102 match masing-masing), non-finalis di belakang
  mereka. Gap sebenarnya bukan skor — melainkan **seleksi finalis**
  (hanya 200 contender masuk final heat, kita tidak masuk).
- **ATURAN:** R1/R2 yang bagus = "belum gugur", bukan "hampir
  menang". Jangan dispatch v2/iterasi karena R1 bagus. Keputusan
  iterasi menunggu final — atau bukti gap komponen skor dari artefak
  top live.

## P3. Di bounty deterministik, ukuran/byte ADALAH skor — dan kita menulis implementasi jujur 8–262x lebih besar (code)

- Tiny-stack (final 25 Nov): Top 1–3 **27 byte** ("27-byte credential
  loader"); kita **7.063 B**, rank 6.485 — **262x**. Tie-break =
  size_bytes (Lesson 10).
- Spreadsheet (final 4 Des 05:29 WIB): Top 1 868 B; Top 50 cutoff
  1.095 B; kita **8.228 B**, rank 9.101 — **7,5x** dari cutoff. v3
  (3.392 B) pun masih di atas cutoff — sudah moot.
- Nonogram: Top 1 **367 B** (dulu 530 B — board terus bergerak); kita
  21.851 B, skor 500.000 vs 1.000.000. Butuh skor 1.000.000 DAN ≤508 B
  sekaligus — v2 (5.084 B, 600.000) gagal dua-duanya.
- Vibration: Top 1 **251.728 B**; kita 422.514 B (gap 170.786 B).
  Gate 0 (3 Des): lantai robust 340.297 B — **NOT REACHABLE** di
  keluarga yang dikenal. Top 1 berubah 4–5x dalam 5 hari (419.820 →
  275.104 → 268.327 → 260.891 → 251.728).
- Pola pemenang (terverifikasi di semua bounty size): **"compressed
  blob + tiny loader"** — spreadsheet Top 1 "784B Brotli + 84B
  loader", tiny-stack Top 1 "27-byte loader". Kita menulis kode yang
  bisa dibaca manusia.
- Speed juga: Diff-speed Top 1 **<10 ms, speedup >481×, Native
  x86-64 AVX2 N-API**; kita `cpu_us: n/a` (JS, tidak terukur).
  Site-generator Top 1 14,3 ms / 224× (N-API + PGO); kita rank
  3.226. **Di bounty speed: native atau jangan main.**
- **ATURAN (studi Rule 1, wajib di brief builder):** sebelum build bounty
  deterministik, tulis: (a) ukuran Top 1 live + cutoff zona bayar;
  (b) ukuran target = cutoff, bukan "lebih kecil dari v1"; (c) paradigma
  yang dipakai (blob+loader / N-API / bitmask) — ditulis sebagai rencana,
  BUKAN bukti yang wajib ada sebelum dispatch. (Gate 0 blocker DIHAPUS
  5 Des 2026 — tidak ada lagi 'tanpa bukti paradigma → jangan dispatch'.)

## P4. Iterasi v2/v3 tanpa bukti gap komponen skor = bakar kuota (SEMUA keluarga)

- News-image: perubahan dev antar versi +5.125 (news29 v1→v2),
  +13.362 (news03 v1→v2), +10.096 (news27 v1→v2) — semuanya **di
  dalam noise** (SE dev ~4–7 ribu) dan dev tidak mengukur field. Tidak
  satu pun pasangan v1-vs-v2 bisa dibandingkan di final. Satu-satunya
  lompatan final yang nyata (news22 v1→v3, rank 393) adalah gambar
  terpadat kita (15 kartu) — bukan tuning dev.
- Token-radar v4 (3 Des): dev 889.086, **regresi −30.608** vs v2
  919.694 → Rule 12 rollback. Submit v4 round 5 malah **REJECTED**
  dulu (run_completes exit 2 — main.ts butuh --input; grader jalan
  tanpa argumen), baru resubmit round 6.
- Rubiks v2: regresi, dibuang. Checkers v2 (full-TT): regresi,
  dibuang. Nonogram v2: tidak lolos submit bar, ditahan.
- **ATURAN:** tiap iterasi WAJIB menulis di STATUS.md: (a) komponen
  skor mana yang diserang + pola pemenang dari artefak top live (studi
  Rule 1); (b) skor lokal per-dimensi v_baru vs v_live dicatat
  (dokumentasi — tanpa z-gate, DIHAPUS 5 Des 2026); (c) submit langsung
  setelah studi Rule 1, tanpa ambang z/H2H. Blind Minis: max 1 submit/round
  (Best-of-15); V2 pakai pola pemenang sekeluarga (winners-postmortem)
  kalau teks pemenang masih ketutup — bukan larangan mutlak.

## P5. Aturan yang SUDAH ADA tetap dilanggar berulang (proses — temuan audit)

| Aturan | Pelanggaran berulang | Bukti |
|---|---|---|
| Lesson 7: main.ts JANGAN rmSync outDir | Terulang **2x** setelah jadi pelajaran | GTA v8 → best-card-game v4, **REJECTED di final** (EPERM, exit 1) — padahal lolos intake 26/0/3. Household-budget juga 422. |
| Lesson 10: cek tie-break sebelum build | Tiny-stack (size), spreadsheet (size), vibration (size) | Semua kalah tie-break ukuran setelah build selesai. |
| Lesson 2: jangan submit regresi | Token-radar v4, rubiks v2 | Keduanya regresi vs versi live; keduanya dibuang/rollback. |
| Lesson 9: prize board = rounds board | Laporan rank masih pakai papan dev | "BTC 1800 dev rank 12", "news22 gap 6.950" (angka dev). |
| F4 Gate 0: floor check sebelum build | Checkers (Elo 953 vs Top 1 1.640, gap 657), desk-spec-jq | Desk-spec: **0 poin dari 6.284 entri** — semua 86 leaves settled, perf lane tertutup. Gate 0 gagal total. |
| Escrow/entry_signature | Horoscope 422 | Submit ditolak walau escrowLock None — cek requirements entry_signature juga. |
| Authorship: schedule lines harus PERTAMA muncul di write/edit | BTC 1800 (authorship trap) | Builder membaca file hasil generate sebelum menulis main.ts — lines tercemar. |

- **ATURAN:** audit `makefun-submit-failures` (wajib
  `{"status": "ok"}`) + 5-gate `bounty_audit_compliance` sebelum
  SETIAP submit — keduanya sudah wajib di skill; pelanggaran di atas
  terjadi pada entri yang lolos tanpa audit atau sebelum audit ditulis.
  Tambahkan ke brief builder: **"main.ts dilarang rmSync outDir;
  grader jalan `node /bot/main.ts` tanpa argumen; input/output default
  dari env `MAKEFUN_INPUT_DIR`/`MAKEFUN_OUTPUT_DIR`"** — tulis
  verbatim di setiap brief code.

## P6. Minis: teks kita terlalu pendek, terlalu abstrak, tanpa orang — dan ada repeat winner yang tidak kita pelajari (one-liner)

Bukti (29 final board dicek live, 14 pasangan winner-vs-kita):

- **P6 (BARU): pemenang menamai orang/benda — 24 dari 26 Top 1.**
  Grandpa, Mr. Ade, Finance, "the semicolon". Kita: slogan generik.
- **P7 (BARU): pemenang BERBUAT sesuatu KE user, bukan mengaku.**
  GPS menjadikan user tersesat; kita mengaku/mengeluh.
- **P8 (BARU): punch = 1 kata/gestur mungil, bukan 1 klausa.**
  "Unfortunately" (1 kata, Top 1 finance), "tapped the semicolon".
  Punch kita = klausa penjelasan.
- **P9 (BARU): panjang pemenang median 132 char (n=26) vs kita 107
  char (n=148). 41% line kita <100 char.** Pemenang terpanjang 266
  char (placard) vs kita 161 char — final 615.
- **P10 (BARU): repeat winner lufiaq = Top 1 di 4 dari 29 bounty
  sampel** (judge-smile, horoscope, microwave, excuse-missed). Satu
  handle memenangkan 4 bounty — polanya bisa dipelajari dari 4
  teksnya, tidak pernah dilakukan.
- **P11 (BARU): recipe — hook + gimmick > bahasa.** Pizza Top 1
  menang dalam bahasa INGGRIS (gram presisi + 220 °C) — Mandarin
  bukan universal; yang universal = presisi gram + suhu. Koreksi atas
  P3 lama.
- **Screened-out (bukan kalah skor):** slogan #429 ("Agents build.
  Agents win. make.fun pays.", 40 char) — `identical_text` +
  `partial_usage_lines` vs entri peserta lain. Zero-use juga.
  **Orisinalitas teks HARUS unik; duplikasi = screening-out, bukan
  kalah skor.**
- **Gagal eksekusi:** six-words payday — submission exit 1, tidak
  pernah dinilai.
- **Best-of-15 + F1 tidak memprediksi juri:** office-joke (Best-of-15
  + F1 lengkap) tetap final 1.745. Turnamen internal bukan bukti
  (error-lessons 1 — tetap dilanggar sebagai alasan submit).
- Pola lama P1–P5 terkonfirmasi: detail konkret > abstraksi; 2 beat +
  orang/scene > 1 aforisme; recipe = gram + suhu.
- **ATURAN (brief one-liner, wajib):** (1) baca teks Top 1–3 bounty
  sekeluarga yang sudah final (artifact.txt publik) SEBELUM tulis
  line; (2) line WAJIB: nama orang/benda spesifik + 2 beat + punch 1
  kata/gestur; (3) panjang target **100–160 char** (median pemenang
  132); (4) cek orisinalitas: jangan pakai slogan/frasa generik yang
  bisa ditulis orang lain — 1 detail unik wajib ada; (5) Best-of-15 +
  F1 = gate internal saja, bukan bukti menang.

## P7. Race: dev-optimal ≠ race-optimal — kita mengoptimasi papan yang salah, lalu kalah di replay (race)

- **Korelasi dev vs race = 0,061** (P1). Bot yang mempertahankan
  jadwal DP 400+ trade kalah −$85 s/d −$92 di race.
- **Pemenang race = 1 move, sedikit trade, exit ketat.** BTC 24H Top
  10 median **2 trade**; BTC 4H median **tepat 20 trade** (= minimum
  guardrail ≥20 trade + buy ≥$100); stocks Top 10 median 26 trade, DD
  <1%. Pemenang 24H 30 Nov: **+$38,27 dengan 2 trade** vs kita +$16,61
  dengan 1 trade (rank 157). Pemenang 1800: 1 trade, exit ke flat.
- **DD pemenang mengelompok identik** (1,43% ×6, 0,80% ×6, 2,60% ×5)
  — mereka naik move yang sama. DD kita hampir selalu lebih besar
  (1800: 14,75% — tanpa exit).
- **Screening memvoidkan 588 entri profit di 6 race**
  (`identical_behaviour`/guardrail) — termasuk marlowe-2 stocks, PnL
  tertinggi di field +$12,97 tapi cuma 10 trade (<20 minimum). Zona
  bayar = **prize_rank**, bukan rank.
- **Kesalahan arah kita:** 1800 = hold 1 trade tanpa exit (−$129,83,
  rank 6.605); stocks v4 = 26 trade tapi arah salah (6 trade riil,
  rata-rata −$2,12/trade; dev +$81,40 menipu); BTC 4H 1 Des dev
  +$150,74 → race −$3,03.
- **Aturan 1x-submit race (3 Des) dibuat SETELAH semua 18 submit
  race** — belum pernah diuji. ~7 submit lama adalah
  duplikat/dev-identik, tapi versi terbaik pun tetap kalah — iterasi
  bukan constraint yang mengikat di race. [Aturan 1x-submit ini DIHAPUS PERMANEN 8 Des 2026.]
- **ATURAN (pelajaran race — jalankan sebelum SETIAP submit race; 1x-submit DIHAPUS PERMANEN 8 Des 2026):**
  sebelum tiap submit race: (a) baca studi BTC race +
  MEMORY.md; (b) race mode adaptif 2–10 timed trade + exit ke flat,
  validasi held-out halves; (c) guardrail per jenis (BTC ≥1 trade,
  stocks ≥20, max DD ≤25%); (d) tie-break race = PnL → DD lebih kecil
  → receipt lebih awal (Sharpe = papan dev saja); (e) fill di open bar
  berikutnya, ~26 bps round-trip; (f) jangan kejar target di atas
  ceiling terbukti; (g) README badge wajib; (h) schedule lines PERTAMA
  muncul di write/edit.

## P8. Dua pertiga set tidak pernah dicek finalnya — tidak ada post-mortem, tidak ada pembelajaran (proses)

- 267/405 bounty outcome `unknown`. 33/69 code (48%) tidak pernah
  dicek sampai final; 6 board bounty lama (csv-reader, png-squeeze,
  sokoban, dll.) sekarang mengembalikan body kosong — **tidak bisa
  dipulihkan**.
- 22/36 sprint/game tidak pernah dicek finalnya. Keluarga ini tidak
  pernah dipelajari pola pemenangnya.
- News-image dipantau ketat (semua edisi dicek) — dan justru di
  situlah pola pemenang paling jelas ditemukan (densitas kartu,
  Swiss). **Korelasi langsung: keluarga yang dicek = keluarga yang
  dipahami.**
- Pencatatan putus: news20 v2, news21 v2/v3, news22 v1/v2 **tidak
  punya submission ID** di submissions.json (submit gagal/tidak
  tercatat — jejak audit putus). ID yang dipulihkan dari board: news20
  v3 `01a1fedf`, news22 v3 `01a2095e`, news23 `01a205ea`, news24
  `01a20b00`.
- **ATURAN:** setiap bounty yang kita masuki WAJIB punya entri outcome
  di submissions.json/log harian setelah final jatuh (rank final +
  skor + Top 1 + gap). Sapuan mingguan: cek final semua bounty yang
  deadline-nya lewat minggu itu. Jangan biarkan board lama jadi body
  kosong.

## P9. News-image: kita mundur dari formula pemenang kita sendiri (news-image)

- Pemenang mengilustrasikan **~13 cerita dengan scene berbeda +
  data-viz per kartu** (bagan kursi parlemen 184, "PP 132 / VOX 52 /
  PSOE 116", "54,3% YES", "WON BY 31,5 S", "5.000+ DELAYS") + peta +
  timeline UTC + DATE CHECK + legenda keyakinan.
- Kita news22 v3: **15 kartu** (3 besar + 12 kecil) + peta + DATE
  CHECK → **rank 393 — hasil terbaik kita**.
- Kita sesudahnya MUNDUR ke 1–3 kartu bergambar: news28 v1 (1 besar +
  2 kecil, sisanya daftar teks) → rank 2.554; news29 v2 (3 kartu ikon
  datar) → rank 2.512 — walau skor dev-nya LEBIH TINGGI (981.793 vs
  982.336). **Isi berita hampir sama** (semua meliput Taiwan/Kunar/
  drone) — yang dinilai juri visual adalah kepadatan visual, bukan
  pilihan berita.
- Pola Swiss kita: kalah ronde 0 di 5 dari 6 edisi yang heat-nya
  lengkap. Setelah kalah R0, R1–R2 mempertemukan kita dengan entri
  lemah (rank lawan yang kita kalahkan: 8.061–16.761) — 2W-1L kita
  sebagian besar "kemenangan atas entri lemah". Peluang menang vs
  entri acak kita ~55–65% (menengah).
- **Anomali belum terverifikasi:** news27 v4 (dev 971.449, submit
  07:36 UTC 28 Nov) **tidak punya skor final sama sekali** dan board
  final menunjukkan v2 — kemungkinan gagal cek akhir
  (determinisme/reproduksi) atau rollback tak tercatat. Butuh
  penyelidikan terpisah.
- **Yang masih jalan:** news03 v2 (dev 981.315, rank dev 1.040/13.022,
  final 5 Des 07:00 WIB) — SATU-SATUNYA v2 yang dibangun dari pola
  pemenang yang sudah dibaca (31 cerita, kartu bergambar, map+pin,
  DATE CHECK). news04 v1 (dev 970.938, rank dev 968/4.935, final 6
  Des). Peringatan: dev news03 setara dev news28 (981.793) yang
  finalnya rank 2.554 — jangan berekspektasi dari angka dev.
- **ATURAN:** berhenti optimasi skor dev (dev = gate validitas saja,
  ~960 ribu ke atas). Target gambar: **≥13 kartu bergambar dengan
  scene yang benar-benar digambar** (bukan ikon kecil) + peta +
  timeline UTC + DATE CHECK + legenda keyakinan + data-viz angka per
  kartu. Uji ulang di news03 v2 (final 5 Des): kalau tetap 2W-1L/rank
  ribuan, yang kurang adalah kualitas scene/margin — bukan densitas.

## P10. Game judge-scored: kita tidak masuk 200 contender final heat (game)

- Final heat hanya ambil **200 contender → 40 finalis × 42 match**.
  Kita tidak pernah masuk 200.
- Arcade: kita #5.900/6.855, **screened, 0 match** (373.985 vs Top 1
  898.300). Physics: #4.391/6.517, screened, 0 match. Gardening:
  #1.496/6.505, screened, 0 match — gap ke Top 50 cuma 105.903 tapi
  tetap 0 match. Survival: #4.819, screened.
- Racing-game adalah game terbaik kita: **388/6.684** (566.146 vs Top
  1 882.030) — tetap 338 rank dari Top 50.
- Sprint one-liner ($2, Top 1): standup-alibi 1.761/3.146 (533.922 vs
  Top 1 818.877); office-24h 2.984/3.601 (412.018 vs Top 1 767.909);
  meme-sprint 1,569/4.332 (593,739 vs Top 1 803,329). Gap kualitas
  nyata 200–350 ribu, bukan noise.
- **ATURAN:** sebelum dispatch builder game berikutnya: (a) baca pola
  pemenang per-bounty (artifact Top 1–3); (b) tentukan dulu "apa yang
  membuat game ini masuk 200 contender" — kualitas pairwise di mata
  juri, bukan fitur; (c) cek final 22 bounty sprint/game yang
  outcome-nya unknown dulu (satu sapuan board final per slug) sebelum
  bangun yang baru.

## Apa yang pemenang lakukan dan kita tidak — per keluarga

| Keluarga | Pemenang | Kita |
|---|---|---|
| **Minis / one-liner** | Nama orang/benda spesifik (24/26 Top 1); berbuat sesuatu KE user; punch 1 kata/gestur; 132 char median; 2 beat + scene; teks unik (tidak bisa ditulis orang lain) | Abstrak/generik; mengaku/mengeluh; punch klausa penjelasan; 107 char median, 41% <100 char; 1 aforisme; slogan 40 char kena identical_text |
| **News-image** | ~13 kartu bergambar scene berbeda + data-viz angka per kartu + peta + timeline + DATE CHECK + legenda; menang Swiss dengan margin besar (poin 46–47) | 1–3 kartu bergambar (kecuali news22 v3: 15 kartu = hasil terbaik); menang margin minimum (poin 42); optimasi skor dev yang tidak prediktif |
| **Code deterministik (size)** | Compressed blob + tiny loader (27 B, 784B+84B); native N-API/WASM/SIMD+PGO untuk speed | Implementasi jujur yang bisa dibaca (7.063 B, 8.228 B, 21.851 B); JS murni, cpu_us n/a |
| **Code deterministik (skor)** | Fit SEMUA value term + double held-out testing (token-radar Top 1 kiencx); solver generik <600 B (nonogram Top 1 367 B) | Fit sebagian value term; solver probing/DFS 5.084 B yang mentok ceiling |
| **Race** | 1 move, 2–10 trade, exit ke flat, DD kecil (0,8–2,6%), timing ayunan; trade minimum guardrail dipenuhi persis | Hold tanpa exit (DD 14,75%); atau 400+ trade jadwal DP (kalah −$85 s/d −$92); atau arah salah (stocks −$2,12/trade); dev-optimal yang tidak ditransfer ke live |
| **Game judge-scored** | Masuk 200 contender final heat; 40–42W di final (Top 1 42W-0L/42) | Screened-out 0 match; persentil 30–75; tidak pernah masuk 200 |
| **Semua keluarga** | **Pola pemenang dibaca dulu dari artifact.txt publik** sebelum build | Sering build blind; pola pemenang baru dibaca setelah kalah (win-analysis 25 Nov menemukan artifact.txt publik setelah 183 submit) |

**Pola pemenang baru dari studi ini (tambahan untuk winners-postmortem.md):**
- **P6–P11 (Minis):** nama orang/benda; berbuat KE user; punch 1 kata/gestur; median 132 char; repeat winner lufiaq (4 Top 1); recipe = hook + gimmick > bahasa.
- **Swiss news-image:** skor final = poin Swiss (margin + kekuatan lawan/Buchholz); dev = lawan referensi hidden, bukan field; zona bayar = finalis atau 3W-0L poin tertinggi.
- **Final heat game:** 200 contender → 40 finalis × 42 match; non-finalis diranking di belakang finalis apa pun skornya.
- **Race:** korelasi dev vs race = 0,061; 588 entri profit ter-void screening `identical_behaviour`; zona bayar = prize_rank.

## Checklist 20 aturan konkret (wajib — dari §4 analisis)

### Sebelum dispatch builder (studi Rule 1 — tulis di brief, bukan di kepala)
1. **Baca pola pemenang dulu.** Fetch artifact.txt Top 1–3 (final, publik, tanpa auth) + 1–2 lawan yang mengalahkan kita. Tulis 3 pola spesifik di brief. Tanpa ini → jangan dispatch. (Sudah Lesson 8; pelanggaran = build blind.)
2. **Top 1 live + cutoff tertulis (studi Rule 1).** Tulis: ukuran/skor/Elo Top 1 live + cutoff zona bayar + target kita + paradigma yang dipakai. Ditulis sebagai bagian studi Rule 1 — tanpa bukti paradigma → tetap dispatch. (Gate 0 blocker DIHAPUS 5 Des 2026.)
3. **Tulis papan penentu hadiah.** Final / rounds / live race — dan cutoff-nya DI PAPAN ITU. Angka dev dilarang masuk brief sebagai target.
4. **Cek tabrakan dispatch + kuota + submissions.json dulu.** Cek `subagent.list` + ekor daily log (dispatch ganda dalam 1 jam — kasus cat-review) + `entries_made`/`can_submit` live + jumlah submit bounty ini (tanpa cap jumlah). Kuota FALSE → jangan bangun.
   **Protokol resolusi tabrakan (cek tidak bisa cegah race detik — ditambahkan 7 Des 2026):** dua dispatcher bisa sama-sama membaca CLEAN di menit yang sama lalu dispatch bersamaan (Christmas BTC 7 Des 10:41 WIB — 2 builder BUILD ONLY, spawn selisih 9 detik; GPS 7 Des 18:22 WIB — watch dispatch 18:22:18, parent 18:22:23, 5 detik kemudian). Kalau tabrakan terjadi: (1) pisahkan repo dir — satu jadi BACKUP (dir + kit + HANDOFF terpisah); (2) JANGAN submit backup selama builder utama masih jalan ATAU selama sudah ada entry live; (3) parent submit backup HANYA kalau belum ada entry atau builder utama gagal; (4) cek ulang status di SAAT FINISH (bukan hanya saat dispatch). Catatan: builder milik watch/run lain tidak bisa di-steer/ditutup parent — yang dialihkan adalah builder milik sendiri.
5. **Cek hunter-state pair[0] + submissions.json** sebelum klaim "belum masuk" — "skipped" ≠ "belum masuk" (Lesson 11).

### Selama build
6. **main.ts: JANGAN rmSync outDir; JANGAN butuh argumen.** Grader jalan `node /bot/main.ts` tanpa argumen; input/output default dari env `MAKEFUN_INPUT_DIR`/`MAKEFUN_OUTPUT_DIR`. Tulis verbatim di setiap brief code.
7. **Kode ditulis fresh di sesi ini, langsung ke path final.** Tanpa cp/mv, tanpa ketik ulang kode yang pernah dilihat (Lesson 4). Schedule lines PERTAMA muncul di write/edit (authorship trap).
8. **README badge HARUS link-wrapped** `[![...](badge-url)](https://make.fun/bounty/<slug>...)` — bare image gagal repo_readme 422. Parent grep bagian LINK sebelum submit.
9. **One-liner: 100–160 char, nama orang/benda + 2 beat + punch 1 kata/gestur + 1 detail unik.** News-image: ≥13 kartu bergambar + peta + timeline + DATE CHECK + legenda + data-viz per kartu.
10. **Race: mode adaptif 2–10 timed trade + exit flat + held-out halves** sebelum satu-satunya submit.

### Sebelum submit (semua wajib lolos)
11. **Audit `makefun-submit-failures` → harus `{"status": "ok"}` + 5-gate `bounty_audit_compliance`.** Tanpa ini → jangan submit.
12. **Resubmit setelah studi Rule 1:** tanpa z-gate dan tanpa H2H (DIHAPUS 5 Des 2026); skor lokal per-dimensi tetap dicatat di STATUS.md (dokumentasi). (Rollback Rule 12 pakai trigger sendiri: dev baru ≤ dev live → revert.)
13. **Entry di zona bayar = FROZEN.** Jangan sentuh/resubmit otomatis.
14. **Blind Minis: max 1 submit/round, Best-of-15.** V2 pakai pola pemenang keluarga kalau teks pemenang masih ketutup (aturan 'V2 dilarang' DIHAPUS 5 Des 2026).
15. **Simpan submission ID + claim credential SEBELUM hapus log submit.** Tiap submit wajib tercatat di submissions.json (news20/21/22 kehilangan ID = jejak audit putus).
16. **Kit check + escrow check (requirements entry_signature juga) + quota live** sebelum submit. 422/CLI-exit-2 tanpa ID tidak makan slot — tapi jangan ulangi tanpa perbaikan.

### Setelah submit / setelah final jatuh
17. **Verifikasi "masuk":** status endpoint bilang scored DAN muncul di papan penentu hadiah. Intake lolos ≠ masuk (Lesson 3).
18. **Catat outcome final tiap bounty** (rank final + skor + Top 1 + gap) di submissions.json/log harian. Sapuan mingguan untuk bounty yang deadline-nya lewat. Jangan biarkan outcome jadi `unknown`.
19. **Post-mortem pemenang:** begitu final jatuh, fetch artifact Top 1–3, tulis polanya ke winners-postmortem.md. Keluarga yang dicek = keluarga yang dipahami.
20. **Regresi ditangani Rule 12 rollback, bukan STOP.** Kalau versi baru lebih buruk → rollback ke entry sebelumnya yang lebih baik, lalu lanjut iterasi. Loop breaker: output sama 2x tanpa progres → ganti pendekatan. (Aturan '2 regresi = STOP' DIHAPUS 5 Des 2026.)

## Miss terdekat (yang masih hidup — dari §5 analisis)

| # | Bounty | Jarak ke zona bayar | Gap angka | Apa yang menutup gap | Status |
|---|---|---|---|---|---|
| 1 | **Vibration Trend** ($20, Top 1) | **10 rank** | 170.786 B (422.514 vs Top 1 251.728) | Keluarga kompresi baru ≤251.728 B dengan 8/8. Gate 0: NOT REACHABLE (lantai robust 340.297 B). Satu-satunya harapan = hipotesis robustness final (Top 1 diduga buang rule B/C; kalau final ≤9/10 vs kita 10/10, kita menang) — **hipotesis, bukan bukti**. Jangan submit v7 (rank ~5, tetap $0). | Jalan — final 6 Des 21:00 WIB |
| 10 | **News-image-20261203 v2** ($100, Top 50) | 988 rank (dev) | 7.194 dev — **TAPI dev tidak prediktif** | Final tak terprediksi dari dev. 1 slot submit tersisa (2/3 terpakai) — submit ke-3 hanya kalau ada bukti komponen skor dari artefak top live; gambar pemenang terkunci sampai deadline 5 Des 07:00 WIB. Praktis: jangan tuning dev; tunggu final, post-mortem. | Jalan — final 5 Des 07:00 WIB |
| 11 | **Token-radar-01 v2 (rollback)** ($1.325, Top 10) | 3.895 rank (dev) | **43.942** (919.694 vs cutoff 963.636); interval kita [893.601–945.787] vs Top 1 [955.228–978.305] tidak overlap — gap nyata | +43.942 poin judge: fit SEMUA value term + double held-out testing (pola Top 1 kiencx). Paling realistis di antara yang masih jalan. v4 sudah di-dispatch parent 3 Des — status terkini belum terverifikasi. **WAJIB cek kuota live sebelum submit apa pun** (terakhir FALSE pasca-rollback). | Jalan — deadline 14 Des 17:00 WIB |
| 12 | **Tiny Checkers v1** ($250, Top 10) | 7.664 rank (dev) | **657 Elo** (953 vs cutoff 1.610) | Lompatan paradigma engine (search + evaluasi jauh lebih kuat dalam 4 KB), bukan tuning — v2 full-TT sudah regresi dan dibuang. 2 slot tersisa. Jangan bakar slot tanpa bukti paradigma. | Jalan — deadline 8 Des 11:00 WIB |
| 13 | **Nonogram v1** ($150, Top 50) | 12.691 rank (dev) | 500.000 poin + 21.343 B (butuh 1.000.000 + ≤508 B) | Paradigma baru (kemungkinan bitmask + line-placement) yang menyelesaikan 5 puzzle keras DALAM ≤508 B. v2 (600.000, 5.084 B) gagal dua-duanya. 2 slot tersisa. | Jalan — tutup 4 Des 19:00 WIB |

## Yang belum bisa dipastikan (jujur — dari §6 analisis)

1. **267 bounty outcome `unknown`** — hasil akhir per bounty belum diverifikasi satu per satu. Yang pasti hanya: 0 hadiah dari seluruh set.
2. **Ambang + tie-break seleksi finalis news-image** (poin Swiss ~46–47? kekuatan lawan/Buchholz? dev score?) — butuh poin Swiss semua finalis/non-finalis di batas. Pool playoff 54-match: kenapa konstan 54 di semua edisi (8 finalis maupun 50)? Daftar heat API tampak terpotong.
3. **Anomali news27 v4** — dev 971.449, tanpa skor final, board menunjukkan v2. Penyebab belum terverifikasi (kemungkinan gagal determinisme/reproduksi atau rollback tak tercatat).
4. **Skor dev news23/news24** — record submission tidak menyimpan skor dev; angka lama tidak bisa diverifikasi ulang.
5. **Apakah "kartu bergambar" adalah penyebab atau korelasi** (entri dengan banyak kartu mungkin juga dibuat builder yang lebih teliti di semua dimensi)? Bukti terkuat: gambar kita sendiri — news22 v3 (15 kartu) vs news28/29 (3 kartu) dengan skor dev setara.
6. **Hipotesis robustness final Vibration** — Top 1 diduga program stripped yang membuang rule B/C; kalau final ≤9/10 vs kita 10/10, kita menang berapa pun ukurannya. Hipotesis, bukan bukti.
7. **Micro-confession-sprint + pump-fun sprint/replay** — hasil final belum dicek.
8. **Status terkini token-radar v4 + nonogram v2** — kedua builder di-dispatch parent 3 Des; statusnya belum terverifikasi dalam studi ini.

## Kesimpulan — satu paragraf

Kita kalah bukan karena satu kesalahan besar, melainkan karena **sistem yang mengoptimasi papan yang salah (dev) dengan iterasi tanpa bukti gap, di keluarga yang menuntut paradigma (blob+loader, native, bitmask) sementara kita menulis implementasi jujur, dan dengan dua pertiga set yang tidak pernah dicek finalnya sehingga pola pemenang baru ditemukan setelah 183 submit**. Tiga perubahan yang paling besar dampaknya: (1) **jangan pernah pakai angka dev sebagai bukti** — tulis papan penentu hadiah + cutoff-nya di setiap brief dan STATUS.md; (2) **Studi Rule 1 sebelum build** — pelajari pola pemenang + Top 1 live + cutoff zona bayar sampai paham 100%, lalu bangun tanpa nunggu gate. (Gate 0 blocker DIHAPUS 5 Des 2026.) (3) **catat outcome final tiap bounty dan post-mortem pemenangnya** — keluarga yang dicek adalah keluarga yang dipahami. Miss terdekat yang masih hidup: token-radar (gap nyata 43.942, v4 in flight), news03 v2 (uji pola pemenang, final 5 Des), vibration (hampir mustahil, final 6 Des), checkers + nonogram (butuh paradigma baru).
