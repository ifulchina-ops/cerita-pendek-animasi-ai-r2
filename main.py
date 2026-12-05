#!/usr/bin/env python3
"""Entry for make.fun bounty u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.

Writes one short story (1..1000 chars) to /output/entry.txt.
"""

from pathlib import Path

STORY = """Wajah di Balik Layar

Seratus tahun Laras menjadi wayang kulit. Ia menari di balik layar putih, digerakkan tangan yang tak pernah ia lihat. Ia hanya mengenal suara dalang: berat, sabar, seperti hujan di atap seng.

Setiap malam, setelah lampu padam, Laras berlatih menggerakkan lengannya sendiri. Sedikit. Sedikit lagi. Ia ingin berbalik dan melihat wajah yang selama ini memberinya hidup.

Malam itu, angin menggoyang lampu minyak. Bayangan Laras membesar, lalu layar bergetar. Dengan seluruh tenaga, Laras menoleh.

Di balik layar bukan lelaki tua yang ia bayangkan. Seorang anak laki-laki, mungkin sembilan tahun, memegang tangkai Laras dengan dua tangan. Lidahnya menjulur sedikit, berkonsentrasi. Di sampingnya, kursi dalang kosong. Sebuah foto lama bersandar di kaki kursi.

Anak itu berbisik, meniru suara kakeknya: "Dan Laras pun menari..."

Laras tidak lagi ingin melihat wajah. Ia menari malam itu sebaik-baiknya, agar tangan kecil itu percaya bahwa ia bisa."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(STORY, encoding="utf-8")
    print(f"wrote {out} ({len(STORY)} chars)")


if __name__ == "__main__":
    main()
