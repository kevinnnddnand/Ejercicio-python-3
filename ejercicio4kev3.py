def es_palindromo(palabra):
    palabra = palabra.lower()
    return palabra == palabra[::-1]

texto = input("Ingrese una palabra: ")

if es_palindromo(texto):
    print("Es palindromo")
else:
    print("No es palindromo")