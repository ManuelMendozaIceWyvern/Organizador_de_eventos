import streamlit as st
import pandas as pd
import json
import models
from datetime import *

def delete_event():
    """Elimina eventos agendados"""
    st.header("Eliminar un evento")
    st.header("Tus eventos: ")
    try:
        with open("proyect1/main/data.json", "r") as f:
            events = json.load(f)
        df = pd.DataFrame(events)
        if 'inicio' in df.columns:
            df['inicio']= pd.to_datetime(df['inicio'])
        if 'fin' in df.columns:
            df['fin']= pd.to_datetime(df['fin'])
        st.dataframe(df)
    except (FileNotFoundError, json.JSONDecodeError):
        df = pd.DataFrame()
        st.dataframe(df)

    if len(events) > 1:
        st.subheader("Evento que desea eliminar: ")
        opcion = st.slider("Evento numero: ", 0, len(events)-1)
        if st.button("Eliminar evento"):
            del events[opcion]
            with open("proyect1/main/data.json", "w") as f:
                json.dump(events, f)
            st.rerun()
    
    elif len(events) == 1:
        st.subheader("Solo hay un evento.")
        if st.button("Eliminar el evento."):
            events = []
            with open("proyect1/main/data.json", "w") as f:
                json.dump(events, f)
            st.rerun()
    
    elif events == []:
        st.warning("No hay eventos para eliminar!")