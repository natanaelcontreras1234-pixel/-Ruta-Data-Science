# NIVEL 1 — Funciones muy básicas
# Asi se hace una funcion

# def mensaje ():
#     print ("Estoy aprendiendo Python")
# mensaje()



# def saludar():
#     print("Hola, bienvenido al programa")

# for _ in range (3):
#  saludar()


# Ejercicio 3

# Crea una función llamada numero() que imprima el número 100.
# def numero ():
#     print(100)
# numero ()



# Ejercicio 4

# Crea una función llamada despedida() que imprima:

# Hasta luego

# def despedida ():
#     print ("hasta luego")
# despedida()


# NIVEL 2 — Funciones con parámetros
# Ahora la función recibe datos.

# Ejercicio 5

# Crea una función llamada:

# saludar(nombre)

# Debe imprimir:

# Hola Juan

# (si el usuario escribe Juan)

# Pide el nombre con input.

# def saludar (nombre):
#     print ("hola" , nombre)
# nombre = input("ingrese el nombre : ")
# saludar(nombre)


# Ejercicio 6

# Crea una función:

# mostrar_numero(numero)

# Que imprima el número que recibe.

# Ejemplo:

# mostrar_numero(50)

# Salida:

# El número es 50

# def mostrar_numero (numero):
#     print("el numero es " , numero)
# numero = int (input("ingrese el numero : "))
# mostrar_numero (numero)



# Crea una función:

# suma(a, b)

# Que imprima la suma de los números.

# Ejemplo:

# suma(5, 3)

# Salida:

# 8


# def suma (a , b ):
#     resultado = a + b
#     print("la suma es " , resultado )
# suma(5, 44)


# NIVEL 3 — Funciones con return
# Ahora empezamos a programar como programadores reales.

# Ejercicio 8

# Crea una función:

# multiplicar(a, b)

# Que devuelva el resultado usando return.

# Luego imprime el resultado.

# def multi (a , b ):
#     return a * b
# resultado = multi (3 , 4)
# print("el resultado es " , resultado)


# Ejercicio 9

# Crea una función:

# cuadrado(numero)

# Que devuelva el cuadrado del número.

# Ejemplo:

# cuadrado(5)

# Salida:

# 25

# def cuadrado (numero):
#     return numero ** 2
# resul = cuadrado (5)
# print ("resultado es " , resul)



# Ejercicio 10

# Crea una función:

# es_par(numero)

# Que devuelva:

# True

# si es par y

# False

# si es impar.

# def s_par(numero):
#     if numero % 2 == 0:
#         return True
#     else:
#         return False

# num = int (input("ingrese el numero :"))
# if s_par (num):
#     print("Es par")
# else:
#      print("no es par")


# NIVEL 4 — Un poquito más lógico
# Ejercicio 11

# Crea una función:

# mayor(a, b)

# Que devuelva el número mayor.

# def mayor ( a , b ):
#     if a > b:
#         return a
#     else:
#         return b

# a = int(input("ingrese el primer numero :"))
# b = int(input("ingrese el segundo numero :"))
# if a > b :
#     print(f"el numero mayor es {a} ")
# else:
#     print(f"el numero mayor es {b}")






# Ejercicio 12

# Crea una función:

# promedio(a, b, c)

# Que devuelva el promedio de 3 números.



# def promedio(lista):
#     suma = sum(lista)
#     return suma / len(lista)
# num = [2 , 5 , 7 ]
# print("el promedio es ", promedio(num))





# Ejercicio 13 — contar_lista(lista)

# Crea una función que cuente cuántos elementos tiene una lista.
# Pista: usa un contador y un for.

# def contar_lista (lista):
#     contador = 0
#     for i in lista:
#         contador += 1
#     return contador


# numeros = [5, 7, 9, 2, 1, 8]
# resultado = (contar_lista(numeros))
# print("la lista tiene " , resultado , "elemento")



# Debe sumar todos los números de la lista.

# def suma_lista (lista):
#     suma = 0
#     for elemento in lista:
#         suma += elemento
#     return suma

# numeros = [3 , 4 , 3 ]
# print(suma_lista(numeros))






# Ejercicio 16 (muy bueno para lógica)

# Función:

# contar_pares(lista)

# Debe devolver cuántos números pares hay.

# Ejemplo:

# [2,5,8,7,10]

# Salida:

# 3


# def contar_pares (lista):
#     if lista % 2 == 0:
#         return "es par"
#     else:
#         return "no es par"
# lista = [2 , 4 , 6 ]
# print(contar_pares (lista))

# aun no termina

# Ejercicio 1

# Crea una función llamada saludar que reciba un nombre y muestre:

# def saludar (nombre):
#     print("hola " , nombre)
# nombre = input("ingrese su nombre : ")
# saludar (nombre)

# Crea una función llamada multiplicar que reciba dos números y devuelva el resultado de multiplicarlos.

# def multiplicar ( a , b):
#     resultado = a * b
#     print ("el resultado es " , resultado)
# multiplicar(2 , 3 )

# Ejercicio 3

