"""One Image: A Friendly Robot Trying to Bake Bread.

Entry for the make.fun one-image bounty. The artwork lives next to
this file as robot-baking-bread.webp.
"""

import shutil
from pathlib import Path

IMAGE = Path(__file__).with_name("robot-baking-bread.webp")
ENTRY_PNG = Path(__file__).with_name("entry.png")
OUTPUT = Path("/output/entry.png")


def describe() -> str:
    size_kb = IMAGE.stat().st_size / 1024
    return f"Artwork: {IMAGE.name} ({size_kb:.1f} KB)"


def write_output() -> Path:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ENTRY_PNG, OUTPUT)
    return OUTPUT


def main() -> None:
    print("A Friendly Robot Trying to Bake Bread")
    print(describe())
    print("Flour everywhere, but the loaf is rising.")
    print(f"Wrote {write_output()}")


if __name__ == "__main__":
    main()
