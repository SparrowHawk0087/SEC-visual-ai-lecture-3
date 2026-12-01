from PIL import Image


def convert_to_grayscale(image: Image.Image) -> tuple[Image.Image, list[list[int]]]:
    """Преобразует изображение в оттенки серого вручную.

    Возвращает Pillow-изображение в режиме L и матрицу яркостей.
    """
    rgb_image = image.convert("RGB")
    width, height = rgb_image.size
    rgb_pixels = rgb_image.load()

    gray_image = Image.new("L", (width, height))
    gray_pixels = gray_image.load()

    gray_matrix = [[0 for _ in range(width)] for _ in range(height)]

    for y in range(height):
        for x in range(width):
            r, g, b = rgb_pixels[x, y]
            intensity = round(0.299 * r + 0.587 * g + 0.114 * b)

            gray_matrix[y][x] = intensity
            gray_pixels[x, y] = intensity

    return gray_image, gray_matrix


def matrix_to_grayscale_image(pixels: list[list[int]]) -> Image.Image:
    """Преобразует двумерную матрицу яркостей в Pillow-изображение."""
    if not pixels or not pixels[0]:
        raise ValueError("Изображение не должно быть пустым")

    height = len(pixels)
    width = len(pixels[0])

    image = Image.new("L", (width, height))
    image_pixels = image.load()

    for y in range(height):
        if len(pixels[y]) != width:
            raise ValueError("Все строки изображения должны иметь одинаковую ширину")
        for x in range(width):
            intensity = pixels[y][x]
            if not isinstance(intensity, int) or not 0 <= intensity <= 255:
                raise ValueError("Яркость должна быть целым числом в диапазоне 0..255")
            image_pixels[x, y] = intensity

    return image
