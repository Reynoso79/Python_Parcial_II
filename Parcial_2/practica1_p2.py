
def inicio(num):
    # indico que voy a usar la variable publica num
    a = int(input("Escribe una calificacion: \n"))  # pide una calificación al usuario
    num += 1  # incrementa el contador en 1
    lista.append(a)  # agrega la calificación a la lista

    if num >= 5:  # si ya se han ingresado 5 calificaciones
        print(lista)  # imprime la lista de calificaciones
    else:
        return inicio(num)  # vuelve a llamar la función hasta llegar a 5


lista = []  # lista vacía para guardar las calificaciones
global num  # declaro que es una variable global
num = 0  # defino num con valor inicial en 0

if __name__ == "__main__":
    inicio(num)  # llama a la función principal para iniciar

