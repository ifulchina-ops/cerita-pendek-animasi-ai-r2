#!/usr/bin/env python3
"""Entry for make.fun bounty u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.

Writes one short story (1..1000 chars) to /output/entry.txt.
"""

from pathlib import Path

STORY = """Warna yang Pulang

Suatu pagi, desa Rara kehilangan warnanya. Laut kelabu, daun kelabu, pita merah Rara tinggal garis pucat. Ibu menatap kebayanya yang kelabu dan diam.

Di laci, Rara menemukan kuas neneknya dan tiga kaleng cat: kuning, biru, merah. Ia mengecat bunga matahari di pagar jadi kuning menyala, dan pitanya berubah putih.

Rara terus mengecat. Ia mengecat laut jadi biru, dan gaunnya memudar. Ia mengecat kebaya ibu jadi merah, dan bibirnya pucat. Setiap warna yang ia berikan ke desa, desa mengambilnya dari tubuhnya.

Sore itu desa berwarna lagi, tapi Rara kelabu di depan cermin, seperti foto lama. Ia tersenyum kecil. "Tidak apa-apa," katanya. "Desaku sudah pulang."

Lalu ibu menyentuh pipinya, jarinya berbalur merah. Nelayan tua menempelkan biru ke gaunnya, anak-anak kuning ke pitanya. Satu-satu warna kembali ke tubuh Rara, dari tangan orang-orang yang ia warnai.

Malam itu, dari bukit, desa menyala seperti lukisan baru selesai. Di tengahnya, Rara paling terang.
"""


def main() -> None:
    text = STORY.strip()
    assert 1 <= len(text) <= 1000, f"story length {len(text)} outside 1..1000"
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
