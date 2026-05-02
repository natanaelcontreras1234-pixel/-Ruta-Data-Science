# 🟢 EJERCICIO 1 — Básico

# 👉 Evitar que el programa se rompa

# Instrucción:
# Pide un número al usuario y muestra el doble.
# Si el usuario escribe algo inválido, muestra un error.

# try:
#     numero = int (input("ingrese un numero : "))
#     resultado = numero * 2
#     print(resultado)
# except:
#     print("ERROR : ingrese un numero ")

# 🟡 EJERCICIO 2 — Con bucle (clave 🔥)

# 👉 No dejar avanzar hasta que lo haga bien

# Instrucción:
# Pide un número hasta que el usuario escriba uno válido.

# n1 = 3 
# while True:
#     try:
#         numero = int(input("ingrese un numero : "))
#         if numero == n1:
#             print("el numero es correcto ")
#     except:
#         print("Error, intenta otra vez ")
    


# 🟠 EJERCICIO 3 — División segura

# 👉 Aquí empiezas a pensar como programador

# Instrucción:
# Pide dos números y muestra la división.

# ⚠️ Maneja:

# Error si no son números
# Error si divide entre 0

# 💡 Tip: usa ZeroDivisionError

# try:
#     n1 = int(input("Ingrese el primer numero : "))
#     n2 = int(input("Ingrese el segundo numero : "))
#     result = n1 / n2
#     print(result)
# except ZeroDivisionError:
#     print(" Error si divide entre 0")
# except ValueError:
#     print("Error no son números (no letras)")


# 🔵 EJERCICIO 4 — Lista segura

# 👉 Nivel intermedio real

# Instrucción:

# Crea una lista con números
# Pide una posición al usuario
# Muestra el número en esa posición

# ⚠️ Maneja:

# Si no es número
# Si la posición no existe

# 💡 Tip: usa IndexError

# lista = [2 , 4 , 5 , 7 ]

# usuario = input("Dame una pocision para la lista : ")
# try:
#     indice = int(usuario)
#     selec = lista [indice]
#     print(f"En el indice : {indice} encontraste la seleccion {selec}")
# except IndexError:
#     print(f"Error el numero de entradas no esta disponible , solo tenemos {len(lista)} ")
# except ValueError:
#     print(f"Error : no es numero valido (no letras)")


# 🔴 EJERCICIO 5 — Mini sistema (🔥🔥)

# 👉 Aquí ya estás subiendo nivel de verdad

# Instrucción:
# Haz un mini menú:

# 1. Agregar número
# 2. Ver lista
# 3. Salir

# ⚠️ Maneja errores:

# Si el usuario pone letras en el menú
# Si mete letras en vez de números
# Evitar que el programa se rompa



# list = []
# while True:
#     try:
#             print("___Menu Pricipal___")
#             print("1. Agregar número ")
#             print("2. Ver lista ")
#             print("3. Salir ")
#     except ValueError:
#         print("Error : esta opcion no esta en menu ")

#     numero = input("ingrese una opcion del menu : (1 , 2 , 3) : ")
#     opcion = int(numero)
#     try:
#             if numero == "1":
#                 n = input("Cuales nuemeros desea agregar : ")
#                 n2 = int(n)
#                 list.append(n2)
#                 print("Numero agregado")
#     except ValueError:
#             print("Error : no agregado (SOLO NUMEROS)")
#     try:
#             if numero == "2":
#                 if not numero:
#                     print("la lista esta vacia")
#                 else:
#                     for i, n in enumerate(list):
#                         print(f"{i} , los numeros son {n}")   
#     except IndexError:
#             print("Error : agregue numero a lista para mostrar ")
        
        
#     if numero == "3":
#             break   


# numeros = []

# while True:
#     print("\n--- MENÚ ---")
#     print("1. Agregar número")
#     print("2. Ver lista")
#     print("3. eliminar indice de la lista")
#     print("4. Mostrar estadísticas")
#     print("5. Buscar número")
#     print("6. Ordenar lista")
#     print("7. Salir")

#     opcion = input("Elige una opción: ")


#     if opcion == "1":
#         def Agregar_número ():
#             try:
#                 num = int(input("Ingresa un número: "))
#                 if num in numeros:
#                     print("El numero ya existe")
#                 else:
#                     numeros.append(num)
#                     print("Número agregado.")
#             except ValueError:
#                 print("Error: debes ingresar un número válido.")

