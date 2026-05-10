s = set('hello')

# print(a)
# print(len(a))

# print('h' in s)



# s = {3, 5} 
# other = {3, 5, 6, 7, 8}


s = {3, 5, 6, 7, 8}
other = {3, 5}

# print(s.isdisjoint(other)) истина, если s и other не имеют общих элементов.
# print(s.issubset(other)) # или set <= other - все элементы set принадлежат other.
# print(s.issuperset(other)) # или set >= other - аналогично.


s1 = {3, 5, 6}
s2 = {7, 5, 8}
s3 = {5, 9, 60}

# print(s1.union(s2, s3))


s = {3, 5, 6, 7, 8}
other = {8, 3, 5, 6, 7}
other2 = {8}

# print(s.intersection(other))

# print(s.difference(other))
# print(s.symmetric_difference(other))



s = {3, 5, 6, 7, 8, 3}

# s.add(elem) - добавляет элемент в множество.

# s.remove(elem) - удаляет элемент из множества. KeyError, если такого элемента не существует.

# s.discard(elem) - удаляет элемент, если он находится в множестве.

# s.pop() - удаляет первый элемент из множества. Так как множества не упорядочены, 
# нельзя точно сказать, какой элемент будет первым.

# s.clear() - очистка множества.


