"""
Escribir un programa que pregunte el nombre del usuario en la consola y un número entero 
e imprima por pantalla en líneas distintas el nombre del usuario tantas veces como el número 
introducido.

"""

cont=0
nombre=input("Ingrese su nombre: ")
numero=int(input("Ingrese un nummero: "))

while cont < numero:
    print(nombre)
    cont+=1