#     elif opcion == "2":
#         def Ver_lista():
#             if len(numeros) == 0:
#                 print("La lista está vacía.")
#             else:
#                 print("Lista de números:")
#                 for i, n in enumerate(numeros):
#                     print(f"{i}: {n}")
#     elif opcion == "3":
#         def eliminar_indice_de_la_lista():
#          try: 
#             indice = int(input("Ingrese el numero que desea eliminar : "))
#             valor = numeros.pop(indice)
#             print(f"Se eliminó el número {valor}")
#          except ValueError:
#              print("Error : no letras")
#          except IndexError:
#              print("Error: El indice no existe")
#     elif opcion == "4":
#         def Mostrar_estadísticas():
#             if not numeros:
#                 print("La lista esta vacia")
#             print(f"EL NUMERO MAYOR ES {max(numeros)}")
#             print(f"EL NUMERO Menor ES {min(numeros)}")    
#             print(f"EL PROMEDIO DE LOS NUMERO ES {sum(numeros) / len(numeros)}") 
#     elif opcion == "5":
#         def Buscar_número():
#             if not numeros:
#                 print("la lista esta vacia")    
#             else:
#                 try:
#                     num = int(input("Que numero estas buscando_ "))
#                     if num in numeros:
#                         indice = numeros.index(num)
#                         print(f"El numero {num} , esta en lista , en el indice {indice}")
#                     else:
#                         print(f"el numero {num} no esta en lista")
#                 except ValueError:
#                     print("Error ; no letras")
#     elif opcion == "6":
#         def Ordenar_lista():
#             if not numeros:
#                 print("No hay numeros en la lista")
#             else:
#                 asc = sorted(numeros)
#                 desc = sorted(numeros)
#                 print(f"Ascendente , {asc}")
#                 print(f"Descendente , {desc}")

    
#     elif opcion == "7":
#         print("Saliendo...")
#         break
#     else:
#         print("Opción inválida.")




# para crear funciones con el codigo asi
numeros = []

def Agregar_número ():
            try:
                num = int(input("Ingresa un número: "))
                if num in numeros:
                    print("El numero ya existe")
                else:
                    numeros.append(num)
                    print("Número agregado.")
            except ValueError:
                print("Error: debes ingresar un número válido.")

def Ver_lista():
            if len(numeros) == 0:
                print("La lista está vacía.")
            else:
                print("Lista de números:")
                for i, n in enumerate(numeros):
                    print(f"{i}: {n}")
    
def eliminar_indice_de_la_lista():
         try: 
            indice = int(input("Ingrese el numero que desea eliminar : "))
            valor = numeros.pop(indice)
            print(f"Se eliminó el {valor}")
         except ValueError:
             print("Error : no letras")
         except IndexError:
             print("Error: El indice no existe")
   
def Mostrar_estadísticas():
            if not numeros:
                print("La lista esta vacia")
            else:
                print(f"EL NUMERO MAYOR ES {max(numeros)}")
                print(f"EL NUMERO Menor ES {min(numeros)}")    
                print(f"EL PROMEDIO DE LOS NUMERO ES {sum(numeros) / len(numeros)}") 
def Buscar_número():
            if not numeros:
                print("la lista esta vacia")    
            else:
                try:
                    num = int(input("Que numero estas buscando_ "))
                    if num in numeros:
                        indice = numeros.index(num)
                        print(f"El numero {num} , esta en lista , en el indice {indice}")
                    else:
                        print(f"el numero {num} no esta en lista")
                except ValueError:
                    print("Error ; no letras")
def Ordenar_lista():
            if not numeros:
                print("No hay numeros en la lista")
            else:
                asc = sorted(numeros)
                desc = sorted(numeros , reverse= True)
                print(f"Ascendente , {asc}")
                print(f"Descendente , {desc}")
while True:
    print("\n--- MENÚ ---")
    print("1. Agregar número")
    print("2. Ver lista")
    print("3. Eliminar índice")
    print("4. Mostrar estadísticas")
    print("5. Buscar número")
    print("6. Ordenar lista")
    print("7. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        Agregar_número ()
    elif opcion == "2":
        Ver_lista()
    elif opcion == "3":
        eliminar_indice_de_la_lista()
    elif opcion == "4":
        Mostrar_estadísticas()
    elif opcion == "5":
        Buscar_número()
    elif opcion == "6":
        Ordenar_lista()
    elif opcion == "7":
        print("Saliendo...")
        break
    else:
        print("Opción inválida.")
