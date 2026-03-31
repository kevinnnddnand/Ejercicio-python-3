def contarpalabras(texto):
    pala = texto.split()
    return len(pala)

frase = input("Ingrese una frase: ")
print("Cantidad de palabras:", contarpalabras(frase))