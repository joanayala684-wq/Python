
# ------------------------------------------------------------------------------
# A. Reconstrucción del catálogo (1 PUNTO)
# ------------------------------------------------------------------------------
def preparar_catalogo(secciones_tienda: dict[str, list], ficha_comics: dict[str, tuple])->tuple:
    preparar_catalogo: dict[str, dict]={}
    secciones: set[str]=set(secciones_tienda.keys())
    for cod_pro, valor in ficha_comics.items():
        titulo: str 
        autor: str
        editorial: str
        seccion: str = "Almacen"
        precio: float
        stock: int
        titulo, autor, editorial, precio, stock =valor
        seccion=definir_seccion(secciones_tienda, cod_pro)
        preparar_catalogo[cod_pro] = {
                    "titulo": titulo,
                    "autor": autor,
                    "editorial": editorial,
                    "seccion": seccion,
                    "precio": float(precio),
                    "stock": int(stock),
                }
        
    return secciones, preparar_catalogo
def definir_seccion (secciones_tienda: dict[str, list], cod: str)->str:
    seccion: str = "Almacen"
    for sec, valor in secciones_tienda.items():
        if cod in valor:
            seccion=sec
    return seccion        
# ------------------------------------------------------------------------------
# B. Procesamiento de datos y análisis (7 PUNTOS)
# ------------------------------------------------------------------------------
# --- B.1. Obtener secciones con ventas efectivas (2,5 PUNTOS) ---
def obtener_secciones_vendidas(ventas:list[tuple], catalogo_dict:dict[str, dict])->set:
    secciones_top : set[str]=set()
    for tup in ventas:
        unid: int
        descuento: int
        cod_pro, unid, descuento = tup
        for cod, valor in catalogo_dict.items():
            if cod==cod_pro and unid <= valor["stock"]:
                secciones_top.add(valor["seccion"])
    return secciones_top
# --- B.2. Obtener secciones con ventas efectivas (2,5 PUNTOS) ---
def procesar_ventas(ventas:list[tuple], catalogo_dict:dict[str, dict])->tuple:
    total_recaudado: float=0.0
    pro_agotados: list[str]=[]
    for tup in ventas:
        encontrado: bool=False
        unid: int
        descuento: int
        cod_pro, unid, descuento = tup
        for cod, valor in catalogo_dict.items():
            if cod==cod_pro:
                encontrado=True
                if unid <= valor["stock"]:
                    valor["stock"] = valor["stock"] - unid
                    importe: float = valor["precio"] * unid * (1 - descuento / 100)
                    total_recaudado += importe

                    if valor["stock"] == 0 and cod not in pro_agotados:
                        pro_agotados.append(cod)
                else:
                    print(
                    f"Stock insuficiente para {cod_pro}. Solicitadas: {unid},"
                    f" Disponibles: {valor['stock']}"
                    )
        if encontrado == False:
            print("El producto no existe")
    return (total_recaudado, pro_agotados)

# --- B.3. Informe económico por editorial (1,5 PUNTOS) ---
def generar_informe_editoriales(catalogo_dict)-> dict:
    por_editorial: dict[str, float]={}
    for cod, valor in catalogo_dict.items():
        editorial: str= valor["editorial"]
        precio: float = valor["precio"]
        stock: int= valor["stock"]
        valor_producto: float = precio *stock
        if editorial in por_editorial:
            por_editorial[editorial] += valor_producto
        else:
            por_editorial[editorial] = valor_producto
    return por_editorial