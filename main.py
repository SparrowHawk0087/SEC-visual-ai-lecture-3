from pathlib import Path

from PIL import Image

from contrast import (
    find_min_max_intensity,
    find_percentile_intensity,
    stretch_contrast,
)
from cumulative import calculate_average_cdf_growth, calculate_cdf, validate_cdf
from equalize import apply_lut, build_equalization_lut
from histogram import calculate_histogram, normalize_histogram
from image_utils import convert_to_grayscale
from output import print_image_info, save_results


BASE_DIR = Path(__file__).resolve().parent
IMAGE_PATH = BASE_DIR / "sheep.png"
RESULT_DIR = BASE_DIR / "result"


def main() -> None:
    """Организует последовательность обработки изображения."""
    if not IMAGE_PATH.exists():
        raise FileNotFoundError(
            f"Изображение не найдено: {IMAGE_PATH}. "
            "Помести sheep.png рядом с main.py."
        )

    with Image.open(IMAGE_PATH) as image:
        # 1. Переводим изображение в оттенки серого.
        _, gray_matrix = convert_to_grayscale(image)

        # 2. Рассчитываем исходную гистограмму и количество пикселей.
        histogram = calculate_histogram(gray_matrix)
        height = len(gray_matrix)
        width = len(gray_matrix[0])
        total_pixels = height * width

        # 3. Рассчитываем нормированную гистограмму и CDF.
        normalized = normalize_histogram(histogram, total_pixels)
        cdf = calculate_cdf(histogram, total_pixels)
        validate_cdf(cdf)

        # 4. Выполняем обычное Min-Max растяжение.
        low, high = find_min_max_intensity(gray_matrix)
        stretched_matrix = stretch_contrast(gray_matrix, low, high)
        stretched_histogram = calculate_histogram(stretched_matrix)

        # 5. Выполняем растяжение по перцентилям.
        percentile_low = find_percentile_intensity(histogram, 2)
        percentile_high = find_percentile_intensity(histogram, 98)
        percentile_matrix = stretch_contrast(
            gray_matrix,
            percentile_low,
            percentile_high,
        )
        percentile_histogram = calculate_histogram(percentile_matrix)

        # 6. Выполняем эквализацию гистограммы.
        lut = build_equalization_lut(histogram)
        equalized_matrix = apply_lut(gray_matrix, lut)
        equalized_histogram = calculate_histogram(equalized_matrix)

        # 7. Выводим исходные характеристики изображения.
        print_image_info(image, gray_matrix, histogram, cdf)

    print("\n========== РЕЗУЛЬТАТЫ ОБРАБОТКИ ==========")
    print(f"Min-Max: {low} - {high}")
    print(f"Перцентили: {percentile_low} - {percentile_high}")

    # 8. Сохраняем обработанные изображения и графики.
    save_results(
        RESULT_DIR,
        gray_matrix,
        histogram,
        normalized,
        cdf,
        stretched_matrix,
        stretched_histogram,
        percentile_matrix,
        percentile_histogram,
        equalized_matrix,
        equalized_histogram,
    )

    # 9. Сравниваем средний прирост CDF на выбранных интервалах.
    print("\n========== АНАЛИЗ CDF ==========")
    for start, end in [(160, 192), (200, 210)]:
        growth = calculate_average_cdf_growth(cdf, start, end)
        print(f"{start}-{end}: {growth:.6f}")

    print("\nОбработка завершена!")


if __name__ == "__main__":
    main()
