#1)

a = ["хлеб", "молоко", "яйца"]
a.append("сыр") #добавляем в конец
a.insert(0,"вода")#ставим на 0 индекс
a.pop(2)#удаляем индекс 2
print(a)


#2)

numbers = [5, 4, 3, 5, 5, 4, 2]
b = 0
for n in numbers:
    b += n#складываем числа из numbers

average = b / len(numbers) #ищем среднее число

print(f"Сумма оценок: {b}")
print(f"Средний балл: {average: .2f}") #два знака после точки

#3)
numbers = [17, -4, 32, 8, 32, 0, 15]

max_first = numbers[0]
max_index = 0

for i in range(1, len(numbers)):#
    if numbers[i] > max_first:#
        max_first = numbers[i]
        max_index = i

print(f"Наибольший элемент: {max_first}")
print(f"Индекс первого вхождения: {max_index}")

#4)
numbers = [3, 8, 15, 22, 7, 10, 9, 41]
even_numbers =[]

for num in numbers:
    if num % 2 == 0:#делим число на два без остатка; % остаток от деления
        even_numbers.append(num)

print(f"Новый список с чётными числами: {even_numbers}")
print(f"Количество найденных чисел: {len(even_numbers)}")

#5)
#1.
numbers = [10, 11, 12, 13]
shifted_numbers = []

if len(numbers) > 0:
    shifted_numbers.append(numbers[-1])
    for i in range(len(numbers) - 1):
        shifted_numbers.append(numbers[i])

print(f"Исходный список: {numbers}")
print(f"Новый список: {shifted_numbers}")

#2.
numbers = [10, 11, 12, 13]

if len(numbers) > 1:
    last_element = numbers[-1]
    for i in range(len(numbers)-1, 0, -1):
        numbers[i] = numbers[i -1]
    numbers[0] = last_element

print(f"Список после сдвига на месте: {numbers}")

