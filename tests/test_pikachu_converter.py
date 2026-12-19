import importlib.util
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "tools" / "convert_codex_pet_p4.py"
SPEC = importlib.util.spec_from_file_location("pikachu_converter", MODULE)
assert SPEC and SPEC.loader
converter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(converter)


class PikachuConverterTests(unittest.TestCase):
    def test_frame_contract_has_57_real_animation_frames(self):
        self.assertEqual(len(converter.FRAME_SPECS), 57)
        self.assertEqual(converter.FRAME_SPECS[0], ("IDLE_0", 0, 0))
        self.assertEqual(converter.FRAME_SPECS[-1], ("REVIEW_5", 8, 5))

    def test_rgb565_primary_colours(self):
        self.assertEqual(converter.rgb565(255, 0, 0), 0xF800)
        self.assertEqual(converter.rgb565(0, 255, 0), 0x07E0)
        self.assertEqual(converter.rgb565(0, 0, 255), 0x001F)

    def test_rgb565a8_planes_are_contiguous(self):
        rgba = bytes((255, 0, 0, 0x11, 0, 255, 0, 0xEE))
        self.assertEqual(
            converter.rgb565a8_map(rgba),
            bytes((0x00, 0xF8, 0xE0, 0x07, 0x11, 0xEE)),
        )

    def test_firmware_table_is_57_real_plus_16_idle_aliases(self):
        descriptors = [f"&frame_{i}" for i in range(len(converter.FRAME_SPECS))]
        table = descriptors + ["&pet_idle_0"] * converter.MISSING_LOOK_COUNT
        self.assertEqual(len(table), converter.FIRMWARE_FRAME_COUNT)
        self.assertEqual(table[56], descriptors[56])
        self.assertEqual(table[57:], ["&pet_idle_0"] * 16)


if __name__ == "__main__":
    unittest.main()
