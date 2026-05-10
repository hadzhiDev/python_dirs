# 1. Инверсия словаря (неоднозначная)

# Дан словарь:
data = {
    "a": 1,
    "b": 2,
    "c": 1,
    "d": 2
}

# Получите:
{
  1: ["a", "c"],
  2: ["b", "d"]
}


2
# Проверка ключа (in)
# Дан словарь:

data = {
    "city": "Osh",
    "year": 2026
}

# Проверь, есть ли ключ "city"
# Если есть — выведи значение


# 2. Объединение словарей с суммой значений

# Дано:
d1 = {"apple": 10, "banana": 5, "orange": 8}
d2 = {"banana": 7, "orange": 3, "melon": 4}

# Результат:
{
  "apple": 10,
  "banana": 12,
  "orange": 11,
  "melon": 4
}


# 3. Перестройка структуры данных
# Дано:

#  =  



# Разница словарей
old = {"a": 1, "b": 2, "c": 3, "t": 10}
new = {"b": 2, "c": 4, "d": 5}


# Сформировать
{
  "added": {"d": 5},
  "removed": {"a": 1},
  "changed": {"c": (3, 4)}
}

changes = {}

for key in old:
    if not new.get(key):
        if changes.get("removed"):
           changes["removed"].update({key: old[key]})
        else:
            changes["removed"] = {key: old[key]}

print(changes)