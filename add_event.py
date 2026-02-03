import streamlit as st
import pandas as pd
import json
import models
from datetime import *
import verificar_fecha as v_f

def add_event():
    """La funcion que agrega los eventos al calendario"""
    st.header("Agregar un evento")
    nombre_evento = st.selectbox(
        'Elija el evento: ', 
        ['Partido de futbol', 'Partido de basquet',
        'Partido de volleyball', 'Partido de tennis',
        'Partido de baseball']
    )   
    if nombre_evento == 'Partido de futbol':
        duracion_evento = 2
        deporte_evento = 'futbol'
    if nombre_evento == 'Partido de basquet':
        duracion_evento = 1
        deporte_evento = 'basquet'
    if nombre_evento == 'Partido de volleyball':
        duracion_evento = 1
        deporte_evento = 'volleyball'
    if nombre_evento == 'Partido de tennis':
        duracion_evento = 2
        deporte_evento = 'tennis'
    if nombre_evento == 'Partido de baseball':
        duracion_evento = 3
        deporte_evento = 'baseball'
    
    with open("proyect1/main/res.json") as f:
                    recursos = json.load(f)

    terreno_evento = st.selectbox(
        'Elija el terreno para desarrollar el evento',
        [i["nombre"] for i in recursos if i["tipo"]=="terreno"]
    )
    for i in recursos:
         if i["nombre"]==terreno_evento:
              deporte_terreno = i["deporte"]
    if not deporte_evento==deporte_terreno:
         st.error("No puede realizar este evento en este terreno!")
    else:
        pelota_evento = st.selectbox(
            'Eliga una pelota para usar en el evento',
            [i["nombre"] for i in recursos if i["tipo"]=="pelota"]
        )
        for i in recursos:
             if i["nombre"]==pelota_evento:
                  deporte_pelota = i["deporte"]
        if not deporte_evento==deporte_pelota:
             st.error("No puedes usar este tipo de pelota en este evento!")
        else:
            arbitro_evento = st.selectbox(
                'Elija al arbitro para el evento',
                [i["nombre"] for i in recursos if i["tipo"]=="arbitro"]
            )
            for i in recursos:
                 if i["nombre"]==arbitro_evento:
                    deporte_arbitro = i["deporte"]
            if not deporte_arbitro==deporte_evento:
                 st.error("Este arbitro no sabe arbitrar este tipo de evento!")
            else:
                silbato_evento = st.selectbox(
                    'Elija un silbato para que el arbitro utilice',
                    [i["nombre"] for i in recursos if i["tipo"]=="silbato de arbitraje"]
                )
                for i in recursos:
                    if i["nombre"]==silbato_evento:
                        arbitro_silbato = i["deporte"]
                if not arbitro_evento==arbitro_silbato:
                    st.error("A este arbitro no le gusta usar este silbato!")
                else:
                    fecha_evento = st.date_input('Elija una fecha: ', min_value=date.today())
                    hora_inicio = st.time_input('Selecciona la hora de inicio: ', value=time(8, 0))

                    segundos_hora_i = hora_inicio.hour*3600 + hora_inicio.minute*60 + hora_inicio.second
                    segundos_hora_f = duracion_evento*3600
                    total_segundos = segundos_hora_i + segundos_hora_f
                    hora_final = time(((total_segundos//3600)%24),((total_segundos%3600)//60),(total_segundos%60))

                    if hora_inicio < time(8, 0) or hora_inicio > time(18, 0) or hora_final > time(18, 0):
                        st.error("La instalacion abre a las 8:00 y cierra a las 18:00")
                    else:
                        fecha_evento_completa = datetime.combine(fecha_evento, hora_inicio)
                        fin_evento = fecha_evento_completa + timedelta(hours=duracion_evento)

                        st.write("Fecha de inicio: ", fecha_evento_completa)
                        st.write("Fecha de final: ", fin_evento)

                        if st.button("Agendar evento"):
                            nuevo_evento = models.Event(nombre_evento, fecha_evento_completa, fin_evento)
                            
                            if v_f.verificar_reserva(nuevo_evento):
                                with open("proyect1/main/data.json") as f:
                                    data = json.load(f)

                                nuevo_evento_diccionario = nuevo_evento.to_dictionary()
                                data.append(nuevo_evento_diccionario)

                                with open("proyect1/main/data.json", "w") as f:
                                    json.dump(data, f, indent=4)

                                st.success("Evento agendado!")
                            else:
                                st.error("En este horario hay un evento que utiliza estos recursos!")