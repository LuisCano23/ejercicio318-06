lista_notas = [] #definicion de lista vacia para pasarle datos en el ciclo

#funcion que retornará una respuesta diferente segun cada caso
def buscar_nota(lista, nota):
    for i in range(len(lista)): #ciclo que recorre el parámetro que es la lista
        if lista[i] == nota:    #si el dato hallado en la lista es igual a la nota recibida
            print("Nota encontrada, en la posicion", i+1) #se muestra esta respuesta si se cumple la condicion anterior
            return #Una vez que cumple, se utiliza el return para salir de la función
    print("Nota NO encontrada") #Esta respuesta saldrá en caso de que no encuentre la nota dentro de la lista

for i in range(5): #ciclo para pedir las notas que se guardarán en la lista
    nota = float(input("Ingrese nota: ")) 
    lista_notas.append(nota) #agregamos la nota recibida a la lista

buscar = float(input("Ingrese nota a buscar: ")) #variable para pasar como parámetro a la función

buscar_nota(lista_notas, buscar) #llamamos la función y le entregamos la lista y la nota a buscar