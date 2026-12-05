"""Write a short Indonesian story fit for an AI animation.

Running this program produces /output/entry.txt with a cerita pendek about
Rani, who takes over her father Pak Darman's coffee stall when his lamp
goes out — and from that night on, the stall's lamp never goes dark again,
because now two keepers light it.
"""

import os

STORY = (
    "Di ujung gang, ada warung kopi milik Pak Darman yang lampunya selalu "
    "menyala sampai subuh. Suatu malam, lampu itu padam. Anaknya, Rani, "
    "menemukan ayahnya tertidur di meja, dengan secangkir kopi yang sudah "
    "dingin. \"Ayah capek, Nak,\" katanya. Keesokan harinya, Rani membuka "
    "warung itu sendiri. Ia menyeduh kopi pertama dalam hidupnya, tangannya "
    "gemetar, dan pelanggan pertama tersenyum: \"Rasanya seperti ayahmu.\" "
    "Sejak malam itu, lampu warung tak pernah padam lagi — karena kini ada "
    "dua penjaga yang menyalakannya."
)


def main() -> None:
    text = STORY.strip() + "\n"
    if not 1 <= len(text.strip()) <= 1000:
        raise ValueError("story must be 1-1000 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text.strip())} characters)")


if __name__ == "__main__":
    main()
