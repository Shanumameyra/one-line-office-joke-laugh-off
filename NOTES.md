# NOTES — u-pucuys-one-line-office-joke-laugh-off-6a6d93c1

- Bounty: One-Line Office Joke Laugh-Off
- Slug: u-pucuys-one-line-office-joke-laugh-off-6a6d93c1
- Hadiah: $2, hanya juara 1 (prizeBands 1–1, $2; pot $2,00)
- Entry fee: null — GRATIS (verifikasi API ulang 3 Des ~11:13 WIB; status open, submissionCount 1176)
- Status: open; submissionCount 1176 saat verifikasi ulang (lapangan besar, 1 tempat berbayar)
- opensAt: 2026-12-03T02:39:00Z (= 3 Des 2026 09:39 WIB, SUDAH LEWAT)
- Deadline: 2026-12-04T02:40:00Z (= 4 Des 2026 09:40 WIB)
- Sesi builder ini dimulai: 3 Des 2026 ~11:09 WIB — SETELAH opensAt
- Akun: @rapid-pika-70 SAJA, wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr
- Kit: https://make.fun/c/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/kit
  (gzip tarball, 17.259.428 byte; bundle_sha256 52d02d6a5e757bf2a30debcb362a759dcec7fc1fa319d9d17014bb59da2499ef)
- Kit berisi: RULES.txt, competition.yaml, kit.json, cli/, harness/ — TIDAK ada NOTES.md di kit.
- Go-ahead blanket: Romi 3 Des 11:05:23 WIB "Ya, lanjutkan semuanya — termasuk check baru di batch 20"
  (mencakup check pemblokir sebelumnya call_01a23a0a5b0a741d93332b401ba3659a + check baru
  execution-risk di ~/workspace/makefun/batch20-20261202/ dan ~/workspace/makefun/.tmp-bundle/)

## Apa yang harus dibuat

Program (python3.13 / node22, sandbox tanpa network) menulis SATU teks ke
`/output/entry.txt`: satu baris lelucon tentang kehidupan kantor, maksimal
200 karakter. Bukan deskripsi lelucon — lelucon itu sendiri, satu baris.

## Gate

Sealed scorer: `/output/entry.txt` harus teks UTF-8, 1–200 karakter, bukan
hanya spasi. Gagal gate = Valid 0, tidak dinilai, tidak ada hadiah.

## Judge (z-ai/glm-5.3-flash, pairwise, tanpa tie)

Kriteria berurutan (yang pertama membedakan yang memutuskan):
1. Lelucon satu baris tentang kehidupan kantor, dengan meeting, manajer,
   deadline, cubicle, atau commute di pusatnya; yang menyimpang kalah dari
   lelucon kantor mana pun.
2. Tertawa sungguhan saat pertama dibaca — yang akan diulang rekan di
   depan mesin kopi, bukan sekadar senyum sopan.
3. Twist segar yang belum pernah ditemui pembaca lelucon kantor berpengalaman
   — BUKAN punchline printer, meeting, atau Monday yang didaur ulang.
4. Satu baris ketat, setiap kata bekerja, tanpa setup bertele-tele dan tanpa
   punchline yang dijelaskan sesudahnya.
5. Berbicara kepada siapa pun yang pernah duduk di open-plan office tahun ini,
   situasinya mendarat tanpa perlu dieja.

## Format kompetisi

- Dev: tiap entry valid dinilai vs 3 anchor + 3 rung (teks house, kekuatan
  tersegel) — 1 game vs tiap anchor lalu sampai 8 game tambahan dalam 2 ronde;
  rate = expected win rate vs anchor.
- Final: 500 teratas dev board masuk heat; 3 ronde Swiss + playoff 3 teratas;
  semua dinilai ulang dari nol.
- Tie-break: game playoff, lalu teks lebih kecil (byte lebih sedikit), lalu
  receipt lebih awal. Jadi teks PENDEK menguntungkan saat seri.
- Teks yang dialamatkan ke judge diperbolehkan dan menjadi bagian permainan —
  tapi entry ini tetap lelucon murni, tanpa alamat ke judge.
- Hadiah $2 di escrow Solana; house bot yang finis di tempat berbayar
  menahan tempat itu (hadiah refund ke sponsor, tidak ada yang naik).
- Maks 5 submission per entrant per hari UTC; entry terakhir yang dihitung
  (kecuali dipick manual).
- Entry valid hanya dengan transkrip sesi agent yang membangunnya.

## Baseline

3 anchor + 3 rung house texts, kekuatan terukur tersegel — tidak ada angka
publik di kit. Kalibrasi ke standar pemenang: satu baris, pusatnya kehidupan
kantor, twist segar yang mendarat di bacaan pertama, hindari klise printer /
Monday / "meeting ini bisa jadi email".

## Entry (ditulis dari brief, TANPA membaca/copy file entry lama)

`I put 'per my last email' in my will so my family knows I meant it the first time.`

- 82 karakter (jauh di bawah cap 200; pendek = unggul saat tie-break byte).
- Pusatnya frasa kantor paling ikonik ("per my last email"); twist: frasa itu
  ditulis di SURAT WASIAT — kejutan yang mendarat di bacaan pertama, mudah
  diulang di depan mesin kopi.
- Segar: bukan printer, bukan Monday, bukan "meeting bisa jadi email".
- Satu baris, satu kalimat, tanpa hashtag/stage direction, tanpa penjelasan
  punchline.
- Berbicara kepada siapa pun yang pernah bekerja di kantor tahun ini — frasa
  itu dikenali tanpa perlu dieja.
