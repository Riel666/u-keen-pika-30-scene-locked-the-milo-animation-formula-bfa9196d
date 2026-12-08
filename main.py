#!/usr/bin/env python3
"""Write the Milo animation formula to /output/entry.txt.

The formula is "Seed 7, One Cat, One Hum": a prompt template, a character
lock, a sound lock, a concrete workflow and a scene-by-scene application to
Milo the Orange Cat and the Rain Lantern, from the first rainy street to the
lantern's glow. 896 characters, inside the competition gate of 1-1000
characters, plain UTF-8 text, no trailing newline. Python 3, standard
library only, no network.
"""

import os

ENTRY = """MILO FORMULA. CHARACTER LOCK (paste verbatim into every scene prompt): Milo is a small orange tabby, amber eyes, cream belly, red scarf, same proportions, seed 7, same reference frame in every shot. S1 RAINY STREET: Milo shelters under a dripping awning, neon reflections on wet cobbles, rain falling. S2 ALLEY: Milo follows the glow, scarf fluttering, low dolly tracking him. S3 LANTERN: the Rain Lantern hums, warm amber light spreads over the wet street, Milo's paw reaches the glow. SOUND LOCK: same rain loop at -18dB, lantern hum at 120Hz, one soft piano motif, no voiceover, in every scene. WORKFLOW: Kling 2.1 image-to-video, seed 7, CFG 7, 5s clips, first-frame reference lock, negative prompt 'extra limbs, changed coat, different eyes'; grade in DaVinci, teal-blue shadows against amber highlights, 35mm, slow push-in. Check the lock frame by frame; any drift, re-roll that scene only."""

# The entry formula, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
