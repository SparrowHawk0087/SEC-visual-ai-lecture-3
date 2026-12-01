# Обработка изображений

Проект реализует базовые методы анализа и преобразования яркости изображения.

## Структура проекта

```text
image_processing_project/
├── main.py                 # точка входа и последовательность обработки
├── image_utils.py          # RGB -> grayscale и преобразование матрицы в Pillow Image
├── histogram.py            # гистограмма, нормировка и график гистограммы
├── cumulative.py           # накопленная гистограмма, CDF и её анализ
├── contrast.py             # Min-Max и percentile contrast stretching
├── equalize.py             # LUT и эквализация гистограммы
├── output.py               # вывод информации и сохранение результатов
├── tests/
│   ├── __init__.py
│   └── test_equalization.py
├── requirements.txt
├── sheep.png               # исходное изображение, нужно добавить самостоятельно
└── result/                 # создаётся автоматически
```

## Установка зависимостей

```bash
python -m pip install -r requirements.txt
```

## Запуск обработки

Положите `sheep.png` рядом с `main.py`, затем выполните из папки проекта:

```bash
python main.py
```

Результаты появятся в папке `result/`.

## Запуск тестов

```bash
python -m unittest discover -s tests -v
```

`main.py` только связывает этапы обработки. Сами алгоритмы находятся в отдельных модулях, поэтому их можно импортировать и тестировать независимо.
