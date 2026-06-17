import sympy as sp

x = sp.Symbol('x')

function = x**2

indefinite_integral = sp.integrate(function, x)

print(f'Integral Indefinida: {indefinite_integral}')