# language = "JavaScript"

# text = f"{language} is the Best"

# print(text)


# dir = r"C:\temp\new"

# print(dir)

# print("python " * 3)


# text = "Umar Ali Diyor Muaz Ali"

# S.find(str, [start],[end]) Поиск подстроки в строке. Возвращает номер первого вхождения или -1
# # print(text.find("Muaz")) # 15
# # print(text.find("Mustafa")) # -1

# # print(text.find("Ali")) # 5

# S.rfind(str, [start],[end]) Поиск подстроки в строке. Возвращает номер последнего вхождения или -1
# # print(text.rfind("Ali")) # 20

# Поиск подстроки в строке. Возвращает номер первого вхождения или вызывает ValueError
# print(text.index("Mustafa"))

# Поиск подстроки в строке. Возвращает номер последнего вхождения или вызывает ValueError
# print(text.rindex("Ali"))



names_of_students = "Umar, Ali, Diyor, Muaz, Ali"
# S.split(символ) Разбиение строки по разделителю
new_list = names_of_students.split(', ')



print(new_list)

# .join(список)	Сборка строки из списка с разделителем S
new_str = ', '.join(new_list)

print(new_str)