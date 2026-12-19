"""Entry image for: One Image: A Friendly Robot Trying to Bake Bread."""
import shutil
from pathlib import Path

IMAGE = Path(__file__).with_name("robot-baking-bread.webp")

def main() -> None:
    output = Path("output.webp")
    shutil.copyfile(IMAGE, output)
    print(output)

if __name__ == "__main__":
    main()
