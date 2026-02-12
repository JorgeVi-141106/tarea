import os
os.system("cls")
estudiante = []

def agregar_estudiante(lista):
    nombre = input("Ingrese el nombre: ")
    nota = float(input("Ingrese la nota: "))
    
    estudiante = {
        "nombre": nombre,
        "nota": nota
    }
    
    lista.append(estudiante)

def mostrar_estudiantes(lista):
    for estudiante in lista:
        print("Nombre:", estudiante["nombre"], 
              "Nota:", estudiante["nota"])

def calcular_promedio(lista):
    suma = 0
    for estudiante in lista:
        suma += estudiante["nota"]
    
    promedio = suma / len(lista)
    print("Promedio general:", promedio)

estudiantes = []


cantidad = int(input("¿Cuántos estudiantes vas a agregar? "))

for i in range(cantidad):
    print("Estudiante", i + 1)
    agregar_estudiante(estudiantes)

print("Lista de estudiantes:")

mostrar_estudiantes(estudiantes)
calcular_promedio(estudiantes)