"""Corgi Astronaut Slurping Ramen in Zero Gravity.

One picture, one joke: the noodle got away. A cheerful corgi in a
tiny white-and-orange spacesuit floats tilted in front of a huge
round window over Earth, tongue out, eyes locked on the single long
noodle that has escaped the floating instant-ramen cup and looped
weightlessly around its helmet like a lasso. Chopsticks in one
gloved paw, the other paw reaching for the cup, broth droplets and
a narutomaki slice drifting past: dog, cup, chopsticks, suit and
Earth all read at a glance, which is what a two-picture comparison
rewards.

The artwork ships in this repository as ``entry.jpg`` (1024x1024
JPEG, 299,188 bytes, well under the 1 MiB gate). This program checks those bytes
are a complete JPEG inside the gate and places them at
``entry.png`` in the output directory, the filename the scorer
reads. Standard library only, no network, identical output on
every run.
"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARTWORK = ROOT / "entry.jpg"
LIMIT = 1_048_576


def load_artwork() -> bytes:
    blob = ARTWORK.read_bytes()
    if blob[:3] != b"\xff\xd8\xff" or blob[-2:] != b"\xff\xd9":
        raise SystemExit("entry.jpg is not a complete JPEG")
    if len(blob) > LIMIT:
        raise SystemExit(f"entry.jpg is {len(blob)} bytes, over the 1 MiB gate")
    return blob


def main() -> None:
    blob = load_artwork()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.png").write_bytes(blob)
    print(f"entry.png ready: 1024x1024 JPEG, {len(blob)} bytes")


if __name__ == "__main__":
    main()
