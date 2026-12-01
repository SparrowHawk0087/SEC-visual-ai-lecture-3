from pathlib import Path

from PIL import Image

from contrast import find_min_max_intensity
from cumulative import find_first_nonzero_intensity, plot_cdf
from histogram import find_most_frequent_intensity, plot_histogram
from image_utils import matrix_to_grayscale_image


def print_image_info(
    image: Image.Image,
    pixels: list[list[int]],
    histogram: list[int],
    cdf: list[float],
) -> None:
    """Выводит общую информацию об изображении и анализе яркости."""
    height = len(pixels)
    width = len(pixels[0])

    min_intensity, max_intensity = find_min_max_intensity(pixels)
    most_frequent = find_most_frequent_intensity(histogram)
    first_intensity = find_first_nonzero_intensity(cdf)

    print("\n========== ИНФОРМАЦИЯ ОБ ИЗОБРАЖЕНИИ ==========")
    print(f"Формат: {image.format}")
    print(f"Размер: {width} x {height}")
    print(f"Цветовая модель исходного изображения: {image.mode}")
    print(f"Количество пикселей: {width * height}")

    print("\n========== АНАЛИЗ ЯРКОСТИ ==========")
    print(f"Минимальная яркость: {min_intensity}")
    print(f"Максимальная яркость: {max_intensity}")
    print(f"Самая частая яркость: {most_frequent}")
    print(f"Первый ненулевой уровень CDF: {first_intensity}")
    print(f"Первое ненулевое значение CDF: {cdf[first_intensity]:.6f}")
    print(f"Пикселей с яркостью <= 100: {cdf[100] * 100:.2f}%")
    print(f"Пикселей с яркостью <= 200: {cdf[200] * 100:.2f}%")
    print(f"Сумма гистограммы: {sum(histogram)}")
    print(f"Последнее значение CDF: {cdf[-1]:.6f}")


def save_image(pixels: list[list[int]], output_path: Path) -> None:
    """Преобразует матрицу яркостей в изображение и сохраняет его."""
    image = matrix_to_grayscale_image(pixels)
    image.save(output_path)
    print(f"Изображение сохранено: {output_path}")


def save_results(
    result_dir: Path,
    gray_matrix: list[list[int]],
    histogram: list[int],
    normalized_histogram: list[float],
    cdf: list[float],
    stretched_matrix: list[list[int]],
    stretched_histogram: list[int],
    percentile_matrix: list[list[int]],
    percentile_histogram: list[int],
    equalized_matrix: list[list[int]],
    equalized_histogram: list[int],
) -> None:
    """Сохраняет изображения и графики всех этапов обработки."""
    result_dir.mkdir(parents=True, exist_ok=True)

    save_image(gray_matrix, result_dir / "gray.png")
    save_image(stretched_matrix, result_dir / "contrast_stretched.png")
    save_image(percentile_matrix, result_dir / "contrast_percentile.png")
    save_image(equalized_matrix, result_dir / "equalized.png")

    plot_histogram(
        histogram,
        "Original Histogram",
        "Number of pixels",
        result_dir / "histogram.png",
    )
    plot_histogram(
        normalized_histogram,
        "Normalized Histogram",
        "Probability",
        result_dir / "histogram_normalized.png",
    )
    plot_cdf(cdf, result_dir / "cdf.png")
    plot_histogram(
        stretched_histogram,
        "Histogram After Contrast Stretching",
        "Number of pixels",
        result_dir / "histogram_stretched.png",
    )
    plot_histogram(
        percentile_histogram,
        "Histogram After Percentile Stretching",
        "Number of pixels",
        result_dir / "histogram_percentile.png",
    )
    plot_histogram(
        equalized_histogram,
        "Histogram After Equalization",
        "Number of pixels",
        result_dir / "histogram_equalized.png",
    )

    print("\nВсе результаты успешно сохранены!")
