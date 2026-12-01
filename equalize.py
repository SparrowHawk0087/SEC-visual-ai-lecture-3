from cumulative import calculate_cumulative_histogram
from contrast import clip


def build_equalization_lut(histogram: list[int]) -> list[int]:
    """Строит LUT (таблицу преобразования яркости) для эквализации."""
    if len(histogram) != 256:
        raise ValueError("Гистограмма должна содержать 256 элементов")

    total_pixels = sum(histogram)
    if total_pixels <= 0:
        raise ValueError("Гистограмма пуста")

    cumulative = calculate_cumulative_histogram(histogram)

    cdf_min = 0
    for value in cumulative:
        if value > 0:
            cdf_min = value
            break

    denominator = total_pixels - cdf_min
    if denominator == 0:
        return list(range(256))

    lut = [0] * 256
    for intensity in range(256):
        new_intensity = (cumulative[intensity] - cdf_min) / denominator * 255
        lut[intensity] = round(clip(new_intensity, 0, 255))

    return lut


def apply_lut(pixels: list[list[int]], lut: list[int]) -> list[list[int]]:
    """Применяет LUT к каждому пикселю изображения."""
    if len(lut) != 256:
        raise ValueError("LUT должна содержать 256 элементов")
    if not pixels or not pixels[0]:
        raise ValueError("Изображение пустое")

    height = len(pixels)
    width = len(pixels[0])
    result = [[0 for _ in range(width)] for _ in range(height)]

    for y in range(height):
        if len(pixels[y]) != width:
            raise ValueError("Некорректная матрица")
        for x in range(width):
            intensity = pixels[y][x]
            if not 0 <= intensity <= 255:
                raise ValueError("Значения яркости должны находиться в диапазоне 0..255")
            result[y][x] = lut[intensity]

    return result
