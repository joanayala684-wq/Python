# ==============================================================================
#  BLOQUE A
# ==============================================================================


def construir_mapa_maestro(ubicacion_salas: dict, ficha_obras: dict) -> tuple[set, dict]:
    diccionario_maestro: dict[str, dict] = {}
    autores_set: set[str] = set()
    for codigo_obra, valor in ficha_obras.items():
        ubicacion_actual: tuple = buscar_ubicacion_obra(codigo_obra, ubicacion_salas)
        ciudades_visitadas: set = definir_ciudad(valor["historial_movimientos"])
        datos_base: tuple[str, str, int] = valor["datos_base"]
        tasacion: tuple[float, str] = valor["tasacion"]
        millones: float
        nivel_riesgo: str
        millones, nivel_riesgo = tasacion
        titulo: str
        autor: str
        anio_creacion: int 
        titulo, autor, anio_creacion = datos_base
        autores_set.add(autor)
        diccionario_maestro[codigo_obra] = {
            "titulo": titulo,
            "autor": autor,
            "seguro": millones,
            "riesgo": nivel_riesgo,
            "ubicacion_actual": ubicacion_actual,
            "ciudades_visitadas": ciudades_visitadas,
        }

    return autores_set, diccionario_maestro


def definir_ciudad(historial_movimientos: list) -> set:
    ciudades_visitadas: set = set()
    for lista in historial_movimientos:
        fecha, ciudad, ciudad2, procedencia = lista
        for c in (ciudad, ciudad2):
            if c != "Madrid":
                ciudades_visitadas.add(c)
    return ciudades_visitadas


def buscar_ubicacion_obra(codigo_obra: str, ubicacion_salas: dict) -> tuple:
    ubicacion: tuple = ("Almacen", 0, "Boveda Subterranea")

    for clave_sala, datos_sala in ubicacion_salas.items():
        planta, num_sala = clave_sala
        nombre_ala, aforo, lista_obras = datos_sala
        if codigo_obra in lista_obras:
            ubicacion = (planta, num_sala, nombre_ala)

    return ubicacion


# ==============================================================================
#  BLOQUE B
# ==============================================================================
def auditar_densidad_riesgo_salas(ubicacion_salas: dict, mapa_prado: dict) -> dict:
    auditoria: dict[str, tuple] = {}

    for clave, valor in ubicacion_salas.items():
        nombre_ala: str
        aforo_max_obras: int
        lista_codigos: list
        nombre_ala, aforo_max_obras, lista_codigos = valor
        seguro_total: float = 0.0
        riesgos: set[str] = set()

        for clave_obra, valor_obra in mapa_prado.items():
            if clave_obra in lista_codigos:
                seguro_total += valor_obra["seguro"]
                riesgos.add(valor_obra["riesgo"])
        num_obras: int = len(lista_codigos)
        datos: tuple = (num_obras, seguro_total, riesgos)
        auditoria[nombre_ala] = datos
    return auditoria


# ==============================================================================
#  BLOQUE 2
# ==============================================================================
def protocolo_traslados(nuevos_traslados: list, mapa_prado: dict, ubicacion_salas: dict) -> tuple:
    traslados_confirmados: list[tuple] = []
    resumen_tipo: dict[str, int] = {"INTERNO": 0, "EXTERNO": 0}

    for traslado in nuevos_traslados:
        encontrado: bool = False
        codigo: str = traslado[0]
        fecha: str = traslado[1]
        destino, sala = traslado[2]
        clave_sala_nueva: tuple = (destino, sala)
        tipo_movimiento: str = traslado[3]
        escolta: bool = traslado[4]

        for codigo_obra, valor in mapa_prado.items():
            if codigo == codigo_obra:
                encontrado = True
                planta_actual, sala_actual, _ = valor["ubicacion_actual"]
                clave_sala_antigua: tuple = (planta_actual, sala_actual)
                riesgo: str = valor["riesgo"]

                if riesgo == "ALTO" and escolta == False:
                    print("DENEGADO SEGURIDAD...SE EXIGE ESCOLTA ARMADA")
                else:
                    if tipo_movimiento == "INTERNO" and (destino, sala) in ubicacion_salas:
                        nombre_ala, aforo_max_obras, lista_codigos = ubicacion_salas[(destino, sala)]
                        if len(lista_codigos) < aforo_max_obras:
                            traslados_confirmados.append((codigo, fecha, destino, " - ", str(sala)))
                            if clave_sala_antigua in ubicacion_salas:  
                                ubicacion_salas[clave_sala_antigua][2].remove(codigo)
                            lista_codigos.append(codigo)
                            valor["ubicacion_actual"] = (destino, sala, nombre_ala)
                            resumen_tipo["INTERNO"] += 1

                    if tipo_movimiento == "EXTERNO":
                        traslados_confirmados.append((codigo, fecha, destino, " - ", str(sala)))
                        valor["ciudades_visitadas"].add(sala)
                        valor["ubicacion_actual"] = ("EXTERNO", 0, destino) 
                        if clave_sala_antigua in ubicacion_salas:
                            ubicacion_salas[clave_sala_antigua][2].remove(codigo)
                        resumen_tipo["EXTERNO"] += 1

        if not encontrado: 
            print(f"ERROR: Obra {codigo} no encontrada.")

    return (traslados_confirmados, resumen_tipo)
# ==============================================================================
#  BLOQUE 3
# ==============================================================================

def ranking_obras_viajeras(mapa_prado: dict) -> list:
    lista_ranking: list[tuple] = []
    for codigo_obra, valor in mapa_prado.items():
        num_ciudades_visitados: int = len(valor["ciudades_visitadas"])
        if num_ciudades_visitados >= 2:
            lista_ranking.append((num_ciudades_visitados, valor["titulo"], codigo_obra))

    lista_ordenada: list[tuple] = sorted(lista_ranking, reverse=True)
    return lista_ordenada