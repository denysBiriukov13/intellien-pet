"""Assemble a v1 or v2 ChatGPT Pet atlas from transparent cell PNGs."""
from pathlib import Path
import argparse

from PIL import Image

CELL_SIZE = (192, 208)
FRAME_COUNTS = (6, 8, 8, 4, 5, 8, 6, 6, 6)


V2_FRAME_COUNTS = FRAME_COUNTS + (8, 8)


def _paste_frame(sheet: Image.Image, path: Path, row: int, column: int) -> None:
    with Image.open(path) as image:
        if image.format != "PNG" or image.size != CELL_SIZE or "A" not in image.getbands():
            raise ValueError(f"{path.name}: expected a 192 × 208 PNG with alpha")
        if image.getchannel("A").getbbox() is None:
            raise ValueError(f"{path.name}: empty required frame")
        sheet.paste(image, (column * CELL_SIZE[0], row * CELL_SIZE[1]))


def assemble(source: Path, layout: str = "v1") -> Image.Image:
    """Return an RGBA atlas. Reject missing, empty, or incorrectly sized frames."""
    if layout not in {"v1", "v2"}:
        raise ValueError("layout must be v1 or v2")
    counts = FRAME_COUNTS if layout == "v1" else V2_FRAME_COUNTS
    width, height = CELL_SIZE
    sheet = Image.new("RGBA", (8 * width, len(counts) * height))
    for row, count in enumerate(counts):
        for column in range(count):
            _paste_frame(sheet, source / f"{row:02d}-{column:02d}.png", row, column)
    neutral = source / "00-06.png"
    if layout == "v2" and neutral.is_file():
        _paste_frame(sheet, neutral, 0, 6)
    return sheet


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frames", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--layout", choices=("v1", "v2"), default="v1")
    args = parser.parse_args()
    if args.output.suffix.lower() not in {".png", ".webp"}:
        parser.error("output must end in .png or .webp")
    if args.output.exists():
        parser.error("output already exists; choose a new filename")
    try:
        sheet = assemble(args.frames, args.layout)
        options = {"lossless": True} if args.output.suffix.lower() == ".webp" else {}
        sheet.save(args.output, **options)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
