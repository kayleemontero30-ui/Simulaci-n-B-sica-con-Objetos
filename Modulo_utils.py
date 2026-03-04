import math
from clases import Espacio
ESPACIO_FUERA = Espacio("FUERA", (1,1))

def calcular_distancia(persona1, persona2):

    x1, y1= persona1.posicion
    x2, y2= persona2.posicion
    return math.sqrt((x1-x2)**2 +(y1-y2)**2)

def misma_posicion(persona1, persona2):
    return persona1.posicion == persona2.posicion and persona1.espacio == persona2.espacio

def contar_personas(espacio):
    contador = 0
    for p in espacio.personas:
        contador+= 1
    return contador
    
def adyacentes(p1,p2):
    x1,y1 = p1.posicion
    x2,y2= p2.posicion
    return abs(x1-x2) <= 1 and abs(y1-y2) <= 1 and (x1,y1) !=(x2,y2)

def obtener_personas_cercanas(persona, espacio, distancia):
    cercanas = []
    for p in espacio.personas:
        if p is persona:
            continue
        if calcular_distancia(persona, p) <= distancia:
            cercanas.append(p)
    return cercanas

def calcular_persona_mas_cercana(persona, espacio):
    mas_cercana = None
    mejor_dist = 999999
    for p in espacio.personas:
        if p is persona:
            continue
        d = calcular_distancia(persona, p)
        if d < mejor_dist:
            mejor_dist = d
            mas_cercana = p
    return mas_cercana




