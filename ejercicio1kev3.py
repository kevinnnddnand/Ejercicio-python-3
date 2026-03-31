personas = [
    {"nombre": "Ana", "edad": 20},
    {"nombre": "Luis", "edad": 25}
]

print("Primer diccionario:", personas[0])
print("Nombre de la primera persona:", personas[0]["nombre"])
print("Edad de la segunda persona:", personas[1]["edad"])

for persona in personas:
    for clave, valor in persona.items():
        print(clave, ":", valor)