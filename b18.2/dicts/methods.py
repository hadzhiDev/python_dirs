# 1 dict.clear() - очищает словарь.

# d1 = {'name': "tillo", "age": 28}
# print(d1)
# d1.clear()
# print(d1)



# 2 dict.copy() - возвращает копию словаря.

# d2 = {"product_name": "MacBook Pro M1"}

# copy_d2 = d2.copy()
# copy_d2.clear()

# print(d2)


# 3 dict.get(key, default) - возвращает значение ключа, но если его нет, не бросает исключение, 
# а возвращает default (по умолчанию None).

car = {
    "car_name": "Matiz 3",
    "year": 2010,
    "color": "sky blue",
}

# print(car.get("color")) # sky blue
# print(car.get("brand")) # None
# print(car.get("volume", 0.8)) # 0.8



# 4 dict.items() - возвращает пары (ключ, значение).

# print(list(car.items()))

# for key, value in car.items():
#     print(key, value)


# dict.keys() - возвращает ключи в словаре.
# dict.values() - возвращает значения в словаре.


# dict.pop(key, default) - удаляет ключ и возвращает значение. Если ключа нет, 
# возвращает default (по умолчанию бросает исключение).


# car = {
#     "car_name": "Matiz 3",
#     "year": 2010,
#     "color": "sky blue",
# }

# print(car.pop("color")) # sky blue
# print(car.pop("brand", "Chevrolet")) # None
# print(car.pop("volume", 0.8)) # 0.8


# print(car) # {'car_name': 'Matiz 3', 'year': 2010}


# dict.update([other]) - обновляет словарь, добавляя пары (ключ, значение) из other. 
# Существующие ключи перезаписываются. Возвращает None (не новый словарь!).

car = {
    "car_name": "Matiz 3",
    "year": 2010,
    "color": "sky blue",
}

# car.update({"color": "black", "volume": 1})
# print(car)



# dict.setdefault(key, default) - возвращает значение ключа, но если его нет, 
# не бросает исключение, а создает ключ со значением default (по умолчанию None).

print(car.setdefault("volume", 1))
print(car)
