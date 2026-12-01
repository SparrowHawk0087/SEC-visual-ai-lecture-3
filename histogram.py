from pathlib import Path

import matplotlib.pyplot as plt


def calculate_histogram(pixels: list[list[int]]) -> list[int]:
    """Вычисляет гистограмму яркости изображения (256 значений)."""
    if not pixels or not pixels[0]:
        raise ValueError("Изображение не может быть пустым.")

    height = len(pixels)
    width = len(pixels[0])
    histogram = [0] * 256

    for y in range(height):
        if len(pixels[y]) != width:
            raise ValueError("Все строки изображения должны иметь одинаковую ширину.")

        for x in range(width):
            intensity = pixels[y][x]

            if not isinstance(intensity, int):
                raise ValueError("Значения яркости должны быть целыми числами.")
            if not 0 <= intensity <= 255:
                raise ValueError("Значения яркости должны быть в диапазоне от 0 до 255.")

            histogram[intensity] += 1

    return histogram


def find_most_frequent_intensity(histogram: list[int]) -> int:
    """Находит наиболее частую яркость; при равенстве выбирает меньшую."""
    if len(histogram) != 256:
        raise ValueError("Гистограмма должна содержать 256 элементов.")

    max_frequency = 0
    most_frequent_intensity = -1

    for intensity, frequency in enumerate(histogram):
        if frequency > max_frequency:
            max_frequency = frequency
            most_frequent_intensity = intensity

    if most_frequent_intensity == -1:
        raise ValueError("Гистограмма не содержит пикселей.")

    return most_frequent_intensity


def normalize_histogram(histogram: list[int], total_pixels: int) -> list[float]:
    """Нормирует гистограмму: возвращает долю пикселей каждого уровня."""
    if total_pixels <= 0:
        raise ValueError("Общее количество пикселей должно быть положительным.")
    if sum(histogram) != total_pixels:
        raise ValueError("Сумма гистограммы не совпадает с общим количеством пикселей.")

    return [frequency / total_pixels for frequency in histogram]


def plot_histogram(
    histogram: list[int] | list[float],
    title: str,
    ylabel: str,
    output_path: Path,
) -> None:
    """Строит и сохраняет график гистограммы."""
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(range(len(histogram)), histogram, linewidth=1)

    ax.set_title(title)
    ax.set_xlabel("Значение яркости")
    ax.set_ylabel(ylabel)
    ax.set_xlim(0, 255)
    ax.set_xticks(range(0, 256, 32))
    ax.grid(alpha=0.2)

    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
