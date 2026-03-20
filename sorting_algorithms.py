"""
Модуль с реализациями различных алгоритмов сортировки
Каждая функция принимает список и возвращает новый отсортированный список
"""
import time

def bubble_sort(arr):
    """Пузырьковая сортировка"""
    a = arr.copy()
    n = len(a)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def insertion_sort(arr):
    """Сортировка вставками"""
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def quick_sort(arr):
    """Быстрая сортировка"""
    if len(arr) <= 1:
        return arr.copy()
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

def builtin_sort(arr):
    """Встроенная сортировка Python"""
    return sorted(arr)

def measure_time(sort_func, arr, repeats=5):
    """Замер среднего времени выполнения сортировки"""
    total = 0
    for _ in range(repeats):
        start = time.perf_counter()
        sort_func(arr)
        end = time.perf_counter()
        total += (end - start)
    return total / repeats