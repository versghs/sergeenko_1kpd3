import random

random.seed(42) #при каждом запуске программы числа будут одинаковые
BASE = [random.randint(0, 9999) for _ in range(5000)] #список из 5000 чисел, от 0 до 9999

D = sorted(BASE)
for _ in range(50):
    i = random.randint(0, len(D) - 2)
    D[i], D[i + 1] = D[i + 1], D[i]

DATA = {
    "A_random":  BASE.copy(), #рандомные числа
    "B_sorted":  sorted(BASE), #отсортированы по возрастанию
    "C_reverse": sorted(BASE, reverse=True), #отсортированы по убыванию
    "D_nearly":  D, #не до конца отсортированы
    "E_dups":    [random.randint(0, 49) for _ in range(5000)], #случайные числа от 0 до 49
}


#базовая
def bubble_sort(a): #определяем функцию bubble,
    a = a.copy() #создаем копию, чтобы не испортить данные
    b = len(a) #len - длина списка
    cmp_count = 0 #число сравнений
    swap_count = 0 #число обменов

    for i in range(b - 1): #внешний цикл; range - генератор после-ти чисел; если b=5, то b-1=4 - самое большое число "всплывет в конец", поэтому не нужно делать ещё один лишний проход.
        for j in range(b - 1 - i): #внутренний цикл, с каждым проходом i становится на один больше, нам нужно сузить границы
            cmp_count = cmp_count + 1 #счетчик сравнений
            if a[j] > a[j + 1]: #сравниваем, если левый больше правого, то порядок нарушен
                a[j], a[j + 1] = a[j + 1], a[j] #делаем обмен
                swap_count = swap_count + 1 #счетчик обменов

    return a, cmp_count, swap_count #выполняет функцию и выводит результат


#Модификация 1
def bubble_sort_flag(a):
    a = a.copy()
    b = len(a)
    cmp_count = 0
    swap_count = 0

    for i in range(b - 1):
        swapped = False #после каждого прохода сбрасывается, показывает был ли обмен или нет
        for j in range(b - 1 - i):
            cmp_count = cmp_count + 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count = swap_count + 1
                swapped = True #ставится если обмен был, если обмена не было, то ставится  False
        if swapped == False: #если обменов не было, то список отсортирован
            break #выходим из цикла

    return a, cmp_count, swap_count


#Модификация 2
def bubble_sort_bound(a):
    a = a.copy()
    b = len(a)
    cmp_count = 0
    swap_count = 0
    end = b - 1 #end - индекс последнего элемента, с каждым проходом индекс уменьшается на 1

    while end > 0: #до тех пор пока последнее число больше 0, мы можем сортировать
        last_swap = 0 #перед каждым обменом последний обмен обнуляется
        for j in range(end):
            cmp_count = cmp_count + 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count = swap_count + 1
                last_swap = j #самый последний обмен записываем в j
        end = last_swap #самый последний обмен считается границей

    return a, cmp_count, swap_count


#Проверка корректности
print("Проверка корректности:")
for name in DATA:
    res, cmp_c, swap_c = bubble_sort(DATA[name])
    ok = (res == sorted(DATA[name]))#смотрим правильно ли функция отсортировала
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