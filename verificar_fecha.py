import streamlit as st
import pandas as pd
import json
import models
from datetime import *

def verificar_reserva(evento):
    """Verifica que no colisionen 2 eventos"""
    evento = evento.to_dictionary()
    fecha_inicio_evento = evento["inicio"][:10]
    nombre_evento = evento["nombre"]
    hora_inicio_evento = int(evento["inicio"][11]+evento["inicio"][12]+
                             evento["inicio"][14]+evento["inicio"][15])
    hora_final_evento = int(evento["fin"][11]+evento["fin"][12]+
                             evento["fin"][14]+evento["fin"][15])

    with open("proyect1/main/data.json") as f:
        eventos = json.load(f)

    for i in eventos:
        if i["inicio"][:10] == fecha_inicio_evento:
            if i["nombre"] == nombre_evento:
                hora_inicial = int(i["inicio"][11]+i["inicio"][12]+
                                   i["inicio"][14]+i["inicio"][15])
                hora_final = int(i["fin"][11]+i["fin"][12]+
                                 i["fin"][14]+i["fin"][15])
                if (hora_inicio_evento < hora_final and hora_final_evento > hora_inicial):
                    return False
    return True