lista = [1,2,3,4]

cuadrado = lambda x: x**2
cuadrado2 = map(cuadrado, lista)

print(list(cuadrado2))