from funciones import *
# ==============================================================================
# EXAMEN DE RECUPERACIÓN – PROGRAMACIÓN EN PYTHON
# 2.º DAW – RA1, RA2 y RA4
# Temática: Mundo Viñeta – Gestión de una tienda especializada en cómics
# Puntuación total: 10 puntos
# ==============================================================================

# ==============================================================================
# 1. DATOS DE PARTIDA
# ==============================================================================
# Una tienda especializada en manga, cómics, novelas gráficas y artículos de
# coleccionismo necesita desarrollar un programa para gestionar su catálogo,
# procesar las ventas y controlar el valor económico de su inventario.
# La tienda organiza sus productos en diferentes secciones.
#
# Consideraciones:
# - secciones_tienda relaciona cada sección con los identificadores de sus productos.
# - fichas_comics contiene las características de cada producto.
# - ventas contiene las operaciones que deben procesarse.
# - Puede haber productos en las fichas que no estén asignados a ninguna sección.
# - Puede haber identificadores en las ventas que no existan en el catálogo.

# Secciones de la tienda: categoría -> lista de identificadores
secciones_tienda = {
    "Manga": ["M01", "M02", "M03"],
    "Superheroes": ["S01", "S02"],
    "Comic europeo": ["E01", "E02"],
    "Coleccionismo": ["C01", "C02"]
}

# Fichas de los productos:
# ID -> (titulo, autor, editorial, precio, stock)
fichas_comics = {
    "M01": ("One Piece Vol. 1", "Eiichiro Oda", "Planeta", "9.95", "8"),
    "M02": ("Chainsaw Man Vol. 1", "Tatsuki Fujimoto", "Norma", "8.50", "4"),
    "M03": ("Berserk Vol. 1", "Kentaro Miura", "Panini", "15.00", "2"),

    "S01": ("Batman: Año Uno", "Frank Miller", "ECC", "19.90", "3"),
    "S02": ("Spiderman: Blue", "Jeph Loeb", "Panini", "17.50", "5"),

    "E01": ("Blacksad Integral", "Juan Díaz Canales", "Norma", "32.00", "2"),
    "E02": ("Tintín en la Luna", "Hergé", "Juventud", "16.00", "6"),

    "C01": ("Figura Luffy", "Eiichiro Oda", "Bandai", "29.90", "3"),
    "C02": ("Funko Batman", "Funko", "Funko", "14.00", "1"),

    "X01": ("Artbook Coleccionista", "Hayao Miyazaki", "Planeta", "24.00", "2")
}

# Histórico de ventas:
# (id_producto, unidades_solicitadas, descuento_porcentaje)
ventas = [
    ("M01", 3, 10),
    ("C01", 1, 5),
    ("S01", 3, 0),
    ("M01", 6, 0),
    ("C02", 1, 0),
    ("X99", 1, 0),
    ("E01", 1, 15),
    ("M03", 2, 0),
    ("C01", 2, 0),
    ("X01", 1, 10)
]


# ==============================================================================
# 2. SE PIDE IMPLEMENTAR
# ==============================================================================

# ------------------------------------------------------------------------------
# A. Reconstrucción del catálogo (1 PUNTO)
# ------------------------------------------------------------------------------
# Implementa la función: preparar_catalogo(secciones_tienda, fichas_comics)
#
# La tienda necesita transformar las estructuras iniciales en otras que faciliten
# la gestión del inventario. Debes realizar las siguientes operaciones:
# 1. Obtener un conjunto con todas las secciones existentes en secciones_tienda.
# 2. Construir un diccionario llamado catalogo_dict cuya clave sea el
#    identificador del producto.
#
# El valor asociado a cada identificador será otro diccionario con las claves:
# - "titulo": título del producto.
# - "autor": autor o creador.
# - "editorial": editorial o fabricante.
# - "seccion": sección a la que pertenece.
# - "precio": precio de tipo float.
# - "stock": unidades disponibles de tipo int.
#
# Importante:
# - Para obtener la sección de cada producto tendrás que buscar su identificador
#   dentro de las listas almacenadas en secciones_tienda.
# - Si un producto no aparece en ninguna sección, su sección será "Almacen".
#
# RETORNA: una tupla (secciones_set, catalogo_dict).


