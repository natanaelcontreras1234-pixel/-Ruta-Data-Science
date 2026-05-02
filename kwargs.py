
def get_produc (**datos):
    print(datos)
get_produc( id = "id" ,
           nombre = "nata" ,
           desc = "es un ni;o feo")

# para accerder a los datos detro kwargs
# se ahce asi   


def get_produc (**datos):
    print(datos["nombre"] , datos ["id"])

get_produc( id = "20" ,
           nombre = "nata" ,
           desc = "es un ni;o feo")