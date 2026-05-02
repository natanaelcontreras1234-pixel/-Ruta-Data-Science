
# import json
# try:
#     with open ("usuario.json" , "r") as archivo:
#         user = json.load(archivo)
# except (FileNotFoundError , json.JSONDecodeError):
#     user = []
# while True:
#     print("___MENU___")
#     print("1. Agregar usuario")
#     print("2. Ver usuario")
#     print("3. Salir")

#     opcion = int(input("ingrese una opcion para el menu : "))

#     if opcion == 1:
#         nombre = input("ingrese su nombre : ")
#         try:
#             edad = int(input("ingrese su edad : "))
#             dic = {"nombre" : nombre , "edad" : edad}
#             user.append(dic)
#             with open("usuario.json" , "w") as archivo:
#                 json.dump(user , archivo)
#             print(user)
#         except ValueError:
#             print(" ERROR : SOLO NUMEROS (NO LETRAS)")
#     elif opcion == 2:
#         for i in user:
#             print(f"{i['nombre']} | {i['edad']}")
#     elif opcion == 3:
#         break


# manipulacion de datos
import json
try:
    with open ("usuario.json" , "r") as archivo:
        user = json.load(archivo)
except (FileNotFoundError , json.JSONDecodeError):
    user = []
while True:
    print("___MENU___")
    print("1. Agregar usuario")
    print("2. Ver usuario")
    print("3. Buscar usuario")
    print("4. Editar usuario")
    print("5. Eliminar usuario")
    print("6. Salir")

    opcion = int(input("ingrese una opcion para el menu : "))

    if opcion == 1:
        nombre = input("ingrese su nombre : ")
        try:
            edad = int(input("ingrese su edad : "))
            dic = {"nombre" : nombre , "edad" : edad}
            user.append(dic)
            with open("usuario.json" , "w") as archivo:
                json.dump(user , archivo)
            print(user)
        except ValueError:
            print(" ERROR : SOLO NUMEROS (NO LETRAS)")
    elif opcion == 2:
        for i in user:
            print(f"{i['nombre']} | {i['edad']}")
    elif opcion == 3:
        nombre_b = input("Que usuario busca : ")
        encontrado = False
        for i in user:
            if nombre_b.lower() == i["nombre"].lower() :
                print(f"usuario encontrado {i}")
                encontrado = True
                break
        if not encontrado:
            print("Nombre no encontrado")
    elif opcion == 4:
        nombre_e = input("ingrese el nombre a buscar ")
        encontrado = False
        for i in user:
            if nombre_e.lower() == i["nombre"].lower():
                try:
                    nueva_edad = int (input("ingrese la nueva edad : "))
                    i["edad"] = nueva_edad
                    with open ("usuario.json" , "w") as archivo:
                        json.dump(user , archivo)

                    print("usuario actualizado")
                    encontrado = True
                    break
                except ValueError:
                    print("Error : solo numeros")
        if not encontrado:
            print("usuario no encontrado")
    elif opcion == 5:
        nombre_e = input("ingrese el usuario a eliminar : ")
        encontrado = False
        for index , i in enumerate (user):
            if nombre_e.lower() == i["nombre"].lower():
                del user[index]

                with open("usuario.json" , "w") as archivo:
                    json.dump(user , archivo)
            
                print("usuario eliminadio")
                encontrado = True
                break
        if not encontrado:
            print("usuario no encontrado ")
    elif opcion == 6:
        break


