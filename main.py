#                      Задание №1. 
# Рекурсивные алгоритмы.
# Изучить что такое рекурсивные алгоритмы.

# Рекурсия — это метод решения задач, при котором функция вызывает саму себя с изменёнными аргументами, пока не достигнет базового случая (условия выхода). Она особенно полезна для задач, которые можно разбить на подзадачи того же типа.

#                           1. Основные принципы рекурсии
# 1.1. Два обязательных компонента

# Базовый случай (условие выхода)
# Останавливает рекурсию, предотвращая бесконечные вызовы.
 
# if n == 0: return 1 #(для факториала).

# Рекурсивный случай
# Функция вызывает саму себя с изменёнными аргументами.

# return n * factorial(n - 1).

# 1.2. Пример: Факториал числа

def factorial(n):
    if n == 0:  # Базовый случай
        return 1
    return n * factorial(n - 1)  # Рекурсивный случай
print(factorial(5))  # 120

# Как это работает?
# factorial(5) → 5 * factorial(4) → 5 * 4 * factorial(3) → ... → 5 * 4 * 3 * 2 * 1 * 1 → 120.

#                           2. Классические примеры рекурсивных алгоритмов
# 2.1. Числа Фибоначчи

def fibonacci(n):
    if n <= 1:  # Базовый случай
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
print(fibonacci(7))  # 13 (0, 1, 1, 2, 3, 5, 8, 13)

# 2.2. Сумма цифр числа

def sum_digits(n):
    if n < 10:  # Базовый случай
        return n
    return n % 10 + sum_digits(n // 10)
print(sum_digits(12345))  # 15 (1+2+3+4+5)

# 2.3. Проверка на палиндром

def is_palindrome(s):
    if len(s) <= 1:  # Базовый случай
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])  # Рекурсивный случай
print(is_palindrome("racecar"))  # True

# 2.4. Обход дерева (DFS)

def dfs(node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    print(node)  # Обработка узла
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor, visited)
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}
dfs('A')
# Вывод: A → B → D → E → F → C.

#                              3. Плюсы и минусы рекурсии
 
# 3.1. Преимущества
# ✔ Лаконичный и читаемый код для рекурсивных структур (деревья, графы).
# ✔ Естественное решение для задач типа "разделяй и властвуй".

# 3.2. Недостатки
# ✖ Риск переполнения стека (Stack Overflow) при большой глубине рекурсии.
# ✖ Может быть менее эффективным, чем итеративные решения (например, Фибоначчи).

#                              4. Когда использовать рекурсию?
# Подходит:
# Обработка деревьев (синтаксические анализаторы, AI).
# Алгоритмы типа "разделяй и властвуй" (быстрая сортировка, merge sort).
# Задачи с неопределённой глубиной (парсинг JSON/XML).

# Не подходит:
# Для линейных вычислений (лучше циклы).
# Когда важна производительность (рекурсия может быть медленнее).

#                        5. Оптимизация рекурсии
# 5.1. Мемоизация (кэширование)

from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
# Результат: Устраняет повторные вычисления.

# 5.2. Хвостовая рекурсия (не поддерживается в Python, но полезно знать)

def factorial(n, accumulator=1):
    if n == 0:
        return accumulator
    return factorial(n - 1, accumulator * n)

#                         6. Заключение

# Рекурсия — мощный инструмент, но требует:
#           Чёткого базового случая.
#           Гарантии сходимости (аргументы должны изменяться).
#           Осторожности с производительностью.
# Лучшие учебные задачи для практики:
#           Вычисление НОД (алгоритм Евклида).
#           Ханойские башни.
#           Генерация всех перестановок строки. 





#                      Задание №2. 
# Написать рекурсивные алгоритмы.

# 1. Факториал числа

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)
print(factorial(5))

# 2. Числа Фибоначи

def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)
print(fibonacci(7))

# 3. Сумма цифр числа

def sum_digits(n):
    if n < 10:
        return n 
    return n % 10 + sum_digits(n // 10)
print(sum_digits(12345))

# 4. Возведение в степень

def power(a, b):
    if b == 0:
        return 1
    return a * power(a, b - 1)
print(power(2, 5))

# 5. Палиндром

def palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return palindrome(s[1:-1])
print(palindrome("топот"))

# 6. Обращение строки

def reverse(s):
    if len(s) == 0:
        return s
    return reverse(s[1:]) + s[0]
print(reverse("привет"))

# 7. Поиск в глубину (DFS) для графа

def dfs(draph, node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    print(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["F"],
    "F": []
}
dfs(graph, "A")

#        Итог:
# Каждый код использует рекурсию, где:
#                Базовый случай — условие выхода.
#                Рекурсивный случай — вызов функции с изменёнными аргументами.
#                Работа со структурами данных — строки, числа, графы.