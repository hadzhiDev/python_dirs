# list.append(x)	Добавляет элемент в конец списка

l1 = [12, 23, 34, 45]
# l1.append(90)

# print(l1)

l2 = ["python", 'js', 'c']
# list.extend(L) Расширяет список list, добавляя в конец все элементы списка l2
# l1.extend(l2)
# l1 += l2

# print(l1)


# list.insert(i, x)	Вставляет на i-ый элемент значение x

# l2.insert(1, "Java")
# print(l2)



# list.remove(x) Удаляет первый элемент в списке, имеющий значение x. 
# ValueError, если такого элемента не существует

cars = ["m5", 'g56', 'matiz', "m5"]
# cars.remove('matiz3')
# print(cars)

# list.pop(i)	Удаляет i-ый элемент и возвращает его. 
# Если индекс не указан, удаляется последний элемент

# deleted_car = cars.pop(2)
# print(deleted_car)
# print(cars)


# list.clear()	Очищает список

cars = ["m5", 'g56', 'matiz', "m5"]

# print(cars)
# cars.clear()
# print(cars)

# list.copy()	Поверхностная копия списка

# cars_list = cars
# cars_list = cars.copy()
# cars.clear()

# print(cars_list)


# list.reverse()	Разворачивает список

cars = ["m5", 'g56', 'matiz',]
# cars.reverse()

# print(cars)


# list.count(x)	Возвращает количество элементов со значением x

cars = ["m5", 'g56', 'matiz', 'nexia', "m5", "w124"]
# m5_count = cars.count("m5")
# print("m5 count:", m5_count, 'in list cars')


# list.index(x, start, end)	Возвращает положение первого элемента со значением x 
# (при этом поиск ведется от start до end)

m5_index = cars.index("m5") # 0
m5_index = cars.index("m5", 1, -1) # 4
print(m5_index)