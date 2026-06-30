import math
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def round_to_hundreds(value):
    if value >= 0:
        return math.floor(value / 100 + 0.5) * 100
    return -math.floor(abs(value) / 100 + 0.5) * 100


def clean_data(data):
    cleaned_data = []

    for value in data:
        if value is None:
            continue

        if not isinstance(value, (int, np.integer)):
            continue

        if value < -10000 or value > 10000:
            continue

        cleaned_data.append(value)

    return cleaned_data


def run_tests(data_series, result_df):
    print()
    print("Тестирование программы SimpleAnalysis")
    print("-------------------------------------")
    print("Количество элементов равно 1000:", len(series) == 1000)
    print("Все значения входят в диапазон от -10000 до 10000:", series.between(-10000, 10000).all())
    print("DataFrame содержит 1000 строк и 3 столбца:", df.shape == (1000, 3))
    print("Столбец 'По возрастанию' отсортирован:", df["По возрастанию"].is_monotonic_increasing)
    print("Столбец 'По убыванию' отсортирован:", df["По убыванию"].is_monotonic_decreasing)
    print("Файл dataframe_full.csv создан:", os.path.exists("dataframe_full.csv"))
    print("Файл line_plot.png создан:", os.path.exists("line_plot.png"))
    print("Файл histogram.png создан:", os.path.exists("histogram.png"))
    print("Файл sorted_plot.png создан:", os.path.exists("sorted_plot.png"))


np.random.seed(42)

numbers = np.random.randint(-10000, 10001, 1000)
clean_numbers = clean_data(numbers)
series = pd.Series(clean_numbers, name="Исходные значения")

min_value = series.min()
max_value = series.max()
sum_value = series.sum()
std_value = series.std(ddof=0)

value_counts = series.value_counts()
repeated_values_count = value_counts[value_counts > 1].count()

print("Результаты анализа набора данных Series")
print("---------------------------------------")
print("Количество элементов:", len(series))
print("Минимальное значение:", min_value)
print("Количество повторяющихся значений:", repeated_values_count)
print("Максимальное значение:", max_value)
print("Сумма чисел:", sum_value)
print("Среднеквадратическое отклонение:", round(std_value, 2))

rounded_series = series.apply(round_to_hundreds)

df = pd.DataFrame({
    "Исходные значения": series,
    "По возрастанию": series.sort_values().reset_index(drop=True),
    "По убыванию": series.sort_values(ascending=False).reset_index(drop=True)
})

df.to_csv("dataframe_full.csv", index=False, sep=";", encoding="utf-8-sig")

print()
print("DataFrame с исходными и отсортированными данными")
print("-----------------------------------------------")
print(df)
print()
print("DataFrame сохранен в файл dataframe_full.csv")
print("Размер DataFrame:", df.shape)
print("Столбец по возрастанию отсортирован:", df["По возрастанию"].is_monotonic_increasing)
print("Столбец по убыванию отсортирован:", df["По убыванию"].is_monotonic_decreasing)

plt.figure(figsize=(12, 6))
plt.plot(series.index, series.values)
plt.title("Линейный график исходных данных")
plt.xlabel("Индекс элемента")
plt.ylabel("Значение")
plt.grid(True)
plt.savefig("line_plot.png", dpi=150, bbox_inches="tight")

plt.figure(figsize=(12, 6))
bins = np.arange(rounded_series.min() - 50, rounded_series.max() + 150, 100)
plt.hist(rounded_series, bins=bins, edgecolor="black")
plt.title("Гистограмма значений, округленных до сотен")
plt.xlabel("Округленное значение")
plt.ylabel("Количество значений")
plt.grid(True)
plt.savefig("histogram.png", dpi=150, bbox_inches="tight")

plt.figure(figsize=(12, 6))
plt.plot(df.index, df["По возрастанию"], label="По возрастанию")
plt.plot(df.index, df["По убыванию"], label="По убыванию")
plt.title("Линейные графики отсортированных значений")
plt.xlabel("Индекс элемента")
plt.ylabel("Значение")
plt.legend()
plt.grid(True)
plt.savefig("sorted_plot.png", dpi=150, bbox_inches="tight")

run_tests(series, df)

plt.show()
