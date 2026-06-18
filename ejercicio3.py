lista_nombres = []

for i in range(5):
    nombre = input("Ingrese nombre participante:")
    lista_nombres.append(nombre)

def mostrar_participantes(lista):
    for nombre in lista:
        print(nombre)

def contar_participantes(lista):
    print(len(lista))

def buscar_participante(lista, buscar):
    for i in range(len(lista)):
        if buscar == lista[i]:
            print("El participante si se encuentra inscrito, en la posición", i+1)
            return
    print("El participante no está inscrito")

buscar_nombre = input("Ingrese nombre a buscar: ")

mostrar_participantes(lista_nombres)

contar_participantes(lista_nombres)

buscar_participante(lista_nombres, buscar_nombre)