# Crea una función llamada es_mayor que reciba un número y diga si es mayor de edad.

# Regla:

# Si el número es 18 o más → "Mayor de edad"

# Si no → "Menor de edad"

# Ejemplo:

# print(es_mayor(20))

# def es_mayor (numero):
#     if numero >= 18:
#         return "es mayor"
#     else:
#         return "menor edad"
# print (es_mayor(10000))


# Ejercicio 4

# Crea una función llamada suma_lista que reciba una lista de números y devuelva la suma total.

# Ejemplo:

# numeros = [2,4,6]

# print(suma_lista(numeros))

# Salida:

# 12

# def suma_lista (lista):
#     suma = 0
#     for elemento in lista:
#          suma += elemento
#     return suma
# numero = [2 , 4 , 5 ]
# print(suma_lista(numero))

# Argumentos nombrados
# def hola (nombre , apellido):
#     print ("Bienvenido!!")
#     print(f"hola {nombre} {apellido}")

# hola (apellido = "nata" , nombre = "contreras")


# Crea una función que:

# reciba una lista de números
# devuelva el número mayor

# 💡 Pista: usa max()

# def numero_max(lista):
#     return max(lista)

# lista = []

# while True:
#     entrada = input("Ingresa un número (o escribe 'salir'): ")

#     if entrada == "salir":
#         break

#     numero = int(entrada)
#     lista.append(numero)

# print("El número mayor es:", numero_max(lista))





# Subimos un nivel (reto rápido)

# Modifica eso para que:

# También muestre el menor (min)
# Y el promedio




# def numero_max(lista):
#     return max(lista)
    
# def numero_min (lista):
#     return min(lista)


# lista = []

# while True:
#     entrada = input("Ingresa un número (o escribe 'salir'): ")

#     if entrada == "salir":
#         break

#     numero = int(entrada)
#     lista.append(numero)

# promedio = sum(lista) / len(lista)

# print("el numero mayor es" , numero_max(lista))
# print("y el numero menor es " , numero_min(lista) )
# print("el promedio es : " , promedio)


# RETO ACTUAL (Funciones + lógica)

# Haz un programa que:

# Pida números al usuario (hasta que escriba "salir")
# Guarde esos números en una lista
# Use funciones para:
# Obtener el número mayor
# Obtener el número menor
# Calcular el promedio
# Contar cuántos números hay
# Contar cuántos son pares
# Contar cuántos son impares


# def numero_M (lista):
#     return max(lista)
# def numero_m(lista):
#     return min(lista)
# def promedio (lista):
#     return sum(lista) / len(lista)
# def contar (lista):
#     return len(lista)
# def pares (lista):
#     contador = 0
#     for n in lista :
#         if n %2 == 0:
#             contador += 1 
#     return contador
                       
# def impares (lista):
#     contador = 0 
#     for e in lista:
#         if e % 2 != 0:
#             contador += 1
#     return contador
     
# lista = []
     
# while True != "salir":
#     n = input("ingrese los numeros , escribe 'salir' : ")


#     if n == 'salir':
#         break

    
#     numero = int(n)
#     lista.append(numero)

# if len(lista) > 0:

#     print("el numero mayor es ", numero_M(lista))
#     print("el numero menor es ", numero_m(lista))
#     print("el numero promedio es es ", promedio(lista))
#     print("la cantidad de numero es  ", contar(lista))
#     print("los numero pares son  ", pares(lista))
#     print("los numero impares son  ", impares(lista))

# else:
#     print ("ingrese un numero valido")



#     🔥 PERO (última prueba antes de subir)

# Haz esto:

# 👉 Convierte tu programa en un MENÚ con funciones

# Ejemplo:

# 1. Agregar número
# 2. Ver resultados
# 3. Salir

def numero_M (lista):
            return max(lista)
def numero_m(lista):
        return min(lista)
def promedio (lista):
        return sum(lista) / len(lista)
def contar (lista):
        return len(lista)
def pares (lista):
        contador = 0
        for n in lista :
            if n %2 == 0:
                contador += 1 
        return contador
                        
def impares (lista):
        contador = 0 
        for e in lista:
            if e % 2 != 0:
                contador += 1
        return contador
    


lista = []

def menu_op ():
        print ("1. Agregar número")
        print("2. Ver resultados")
        print("3. Salir")
while True:


    opcion = input("elige : '1 al 3 '")

    if opcion == " ":
           print("ingrese un numero")


    if opcion == "3":
            print("Programa finalizo!!")
            break

    elif opcion == "1":
            nuevo = int(input("Ingresa el número: "))
            lista.append(nuevo)
            print(f"nuevo numero agregado correctamente!!")
    elif opcion == "2":
             
             print("aqui estan los resultados")

             print("el numero mayor es ", numero_M(lista))
             print("el numero menor es ", numero_m(lista))
             print("el numero promedio es es ", promedio(lista))
             print("la cantidad de numero es  ", contar(lista))
             print("los numero pares son  ", pares(lista))
             print("los numero impares son  ", impares(lista))



