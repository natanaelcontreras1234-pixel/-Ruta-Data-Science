#las listas son variables que permiten almacenar mas un dato
# las litas se reprecentan con []
# len , es para ver la cantidad de elementos en una lista
#.append para agregar a la lista
# .insert para agregar a las listas
# -1 para contar de atras a delante. para imprimir el ultimo valor de una lista
# mi_lista = ["cesar" , 1 , 4.4 , True , False ]
# print (mi_lista)
# print(len(mi_lista))
# mi_lista.insert(0 , "hola mami")
# print(mi_lista)

# ESTAS TODAS SON LISTAS UNDIMENCIONALES
# #tambien ponedemos enlistar con la funcion list

# anios = list(range (1980 , 2020))
# print(anios)

# #para recorer una lista
# lista2 = ['NATA' , 'JUAN', 'MARIA']
# for nombre in lista2:
#     print(f"nombre : {nombre}")

# # para obterner el numero de la pocicion de la lista , utlizamos,
# # .index


# lista2 = ['NATA' , 'JUAN', 'MARIA']
# for nombre in lista2:
#     print(f"{lista2.index(nombre)} nombre : {nombre}")


#lista multidimencional

# contactos = [
#     [
#         "naya" , "la mejor "
#     ],
#     [
#         "nouel" , " klk"
#     ],
#     [
#         "nata" , "papi"
#     ],
# ]

# print(contactos [1][0])
# #para recorer esta seria asi
# for contacto in contactos:
#     print(f"nombre : {contacto [0]}")



# 1️⃣ Crear y mostrar lista

# Crea una lista con 5 números y muéstralos uno por uno usando for.
# lista = [ 1 , 2 , 3 , 4 , 5 ]
# for i in lista:
#     print (i)

# 2️⃣ Suma total

# Pide 5 números al usuario, guárdalos en una lista y muestra la suma total.
# lista = []
# sum = 0
# numeros = int(input("ingrese los numeros a guardar : "))
# total = sum(numeros)
# print(f"la suma es de todos los numeros es {total}")

# 👉 Pide 3 números
# 👉 Guárdalos en una lista
# 👉 Muestra la lista

# lista = []
# suma = 0 
# for i in range (3):
#     numero = int(input("ingrese los numeros : "))
#     lista.append(numero)
#     suma = suma + numero

# print(f"la suma es {suma} y la lista {lista}")


# El usuario puede ingresar números indefinidamente
# 👉 El programa termina cuando escriba 0
# 👉 No guardes el 0
# 👉 Muestra la lista
# 👉 Muestra la suma
# 👉 Muestra el promedio

lista = []

while True:
    numero = int (input("ingrese los numeros : "))
    if numero == 0:
        break

lista.append(numero)
total = sum(lista)
promedio = sum(lista) / len(lista)

print (f"la lista es esta {lista} la suma es esta {total}, el promedio es este {promedio}")



numero = int(input("ingrese un numero : "))
if numero == -1:
    print("no hay numero")
else:
   numero_mayor = numero

while True:
    numero2 = int (input("ingese otro numero : "))
    if numero2 == -1:
        break
    if numero2  > numero_mayor:
       numero_mayor = numero2
    else:
        numero_mayor = numero_mayor

print(f"el numero mayor es {numero_mayor}")

