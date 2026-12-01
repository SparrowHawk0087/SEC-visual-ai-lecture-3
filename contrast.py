def find_min_max_intensity(pixels: list[list[int]]) -> tuple[int, int]:
    """Находит минимальную и максимальную яркость матрицы."""
    if not pixels or not pixels[0]:
        raise ValueError("Изображение не должно быть пустым")

    height = len(pixels)
    width = len(pixels[0])
    min_intensity = 255
    max_intensity = 0

    for y in range(height):
        if len(pixels[y]) != width:
            raise ValueError("Некорректная матрица изображения")

        for x in range(width):
            intensity = pixels[y][x]
            min_intensity = min(min_intensity, intensity)
            max_intensity = max(max_intensity, intensity)

    return min_intensity, max_intensity


def clip(value: float, low: int, high: int) -> float:
    """Ограничивает значение заданным диапазоном."""
    if low > high:
        raise ValueError("Некорректный диапазон")
    if value < low:
        return low
    if value > high:
        return high
    return value


def stretch_contrast(pixels: list[list[int]], low: int, high: int) -> list[list[int]]:
    """Выполняет линейное растяжение контраста."""
    if not (0 <= low <= 255 and 0 <= high <= 255):
        raise ValueError("Границы должны находиться в диапазоне 0..255")
    if high < low:
        raise ValueError("Верхняя граница меньше нижней")
    if not pixels or not pixels[0]:
        raise ValueError("Изображение не должно быть пустым")
    if high == low:
        return [row.copy() for row in pixels]

    height = len(pixels)
    width = len(pixels[0])
    result = [[0 for _ in range(width)] for _ in range(height)]

    for y in range(height):
        if len(pixels[y]) != width:
            raise ValueError("Некорректная матрица изображения")
        for x in range(width):
            intensity = pixels[y][x]
            new_intensity = (intensity - low) / (high - low) * 255
            result[y][x] = round(clip(new_intensity, 0, 255))

    return result


def find_percentile_intensity(histogram: list[int], percentile: float) -> int:
    """Находит яркость, соответствующую заданному перцентилю (0..100]."""
    if len(histogram) != 256:
        raise ValueError("Гистограмма должна содержать 256 элементов")
    if not 0 < percentile <= 100:
        raise ValueError("Перцентиль должен находиться в диапазоне (0, 100]")

    total_pixels = sum(histogram)
    if total_pixels == 0:
        raise ValueError("Гистограмма пуста")

    target = total_pixels * percentile / 100
    cumulative = 0

    for intensity, frequency in enumerate(histogram):
        cumulative += frequency
        if cumulative >= target:
            return intensity

    raise ValueError("Не удалось определить перцентиль")
