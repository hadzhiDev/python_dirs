from math import pi
from math import sqrt
rr = float(input('R = '))
r = float(input('r = '))
h = float(input('h = '))

volume = pi * h * ((r**2) + r * rr + (rr**2))
volume /= 3
slant_height = sqrt(h**2 + (rr - r)**2)
lateral = pi * (rr + r) * slant_height

print(f"""
The Volume of the cone: {volume}
The Lateral surface of the cone: {lateral}:
The Slant Height surface of the cone: {slant_height}:
""")

formula = 's = √((R - r)² + h²) . Lateral surface area formula: Lateral = π × (R + r) × s .'