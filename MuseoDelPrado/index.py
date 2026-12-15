from funciones import *


# ==============================================================================
# 1. DATOS DE PARTIDA (ESTRUCTURAS ANIDADAS COMPLEJAS)
# ==============================================================================




# Clave: tupla (planta, num_sala)
# Valor: tupla (nombre_ala, aforo_max_obras, lista_codigos_obras)
ubicacion_salas: dict = {
    ("Planta 1", 12): ("Galería Central Velázquez", 2, ["P001174", "P001180"]),
    ("Planta 1", 15): ("Sala de los Boscos", 2, ["P002823"]),
    ("Planta 0", 4): ("Rotonda Goya", 3, ["P000742", "P000811"]),
}




# Clave: codigo_obra (str)
# Valor: dict con tuplas y listas de tuplas anidadas
ficha_obras: dict = {
    "P001174": {
        "datos_base": ("Las Meninas", "Diego Velázquez", 1656),
        "tasacion": (850.0, "ALTO"),
        "historial_movimientos": [
            ("1939-02-12", "Madrid", "Ginebra", "EXTERNO"),
            ("1939-09-09", "Ginebra", "Madrid", "EXTERNO"),
        ],
    },
    "P001180": {
        "datos_base": ("La rendición de Breda", "Diego Velázquez", 1635),
        "tasacion": (410.0, "MEDIO"),
        "historial_movimientos": [
            ("1998-05-10", "Madrid", "París", "EXTERNO"),
            ("2005-11-20", "París", "Londres", "EXTERNO"),
        ],
    },
    "P002823": {
        "datos_base": ("El jardín de las delicias", "El Bosco", 1500),
        "tasacion": (780.0, "ALTO"),
        "historial_movimientos": [
            ("2016-03-01", "Madrid", "Bolduque", "EXTERNO"),
        ],
    },
    "P000742": {
        "datos_base": ("El 3 de mayo en Madrid", "Francisco de Goya", 1814),
        "tasacion": (420.0, "ALTO"),
        "historial_movimientos": [
            ("1939-02-12", "Madrid", "Ginebra", "EXTERNO"),
            ("2008-04-15", "Madrid", "Nueva York", "EXTERNO"),
        ],
    },
    "P000811": {
        "datos_base": ("Saturno devorando a su hijo", "Francisco de Goya", 1820),
        "tasacion": (290.0, "BAJO"),
        "historial_movimientos": [],
    },
    "P009999": {
        "datos_base": ("Boceto Inédito", "Anónimo", 1700),
        "tasacion": (55.0, "BAJO"),
        "historial_movimientos": [],
    },
}




# Lista de tuplas con sub-tupla de destino:
# (codigo, fecha, (destino_planta_o_museo, sala_o_pais), tipo_movimiento, escolta)
nuevos_traslados: list = [
    ("P001174", "2026-12-15", ("Louvre", "Francia"), "EXTERNO", False),       # Falla: riesgo ALTO sin escolta
    ("P001174", "2026-12-16", ("Louvre", "Francia"), "EXTERNO", True),        # OK: sale de Sala 12 y añade Francia a su set
    ("P000811", "2026-12-17", ("Planta 1", 12), "INTERNO", False),            # OK: cabe en Sala 12 porque salió Las Meninas
    ("P002823", "2026-12-18", ("Planta 1", 12), "INTERNO", True),             # Falla: Sala 12 ya volvió a llenar su aforo (2/2)
    ("P001180", "2026-12-19", ("British Museum", "Reino Unido"), "EXTERNO", True), # OK: añade Reino Unido (tendrá 3 países)
    ("P000000", "2026-12-20", ("Planta 0", 4), "INTERNO", False),             # Falla: obra inexistente
]




# ==============================================================================
# 2. IMPLEMENTA AQUÍ TUS FUNCIONES (CON TIPADO ESTRICTO RA1)
# ==============================================================================
#  PRUEBA DEL BLOQUE A
# ==============================================================================
autores: set
mapa_prado: dict
autores, mapa_prado = construir_mapa_maestro(ubicacion_salas, ficha_obras)


print("AUTORES ÚNICOS EN EL PRADO:")
print(autores)

print("\nMAPA MAESTRO RECONSTRUIDO:")
codigo: str

for codigo in mapa_prado:
    obra: dict = mapa_prado[codigo]
    print(
        "Código:", codigo,
        "| Título:", obra["titulo"],
        "| Autor:", obra["autor"],
        "| Seguro:", obra["seguro"], "M€",
        "| Riesgo:", obra["riesgo"],
        "| Ubicación:", obra["ubicacion_actual"],
        "| Ciudades:", obra["ciudades_visitadas"],
    )

# ==============================================================================
#  PRUEBA  DEL BLOQUE B
# ==============================================================================
auditoria: dict = auditar_densidad_riesgo_salas(ubicacion_salas, mapa_prado)

print("\nAUDITORÍA DE RIESGO POR SALA:")
ala: str
datos_ala: tuple
for ala, datos_ala in auditoria.items():
    num_obras: int
    seguro_total: float
    riesgos: set
    num_obras, seguro_total, riesgos = datos_ala
    print("Ala:", ala, "| Obras:", num_obras, "| Seguro total:", seguro_total, "M€ | Riesgos:", riesgos)
# ==============================================================================
#  BLOQUE 2
# ==============================================================================
confirmados: list
resumen: dict
confirmados, resumen = protocolo_traslados(nuevos_traslados, mapa_prado, ubicacion_salas)

print("\n--- TRASLADOS CONFIRMADOS ---")
for t in confirmados:
    print(t)


print("\n--- RESUMEN POR TIPO ---")
print(resumen)


print("\n--- ESTADO FINAL SALAS ---")
for sala, info in ubicacion_salas.items():
    print(sala, "->", info)


print("\n--- ESTADO FINAL P001174 (EXTERNO) ---")
print(mapa_prado["P001174"])

# ==============================================================================
# BLOQUE 3
# ==============================================================================
ranking: list = ranking_obras_viajeras(mapa_prado)

print("\nRANKING DE OBRAS VIAJERAS (2 o más ciudades):")
puesto: tuple
for puesto in ranking:
    print(
        "Ciudades:", puesto[0],
        "| Título:", puesto[1],
        "| Código:", puesto[2],
    )