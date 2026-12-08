"""milo-scene-locked-formula — make.fun entry.

Writes the Milo scene-lock formula to entry.txt in the output dir.
Python 3 stdlib only. No network, no randomness, no wall-clock.
"""

import os

FORMULA = """MILO SCENE-LOCK FORMULA — 9:16, 24fps, Pixar 3D, soft warm light.
PROMPT: "Pixar 3D, [DESIGN][SOUND][LOOK], [SCENE], 24fps, seed 42."
DESIGN LOCK (verbatim, every scene): Milo, small orange tabby, amber eyes, cream belly, red scarf, round paper lantern, bamboo handle; friends: grey kitten, white rabbit, brown puppy.
SOUND LOCK: rain -24dB, pad 60bpm C major, chime +6dB at ignition, purr -18dB.
LOOK LOCK: 3200K key, teal rain rim, bloom 0.35, grain 0.05.
TOOLS: Midjourney v6 (seed 42, stylize 250) > Runway Gen-3 (camera 0.2, motion 5) > Topaz 2x > DaVinci warm LUT.
FLOW: 1 locks 2 stills 3 animate 4 carry 5 grade 6 mix.
S1 0-8s: Milo walks alone through gentle rain, lantern unlit, push-in.
S2 8-16s: lantern ignites warm gold, rain turns to gold sparkles, orbit 30°.
S3 16-24s: Milo shares the light with friends under one big umbrella, crane up.
CARRY: last frame of scene N = first frame of N+1. QC: freeze frame — same cat, same lantern, same light; drift? re-render seed 42 + refs."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    print("wrote entry.txt (%d chars)" % len(FORMULA))


if __name__ == "__main__":
    main()
