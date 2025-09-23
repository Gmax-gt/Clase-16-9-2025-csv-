import os
import random
from clase import *

def generar_archivo():
    descrip = ["Agua 1.5L","Pepsi"]
    m = open("productos.csv","wt")
    n = int(input("Ingrese la cant de productos "))
    for i in range(n):
        desc = random.choice(descrip)
        tipo =random.randint(1,10)
        estado = random.randint(0,1)
        stock = random.randint(0,2000)

        prod = Producto(desc, tipo, estado, stock)
        linea = generar_linea(prod)
        m.write(linea)
    m.close()

def mostrar_archivo():
    arch = "productos.csv"
    if not os.path.exists(arch):
        print("No existe el archivo ")
        return
    m = open(arch,"rt")
    for linea in m:
        if linea[-1] == "\n":
            linea = linea[:-1]
        prod = procesar_linea(linea)
        print(prod)
    m.close()



def principal() :


    opcion = 0
    while opcion !=4:
        print("""
          Menu
        1- Generar
        2- Mostrar
        4- Salir
        """)
        opcion = int(input("Ingresa una opcion para el menu "))
        if opcion == 1:
            generar_archivo()

        elif opcion == 2:
            mostrar_archivo()

        elif opcion == 4:
            break

    print("Fin.")

if __name__ == '__main__':
    principal()

