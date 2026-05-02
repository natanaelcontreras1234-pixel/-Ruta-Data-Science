# estos sirven para sumar o hacer operaciones cuantas veces queramos

def op (*numeros):
    resultado = 0 
    for numero in numeros:
        resultado += numero
    print (resultado)
op(2 , 34 , 45 , 454)
op(34, 343 , 3 , 3)
op(2, 2 , 3)
