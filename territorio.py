""" AYUDA DE LA IA

Quiero rellenar un objeto con los datos de mi CSV para no rellenar manualmente provincia por provincia con sus valores.

"""

import json

import pandas as pd
from shapely.geometry import Point, shape

from mes import Mes
from provincia import Provincia

class Territorio:
    def __init__(self, nombre: str, latitud: float, longitud: float):
        self.nombre = nombre
        self.latitud = latitud
        self.longitud = longitud

        datos = pd.read_csv("data2.csv")
        punto = Point(longitud, latitud)
        distancias = datos["geojson"].apply(lambda geo: shape(json.loads(geo)).distance(punto))
        fila = datos.loc[distancias.idxmin()]

        self.__irradiacion_por_mes = {}
        for mes in Mes:
            self.__irradiacion_por_mes[mes] = float(fila[mes.value])

    def irradiacion_diaria(self, mes: Mes) -> float:
        return self.__irradiacion_por_mes[mes]


def territorio_desde(provincia: Provincia) -> Territorio:
    datos = pd.read_csv("data2.csv")

    # Busca la capital por el ID definido en el enum Provincia.
    for geojson in datos["geojson"]:
        ciudad = json.loads(geojson)
        if ciudad["id"] == provincia.value:
            longitud, latitud = ciudad["coordinates"]
            return Territorio(ciudad["nombre"], latitud, longitud)

    # Solo se ejecuta si ninguna fila coincide.
    raise ValueError(f"Ciudad desconocida: {provincia.value}")

