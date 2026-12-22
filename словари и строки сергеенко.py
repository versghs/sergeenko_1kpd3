#1
raw = " Привет, Python! "
clean = raw.strip()#убираем пробелы
print(clean)

print(clean.upper())#выводим текст капсом

print(clean.lower())#выводим маленький текст

#2
s = "программа"
print(s[0])#выводим первую букву слова
print(s[-1])#выводим последнюю букву
print(s[0:3])#выводим первые три буквы (0:3 - это индексы)
print(s[::-1])#слово наоборот

#3
line = "Иванов Иван Иванович"
parts = line.split(" ") #разделяет исходный текст
print(parts)

result = " | ".join(parts)#соединяет текст и и между словами ставит |
print(result)

#4
words = {"яблоко":80, "груша":120}
words["слива"] = 150# добавляем в список сливу и её значение
words["яблоко"] = 90#изменяем значение слова яблоко
del words["груша"]#удаляем слово груша и её значение
print(words, len(words))#выводим значение и длину списка

#5
student = {"name": "Аня", "group": "ИВТ-21"}
name = student["name"]
age = student.get("возраст", "не указан")#ключа возраст нет
has_group = "group" in student#проверяем есть ли ключ group

print(name, "/", age, "/", has_group)

#6
scores = {"Аня":85, "Борис":54, "Вера":91}
for name, score in scores.items():#каждую пару делим на две переменые,
    if score >= 60:#мы выводим только тот результат, который больше или равен 60
        print(f"{name} - {score}")

#7
text = "москва казань москва"
words = text.split()# делим текст
counts = {}#пустой словарь
for word in words:
    counts[word] = counts.get(word, 0) + 1#смотрим сколько раз встречалось, если 0, то добавляем 1 и получаем 1; если встретилось один раз опять добавляем 1 и получаем 2. и так до конца списка
for city, count in counts.items():#
    print(f"{city} {count}", end = " / " if city == "москва" else ".")
