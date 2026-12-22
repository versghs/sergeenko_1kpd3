#1
raw = " Привет, Python! "
clean = raw.strip()
print(clean)

print(clean.upper())

print(clean.lower())

#2
s = "программа"
print(s[0])
print(s[-1])
print(s[0:3])
print(s[::-1])

#3
line = "Иванов Иван Иванович"
parts = line.split("/")
print(parts)

result = " | ".join(parts)
print(result)

#4
words = {"яблоко":80, "груша":120}
words["слива"] = 150
words["яблоко"] = 90
del words["груша"]
print(words, len(words))

#5
student = {"name": "Аня", "group": "ИВТ-21"}
name = student["name"]
age = student.get("возраст", "не указан")
has_group = "group" in student

print(name, "/", age, "/", has_group)

#6
scores = {"Аня":85, "Борис":54, "Вера":91}
for name, score in scores.items():
    if score >= 60:
        print(f"{name} - {score}")

#7
text = "москва казань москва"
words = text.split()
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
for city, count in counts.items():
    print(f"{city} {count}", end = " / " if city == "москва" else ".")
