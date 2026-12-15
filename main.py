import os

ENTRY = (
    "FACE LOCK (verbatim): 'Mara Venn, 34, oval face, eyes 1 eye-width apart, straight brows, "
    "narrow nose, full lower lip, olive skin #B07A52, mole left cheek, black bob, fringe at brow "
    "line, gold hoops; photoreal editorial, teal-amber palette, window key left, warm rim right, "
    "5200K.' Formula: [FACE LOCK] + [scene] + [outfit] + [pose] + [framing] + [background] + "
    "'same identity/face/mole/hairstyle, natural skin, no beauty filter.' Defaults: charcoal "
    "turtleneck, chin level, waist-up, grey studio. Settings: character ref 0.85, style ref 0.45, "
    "seed 731904, CFG 6, 32 steps, 4:5. Scenes: 1) navy blazer, sunlit café, notebook, 3/4 view; "
    "2) red raincoat, wet London street, over-shoulder, full body; 3) cream knit, library lamp, "
    "reading, close profile. Check pass/fail: mole? fringe? eye spacing? hoops? Fail: character "
    "ref 0.92, repeat FACE LOCK, negative: 'different person, new hairstyle, extra mole, distorted "
    "face, blur.' Edit scene slots only, never identity."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
