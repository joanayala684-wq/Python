
categorias_lista: list[str]= ["Portátiles", "Periféricos", "Monitores", "Almacenamiento","Periféricos","Monitores"]

ids_lista: list[str] = ["P01", "P02", "P03", "P04", "P05"]

datos_lista : list[list]= [
    ["Teclado Mecánico", "Periféricos", "60.0", "15"],
    ["Monitor 4K 27\"", "Monitores", "300.0", "5"],
    ["Ratón Inalámbrico", "Periféricos", "25.0", "0"],
    ["Disco SSD 1TB", "Almacenamiento", "80.0", "20"],
    ["Laptop Gaming", "Portátiles", "1200.0", "3"],
]

ventas:list[tuple] = [
    ("P01", 2, 10), # Vendidas 2 unidades de P01 con 10% de descuento
    ("P05", 1, 5), 
    ("P01", 1, 0),
    ("P04", 5, 15),
    ("P01", 6, 0),
    ("P03", 2, 0), # Intento de venta sin stock
    ("P06", 3, 5)  # Intento de venta de un producto descatalogado
]
"""
   A.Convierte las listas iniciales en un conjunto de categorías y un diccionario
    realizando el casting de tipos.
    """
def preparar_estructuras(categorias_lista:list, ids_lista:list, datos_lista:list):
    categorias_set:list = set(categorias_lista)
    catalogo_dict:dict = {}
    productos = zip(ids_lista, datos_lista)
    for id, datos in productos:
        catalogo_dict[id] = {
            "nombre": datos[0],
            "categoria": datos[1],
            "precio": float(datos[2]),
            "stock": int(datos[3])
        }
    return categorias_set, catalogo_dict




categorias, catalogo = preparar_estructuras(categorias_lista, ids_lista, datos_lista)
print("CATEGORIAS")
print(categorias)


print("\nCATALOGO")
for id_producto, info in catalogo.items():
    print(f"{id_producto}: {info}")
    
    
"""B. """