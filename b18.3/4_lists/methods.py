l1 = ["Hoji", "Mustafa", "Begijan", "Hoji"]
# print(l1)
# l1.append("Ulukman") # Добавляет элемент в конец списка
# print(l1)

# l1.clear() # Очищает список
# print(l1)


# print(l1.count("Hoji")) # Возвращает количество элементов со значением X 


l1 = ["Hoji", "Mustafa", "Begijan", "Hoji", "Asadbek"]
# l1.remove("Hoji") # Удаляет первый элемент в списке, имеющий значение x. 
# ValueError, если такого элемента не существует
# l1.remove("Asadbek")

# print(l1)


# list.reverse()	Разворачивает список
# l1.reverse()
# l1[-2] #
# print(l1)


# list.pop([i])	Удаляет i-ый элемент и возвращает его. Если индекс не указан, 
# удаляется последний элемент
l1 = ["Hoji", "Mustafa", "Begijan", "Hoji", "Asadbek"]
name1 = l1.pop()
name2 = l1.pop(2)
name3 = l1.pop(2)

# print(name1) # "Asadbek"
# print(name2) # "Begijan"
# print(name3) # "Hoji"

# print(l1)


l1 = ["Hoji", "Mustafa", "Begijan", "Hoji", "Asadbek"]
l2 = ["Muaz", "Ali", "Abdumajid", "Umar", "Said"]

# l2.extend(l1)	Расширяет список l2, добавляя в конец все элементы списка l1

# l2.extend(l1)
# print(l2)


# list.insert(i, x)	Вставляет на i-ый элемент значение x

l1 = ["Hoji", "Mustafa", "Begijan", "Hoji", "Asadbek"]
# # l1.append("Abdumajid")
# l1.insert(2, "Abdumajid")

# print(l1)


# l1.index(x, start, end)	Возвращает положение первого элемента со значением x 
# (при этом поиск ведется от start до end)

l1 = ["Hoji", "Mustafa", "Begijan", "Hoji", "Asadbek"]

# index_od_hoji = l1.index("Hoji", 2, 4) # 3
# index_od_hoji = l1.index("Hoji") # 0
# print(index_od_hoji)



l = [23, 34, 453]
# res = l.append(23)
# print(res)
# print(l)

# removed_item = l.pop(1)
# print(removed_item)
# print(l)


l = [23, 34, 453]
res = l.reverse()
print(res)
print(l)