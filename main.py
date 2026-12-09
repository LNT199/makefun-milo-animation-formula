"""Scene-Locked: The Milo Animation Formula — entry writer.

Writes the scene-locked animation formula for Milo the Orange Cat
and the Rain Lantern to entry.txt: one linocut character plate,
one sound stem rendered once, six scenes cut to that stem.
"""

import os

LINES = [
    "Linocut Rain: Milo the Orange Cat and the Rain Lantern",
    "MILO(plate milo-lino): linocut ginger #D96C2E, head:body 1:2, 4 ink bars, cream bib/paws #F6EBD8, nicked LEFT ear, #E8A020 eyes, indigo collar+bell; lantern ribbed paper #FFB347. NEG: 3D, photoreal, ear swap, extra toes.",
    "SOUND FIRST: render one 30s stem, never re-cut: rain -18LUFS unbroken, 174Hz F3 hum -26>-16 as glow rises, 66BPM Am music-box+felt piano, VO 2 lines; master -14LUFS/-1dBTP. Picture is cut TO the stem.",
    "FLOW: MJ linocut sheet --cref milo-lino --cw 100 seed 7310>Pika 2.2 i2v 5s 24fps first=last, motion 3>Topaz 2x>Resolve grain 14%.",
    "LOOK: 16:9 24fps, indigo #16233D rain vs amber glow, glow is the only key light.",
    "QC: ear/bars/bell per frame, glow±5%, hum±1.5dB; fail>seed+1, motion-1.",
    "TPL:[MILO]+[SCENE]+[CAM]+[GLOW]+[SOUND]",
    "S1 street 24mm 0% rain-18; S2 awning 35mm 20% hum-26; S3 alley 50mm 45% hum-22; S4 bridge 28mm 65% rain-15; S5 stoop 35mm 85% hum-18; S6 dawn 50mm crane 100% rain-22",
]

ENTRY = "\n".join(LINES)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print("chars:", len(ENTRY))

if __name__ == "__main__":
    main()
