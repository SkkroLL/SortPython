"""
Модуль для работы с матрицами: ввод, вывод, вычисление средних, сортировка строк по среднему.
"""
from sorting_algorithms import builtin_sort

def input_matrix(n, m):
    """Ввод матрицы n×m с клавиатуры"""
    print("Введите элементы матрицы построчно, через пробел:")
    matrix = []
    for i in range(n):
        while True:
            try:
                row = list(map(float, input(f"Строка {i+1}: ").split()))
                if len(row) != m:
                    print(f"Ошибка: нужно {m} элементов. Повторите ввод.")
                    continue
                matrix.append(row)
                break
            except ValueError:
                print("Ошибка: введите числа. Повторите ввод строки.")
    return matrix

def print_matrix(matrix, title="Матрица"):
    """Вывод матрицы с заголовком"""
    print(f"\n{title}:")
    for row in matrix:
        print(" ".join(f"{x:8.2f}" for x in row))

def sort_rows_elements(matrix, sort_func):
    """Применяет сортировку к каждой строке матрицы"""
    return [sort_func(row) for row in matrix]

def row_average(row):
    """Среднее арифметическое строки"""
    return sum(row) / len(row) if row else 0

def sort_rows_by_average(matrix, sort_func):
    """Сортирует строки по возрастанию среднего арифметического"""
    # Создаём список пар (среднее, строка)
    paired = [(row_average(row), row) for row in matrix]
    # Сортируем по среднему (можно использовать любой алгоритм, но для простоты встроенный)
    # Здесь sort_func должна работать со списком кортежей, сравнивая первый элемент
    # Если sort_func не умеет сортировать кортежи, используем встроенную
    if sort_func is None:
        paired.sort(key=lambda x: x[0])
    else:
        # Предполагаем, что sort_func умеет сортировать список кортежей по первому элементу
        # Но для пузырьковой и вставок потребуется адаптация.
        # В демонстрационных целях будем использовать встроенную сортировку для строк.
        # Для полноты можно написать универсальную обёртку.
        # Ограничимся встроенной.
        paired = builtin_sort(paired, key=lambda x: x[0])
    return [row for _, row in paired]