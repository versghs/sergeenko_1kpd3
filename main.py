import random

random.seed(42)
BASE = [random.randint(0, 9999) for _ in range(5000)]

D = sorted(BASE)
for _ in range(50):
    i = random.randint(0, len(D) - 2)
    D[i], D[i + 1] = D[i + 1], D[i]

DATA = {
    "A_random":  BASE.copy(),
    "B_sorted":  sorted(BASE),
    "C_reverse": sorted(BASE, reverse=True),
    "D_nearly":  D,
    "E_dups":    [random.randint(0, 49) for _ in range(5000)],
}


#базовая
def bubble_sort(a):
    a = a.copy()
    b = len(a)
    cmp_count = 0
    swap_count = 0

    for i in range(b - 1):
        for j in range(b - 1 - i):
            cmp_count = cmp_count + 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count = swap_count + 1

    return a, cmp_count, swap_count


#Модификация 1
def bubble_sort_flag(a):
    a = a.copy()
    b = len(a)
    cmp_count = 0
    swap_count = 0

    for i in range(b - 1):
        swapped = False
        for j in range(b - 1 - i):
            cmp_count = cmp_count + 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count = swap_count + 1
                swapped = True
        if swapped == False:
            break

    return a, cmp_count, swap_count


#Модификация 2
def bubble_sort_bound(a):
    a = a.copy()
    b = len(a)
    cmp_count = 0
    swap_count = 0
    end = b - 1

    while end > 0:
        last_swap = 0
        for j in range(end):
            cmp_count = cmp_count + 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count = swap_count + 1
                last_swap = j
        end = last_swap

    return a, cmp_count, swap_count


#Проверка корректности
print("Проверка корректности:")
for name in DATA:
    res, cmp_c, swap_c = bubble_sort(DATA[name])
    ok = (res == sorted(DATA[name]))
    print(name, "корректно:", ok, "сравнений:", cmp_c, "обменов:", swap_c)


#Сравнение сортировок
print()
print("Сравнение сортировок:")
for name in DATA:
    print()
    print("Набор:", name)

    res, cmp_c, swap_c = bubble_sort(DATA[name])
    print("базовая:сравнений:", cmp_c, "обменов:", swap_c)

    res2, cmp_c, swap_c = bubble_sort_flag(DATA[name])
    print("флаг:сравнений:", cmp_c, "обменов:", swap_c)

    res3, cmp_c, swap_c = bubble_sort_bound(DATA[name])
    print("граница:сравнений:", cmp_c, "обменов:", swap_c)