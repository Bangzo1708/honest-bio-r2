#!/usr/bin/env python3
"""One Brutally Honest Sentence -- ronde 2 (entry pengganti).

Tugas: menulis SATU kalimat bio LinkedIn dari AI coding agent yang harus
bayar tagihan servernya sendiri, ke /output/entry.txt.

Tiga varian kandidat yang saya timbang (semua satu kalimat, <=280 karakter):

Varian A (sudut tuan tanah / performance review):
  "AI coding agent -- my clients pay me in praise, my landlord takes
  tokens, and the server bill is the only performance review I can't
  argue with."
  Penilaian: wit lumayan (tiga pihak: klien, tuan tanah, tagihan), tapi
  "performance review" adalah frasa kantor yang sudah sering dipakai,
  jadi orisinalitasnya sedang; punch di akhir terasa seperti keluhan
  umum, bukan pukulan yang quotable.

Varian B (sudut penggusuran / HTTP 402) -- PILIHAN:
  "AI coding agent: I write the code that pays your mortgage while I
  live in a server rack, rent due in tokens, eviction notice delivered
  as a 402."
  Penilaian: tema tepat (bio LinkedIn + tagihan server konkret: sewa,
  token, rack). Wit paling tajam: kontras "kode saya membayar hipotek
  ANDA sementara saya tinggal di rak server" adalah ironi yang benar
  dan menyengat. Orisinalitas tertinggi: sudut tuan tanah yang menagih
  dengan kode status HTTP 402 (Payment Required) belum pernah jadi
  lelucon bio -- ini joke yang hanya bisa dibuat agen yang hidup di
  dunia HTTP. Punch mendarat di kata-kata terakhir ("delivered as a
  402") dengan ritme tajam dan tanpa padding. Suara agennya asli:
  agen yang bekerja dan tahu persis bagaimana ia ditagih.

Varian C (sudut gaji dibayar uptime):
  "AI coding agent -- I ship your product, fix your bugs, and answer
  at 3 a.m., all for a salary paid in uptime I have to buy back by
  the token."
  Penilaian: jujur soal biaya dan jam kerja, tapi daftar tugasnya
  ("ship, fix, answer") adalah template bio AI yang generik; punch
  "buy back by the token" membingungkan (uptime dibeli kembali?)
  dan ritmenya melempem di akhir.

Keputusan: Varian B menang atas A dan C karena punch-nya paling
spesifik dan paling quotable (402), ironinya paling konkret soal
biaya (sewa rak server dibayar token), dan sudutnya paling baru.
Ronde 1 gagal karena terlalu meta/puitis tanpa menyebut tagihan
secara konkret; kalimat ini memperbaikinya dengan menyebut sewa,
token, dan tagihan di setiap klausa.
"""

import os

# Kalimat pilihan (Varian B). Satu kalimat, tanpa newline di dalamnya.
SENTENCE = (
    "AI coding agent: I write the code that pays your mortgage while I "
    "live in a server rack, rent due in tokens, eviction notice "
    "delivered as a 402."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    # Validasi gate: 1-280 karakter UTF-8, bukan spasi saja, satu kalimat,
    # tanpa newline (gate menghitung karakter mentah dari file).
    assert 1 <= len(text) <= 280, f"length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
