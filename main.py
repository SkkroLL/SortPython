"""
Главный модуль, выполняющий интеграцию и сравнение эффективности.
"""
import time
from sorting_algorithms import bubble_sort, insertion_sort, quick_sort, builtin_sort, measure_time
from matrix_utils import input_matrix, print_matrix, sort_rows_elements, sort_rows_by_average

def main():
    while True:
        try:
            n = int(input("Введите количество строк n: "))
            m = int(input("Введите количество столбцов m: "))
            if n > 0 and m > 0:
                break
            else:
                print("Размеры должны быть положительными.")
        except ValueError:
            print("Ошибка: введите целые числа.")

    # Ввод матрицы
    original = input_matrix(n, m)
    print_matrix(original, "Исходная матрица")

    # Список методов сортировки для строк
    sort_methods = [
        ("Пузырьковая", bubble_sort),
        ("Вставками", insertion_sort),
        ("Быстрая", quick_sort),
        ("Встроенная", builtin_sort)
    ]

    results = {}

    # Для каждого метода сортируем строки, замеряем время
    for name, method in sort_methods:
        # Копируем исходную матрицу
        matrix_copy = [row[:] for row in original]
        start = time.perf_counter()
        sorted_rows = sort_rows_elements(matrix_copy, method)
        elapsed = time.perf_counter() - start
        results[name] = elapsed
        print(f"\nСортировка строк методом {name} заняла {elapsed:.6f} секунд")
        # Выводим промежуточный результат только для первого метода
        if name == sort_methods[0][0]:
            print_matrix(sorted_rows, "После сортировки элементов в строках (первый метод)")

        # Теперь сортируем строки по среднему (используем встроенную сортировку)
        start2 = time.perf_counter()
        final = sort_rows_by_average(sorted_rows, None)  # None - используем встроенную
        elapsed2 = time.perf_counter() - start2
        # Результат финальный для данного метода будет одинаков, но время разное
        # Выведем его только один раз
        if name == sort_methods[0][0]:
            print_matrix(final, "После сортировки строк по среднему")

    # Сравнительная таблица
    print("\n" + "="*50)
    print("Сравнение времени сортировки строк:")
    for name, time_val in results.items():
        print(f"{name:15} : {time_val:.6f} сек")
    print("="*50)

if __name__ == "__main__":
    main()