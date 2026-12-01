from pathlib import Path

import matplotlib.pyplot as plt


def calculate_cumulative_histogram(histogram: list[int]) -> list[int]:
    """Вычисляет накопленную гистограмму."""
    if not histogram:
        raise ValueError("Гистограмма не должна быть пустой")

    cumulative_histogram = []
    running_sum = 0

    for frequency in histogram:
        if not isinstance(frequency, int):
            raise TypeError("Частоты должны быть целыми числами")
        if frequency < 0:
            raise ValueError("Частота не может быть отрицательной")

        running_sum += frequency
        cumulative_histogram.append(running_sum)

    return cumulative_histogram


def calculate_cdf(histogram: list[int], total_pixels: int) -> list[float]:
    """Вычисляет CDF — нормированную накопленную гистограмму."""
    if total_pixels <= 0:
        raise ValueError("Общее количество пикселей должно быть положительным.")
    if sum(histogram) != total_pixels:
        raise ValueError("Сумма гистограммы не совпадает с общим количеством пикселей.")

    cumulative_histogram = calculate_cumulative_histogram(histogram)
    return [value / total_pixels for value in cumulative_histogram]


def validate_cdf(cdf: list[float]) -> None:
    """Проверяет диапазон, монотонность и последнее значение CDF."""
    if not cdf:
        raise ValueError("CDF не должна быть пустой")

    for i, value in enumerate(cdf):
        if not 0.0 <= value <= 1.0:
            raise ValueError("Значения CDF должны находиться в [0, 1]")
        if i > 0 and value < cdf[i - 1]:
            raise ValueError("CDF должна быть неубывающей")

    if abs(cdf[-1] - 1.0) > 1e-12:
        raise ValueError("Последнее значение CDF должно быть равно 1")


def find_cdf_min(cdf: list[float]) -> float:
    """Находит первое ненулевое значение CDF."""
    for value in cdf:
        if value > 0:
            return value

    raise ValueError("CDF не содержит ненулевых значений")


def find_first_nonzero_intensity(cdf: list[float]) -> int:
    """Возвращает минимальную яркость, для которой CDF больше нуля."""
    for intensity, value in enumerate(cdf):
        if value > 0:
            return intensity

    raise ValueError("CDF не содержит ненулевых значений")


def plot_cdf(cdf: list[float], output_path: Path) -> None:
    """Строит и сохраняет график функции распределения яркости."""
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(range(len(cdf)), cdf, linewidth=1.5)

    ax.set_title("Cumulative Distribution Function")
    ax.set_xlabel("Значение яркости")
    ax.set_ylabel("Накопленная доля пикселей")
    ax.set_xlim(0, 255)
    ax.set_ylim(0, 1.05)
    ax.set_xticks(range(0, 256, 32))
    ax.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax.grid(alpha=0.2)

    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def calculate_average_cdf_growth(cdf: list[float], start: int, end: int) -> float:
    """Вычисляет средний прирост CDF на включительном диапазоне яркостей."""
    if start < 0 or end >= len(cdf) or start > end:
        raise ValueError("Некорректный диапазон")

    previous = cdf[start - 1] if start > 0 else 0.0
    return (cdf[end] - previous) / (end - start + 1)
