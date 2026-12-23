numbers = [1,4,5,7,9,10,20]

print("Список чисел:", numbers)

target = int(input("Введите число, которое нужно найти:"))

left = 0 #левая граница
right = len(numbers) - 1 #правая граница
found = False

while left <= right:#пока левая граница меньше или равна правой, мы можем искать mid
    mid = (left + right) // 2 #ищем среднее число
    print(f"Проверяем индекс {mid}, значение {numbers[mid]} ")

    if numbers [mid] == target: #сравниваем mid с искомым числом
        print(f"Число {target} равно {mid}!")
        found = True
        break
    elif numbers[mid] < target:#если mid не равно искомому
        print("Искомое число больше текущего, сдвигаем левую границу")
        left = mid + 1#сужам границы
    else:
        print("Искомое число меньше текущего, сдвигаем правую границу")
        right = mid - 1#сужаем границы

if not found:
    print(f"Число {target} не найдено в списке")
