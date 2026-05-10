"""
tuple — почти как список (list), но его нельзя изменять (он immutable).

Хранит любое количество элементов, можно разных типов.

Почему нужен? Когда тебе нужен список, который нельзя случайно поменять.

"""

"""
set — множество: хранит только уникальные элементы, порядок не сохраняется.

Автоматически убирает повторения.

Быстро проверяет «есть ли элемент в множестве».
"""



 
 
# t = tuple()  
t = (5,23, 34, 34)
# print(type(t))
print(t[::2])

# s = {"name", "age", 'color'}
# s2 = {2, 3, 5, 89}

# print(type(s))
# print(s)
 
# s.add("name2")

# print(s)

# s.clear()
# union_set = s.union(s2)

# print(union_set)

# Methods
"""
add(x) — добавить элемент.

remove(x) — удалить элемент (ошибка, если нет).

discard(x) — удалить элемент, без ошибки, если нет.

clear() — очистить.

union() — объединить множества.

intersection() — общие элементы.

difference() — разница.
"""

nums = [2, 3, 34, 1]

tuple()
set()


s = {"name", "age", 'color', 89}
s2 = {2, 3, 5, 89, 'color'}


# intersection_set = s.intersection(s2)
# print(intersection_set)

# difference1 = s.difference(s2)
# print(difference1)

# print(s[0])