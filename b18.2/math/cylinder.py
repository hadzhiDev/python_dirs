import math

r = float(input("vvedite radius cilindra: "))
h = float(input("vvedite vysatu cilindra: "))


d = r * 2
c = d * math.pi
s = c * h

v = math.pi * r * r * h

print("s = ", s)
print("v = ", v)