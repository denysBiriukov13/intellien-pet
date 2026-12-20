from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from PIL import Image
from build_atlas import CELL_SIZE, FRAME_COUNTS, V2_FRAME_COUNTS, assemble

class AtlasTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for row, count in enumerate(V2_FRAME_COUNTS):
            for col in range(count):
                self.frame(row, col)

    def frame(self, row, col, blank=False):
        cell = Image.new("RGBA", CELL_SIZE)
        if not blank:
            cell.putpixel((12, 13), (row + 20, col + 20, 5, 255))
        cell.save(self.root / f"{row:02d}-{col:02d}.png")

    def test_v1_default_and_unused_cells(self):
        atlas = assemble(self.root)
        self.assertEqual(atlas.size, (1536, 1872))
        for row, count in enumerate(FRAME_COUNTS):
            for col in range(8):
                actual = atlas.getpixel((col * 192 + 12, row * 208 + 13))
                self.assertEqual(actual, (row+20, col+20, 5, 255) if col < count else (0,0,0,0))

    def test_v2_registered_layout_and_neutral(self):
        self.assertEqual(assemble(self.root, "v2").getpixel((6 * 192 + 12, 13)), (0,0,0,0))
        self.frame(0, 6)
        atlas = assemble(self.root, "v2")
        self.assertEqual(atlas.size, (1536, 2288))
        self.assertEqual(atlas.getpixel((6 * 192 + 12, 13)), (20, 26, 5, 255))
        self.assertEqual(atlas.getpixel((7 * 192 + 12, 10 * 208 + 13)), (30, 27, 5, 255))
        self.assertEqual(atlas.getpixel((7 * 192 + 12, 13)), (0,0,0,0))

    def test_missing_direction(self):
        (self.root / "10-07.png").unlink()
        with self.assertRaises(FileNotFoundError):
            assemble(self.root, "v2")

    def test_empty_required_cell(self):
        self.frame(4, 0, blank=True)
        with self.assertRaisesRegex(ValueError, "empty required"):
            assemble(self.root)

    def test_invalid_layout(self):
        with self.assertRaises(ValueError):
            assemble(self.root, "v9")

if __name__ == "__main__":
    unittest.main()