# ------------------------------------------------------------------------------
# B. Procesamiento de datos y análisis (7 PUNTOS)
# ------------------------------------------------------------------------------

# --- B.1. Obtener secciones con ventas efectivas (2,5 PUNTOS) ---
# Implementa la función: obtener_secciones_vendidas(ventas, catalogo_dict)
#
# La tienda quiere conocer qué secciones han generado ventas que se pueden
# atender correctamente. Recorre la lista de ventas y comprueba:
# 1. Que el identificador del producto exista en el catálogo.
# 2. Que el stock disponible sea suficiente para atender las unidades
#    solicitadas en esa venta.
#
# Cuando se cumplan ambas condiciones, incorpora la sección correspondiente a
# un conjunto.
#
# RETORNA: un set con las secciones que tienen al menos una venta efectiva
#          (sin secciones repetidas).


# --- B.2. Procesar ventas y actualizar inventario (3 PUNTOS) ---
# Implementa la función: procesar_ventas(ventas, catalogo_dict)
#
# La tienda necesita procesar todas las operaciones del histórico y actualizar
# las existencias. Recorre la lista de ventas y aplica las condiciones:
#
# 1. Comprobación del producto:
#    - Si el identificador no existe en el catálogo: no se procesa la venta y
#      se muestra un mensaje indicando que el producto no existe.
#
# 2. Comprobación del stock:
#    - Si el producto existe, comprueba si hay unidades suficientes.
#    - Si hay stock suficiente, procesa la venta y actualiza las existencias.
#    - Si no hay stock suficiente, no se realiza la venta y se muestra un
#      mensaje indicando las unidades solicitadas y las disponibles.
#
# 3. Cálculo del importe:
#    - Para cada venta procesada correctamente, calcula el importe aplicando
#      el descuento correspondiente:
#      importe = precio * unidades * (1 - descuento / 100)
#    - Acumula los importes de todas las ventas realizadas correctamente.
#
# RETORNA: una tupla con dos elementos:
# - total_recaudado: importe total obtenido de las ventas procesadas.
# - productos_agotados: lista con los identificadores de los productos cuyo
#   stock haya quedado a cero después de procesar todas las operaciones
#   (sin identificadores repetidos).


# --- B.3. Informe económico por editorial (1,5 PUNTOS) ---
# Implementa la función: generar_informe_editoriales(catalogo_dict)
#
# La tienda quiere conocer cuánto dinero tiene invertido en productos de cada
# editorial. Recorre el catálogo y calcula el valor económico del stock restante:
# valor_producto = precio * stock
# Agrupa los resultados por editorial.
#
# RETORNA: un diccionario donde:
# - La clave será el nombre de la editorial.
# - El valor será la suma del valor económico de todos sus productos disponibles.


# ==============================================================================
# 3. PROGRAMA PRINCIPAL (MAIN)
# ==============================================================================
# Completa el programa principal respetando el orden indicado:
#
# 1. Preparación del catálogo:
#    - Llama a preparar_catalogo().
#    - Desempaqueta la tupla devuelta.
#    - Muestra las secciones y el catálogo generado.
## 1. Preparación del catálogo
secciones_set: set[str]
catalogo: dict[str, dict[str, str | float | int]]
secciones_set, catalogo = preparar_catalogo(secciones_tienda, fichas_comics)
print("Secciones:", secciones_set)
print("Catálogo:", catalogo)
# 2. Análisis de ventas:
#    - Llama a obtener_secciones_vendidas().
#    - Muestra las secciones que han registrado ventas efectivas.
## 2. Análisis de ventas
secciones_vendidas: set[str] = obtener_secciones_vendidas(ventas, catalogo)
print("\nSecciones con ventas efectivas:", secciones_vendidas)
# 3. Procesamiento de operaciones:
#    - Llama a procesar_ventas().
#    - Desempaqueta la tupla devuelta.
#    - Muestra el importe total recaudado.
#    - Muestra los productos agotados.
#recaudado: float
agotados: list[str]
recaudado, agotados = procesar_ventas(ventas, catalogo)
print(f"\nTotal recaudado: {recaudado:.2f} €")
print("Productos agotados:", agotados)
# 4. Informe económico:
#    - Llama a generar_informe_editoriales().
informe_editoriales: dict[str, float] = generar_informe_editoriales(catalogo)
print("\nValor económico por editorial:", informe_editoriales)