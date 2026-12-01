import unittest

from equalize import apply_lut, build_equalization_lut
from histogram import calculate_histogram


class TestEqualization(unittest.TestCase):
    def test_equalization(self):
        """Проверяет LUT и эквализацию небольшой матрицы."""
        pixels = [
            [1, 1, 1, 2],
            [2, 3, 3, 3],
        ]

        histogram = calculate_histogram(pixels)
        lut = build_equalization_lut(histogram)
        result = apply_lut(pixels, lut)

        self.assertEqual(lut[1], 0)
        self.assertEqual(lut[2], 102)
        self.assertEqual(lut[3], 255)
        self.assertEqual(
            result,
            [
                [0, 0, 0, 102],
                [102, 255, 255, 255],
            ],
        )

    def test_equalization_single_intensity(self):
        """Проверяет поведение LUT при единственной яркости."""
        histogram = [0] * 256
        histogram[120] = 100

        lut = build_equalization_lut(histogram)

        self.assertEqual(lut, list(range(256)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
