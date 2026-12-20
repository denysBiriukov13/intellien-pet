"""Assemble an 8-column, nine-row ChatGPT Pet atlas from transparent PNGs."""
from pathlib import Path
import argparse

from PIL import Image

CELL_SIZE = (192, 208)
FRAME_COUNTS = (6, 8, 8, 4, 5, 8, 6, 6, 6)


def assemble(source: Path) -> Image.Image:
    """Return an RGBA atlas. Reject missing, empty, or incorrectly sized frames."""
    width, height = CELL_SIZE
    sheet = Image.new("RGBA", (8 * width, len(FRAME_COUNTS) * height))
    for row, count in enumerate(FRAME_COUNTS):
        for column in range(count):
            path = source / f"{row:02d}-{column:02d}.png"
            with Image.open(path) as image:
                if image.size != CELL_SIZE or "A" not in image.getbands():
                    raise ValueError(f"{path.name}: expected a 192 × 208 RGBA PNG")
                if image.getchannel("A").getbbox() is None:
                    raise ValueError(f"{path.name}: empty required frame")
                sheet.paste(image, (column * width, row * height))
    return sheet


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frames", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.suffix.lower() not in {".png", ".webp"}:
        parser.error("output must end in .png or .webp")
    if args.output.exists():
        parser.error("output already exists; choose a new filename")
    try:
        sheet = assemble(args.frames)
        options = {"lossless": True} if args.output.suffix.lower() == ".webp" else {}
        sheet.save(args.output, **options)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
