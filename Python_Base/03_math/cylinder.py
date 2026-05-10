from math import pi

r = float(input('r = '))
h = float(input('h = '))

# circles = 2 * (pi * r**2)

volume = pi * r * r * h
side = 2 * pi * r * h

# area = circles + side
print(f""" 
The side surface of the cylinder: {side}
The volume of the cylinder: {volume}
    """)