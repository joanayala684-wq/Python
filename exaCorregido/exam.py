# ==============================================================================
# 1. DATOS DE PARTIDA 
# ==============================================================================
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

#Me da error al intentar llamar a las funciones por el tipado

# 1. Preparar estructuras iniciales

def preparar_estructuras(categoria_lista: list[str], ids_lista: list[str], datos_lista: list[list]):
        
        categoria_set =set(categoria_lista)
        catalogo_dict: dict[dict, dict] = {}
        lista_claves: list[str]=["nombre", "categoria", "precio", "stock"]
        estructura:tuple=()
        dict_valor = dict(zip(lista_claves, datos_lista))
        for datos in dict_valor:
            nombre=datos["nombre"]
            categoria=datos["categoria"]
            precio=float(datos["precio"])
            stock=int(datos["stock"])
            dict_valor.update({"nombre" : nombre, "categoria": categoria, "precio" : precio, "stock": stock})
        catalogo_dict=dict(zip(ids_lista, dict_valor))
            
        estructura = tuple(zip(categoria_set, catalogo_dict))
        return estructura





# 2. Obtener categorías con ventas efectivas
def get_categorias_vendidas(ventas_list: list[tuple] , catalogo_dict:dict[list, dict]):
    categoria_ventas_exitosas=set()
    for venta in ventas_list:
        codigo, stock_venta, porcentaje=venta
        for id, valor in catalogo_dict.items():
            id_producto=id
            stock_producto=valor["stock"]
            if (codigo == id_producto and stock_venta < stock_producto):
                categoria_ventas_exitosas.add(valor["categoria"])                
    return categoria_ventas_exitosas





# 3. Procesar ventas y actualizar inventario

def procesar_ventas_y_actualizar_stock(ventas_list: list[tuple], catalogo_dict:dict[list, dict]):
    stock_cero=[]
    importe_total_ventas=0
    for venta in ventas_list:
            codigo, stock_venta, porcentaje=venta
            for id, valor in catalogo_dict.items():
                encontrado=False
                id_producto=id
                stock_producto=valor["stock"]
                if (codigo == id_producto):
                    if(stock_producto == 0 or stock_venta>stock_producto):
                        encontrado=True
                        print("[ERROR] Stock insuficiente para",valor["nombre"],"(", id, "). Solicitado: " , stock_venta, ", Disponible: ", stock_producto)
                    elif(stock_producto >= stock_venta and stock_venta > 0):
                        encontrado=True
                        porcentaje=porcentaje/100
                        total: [float] = stock_venta*valor["precio"]
                        total_final :[float] =total-(total*porcentaje)
                        importe_total_ventas+=total_final
                        print("[OK] Venta procesada: ", stock_venta, "x ", valor["nombre"], "(", id, ") -> ", total_final, "€")
                        stock_actualizado=stock_producto-stock_venta
                            
                        catalogo_dict.update({"nombre" : valor["nombre"], "categoria": valor["categoria"], "precio" : valor["precio"], "stock": stock_actualizado})
                        if (stock_actualizado == 0):
                            stock_cero.append(id)
            
            if (encontrado==False):
                print("[AVISO] EL producto", codigo, "no existe en el catalogo")
            
    tupla_informe: tuple[float, list[str]]=(importe_total_ventas, stock_cero)         
    return  tupla_informe  





# 4. Resumen de inventario por categoría
preparar_estructuras();
get_categorias_vendidas();
procesar_ventas_y_actualizar_stock();