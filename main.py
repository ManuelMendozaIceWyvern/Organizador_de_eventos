import streamlit as st
from datetime import *
import pandas as pd
import json
import models
import add_event as add_e
import del_event as del_e
import verificar_fecha as v_f

st.set_page_config(page_title='Organizador de eventos', page_icon='⚽',layout="wide")

def main():
    """La funcion que inicializa el proyecto"""
    st.markdown("""
        <style>
            .stApp {
                background-color: #2E7D32;
            }
            
            section[data-testid="stSidebar"] {
                background-color: #4CAF50 !important;
            }
            
            section[data-testid="stSidebar"] * {
                color: white !important;
            }
            
            section[data-testid="stSidebar"] button {
                background-color: #388E3C;
                color: white;
                border: none;
            }
            
            section[data-testid="stSidebar"] button:hover {
                background-color: #1B5E20;
            }
        </style>
        """, unsafe_allow_html=True)
    menu_option = st.sidebar.selectbox("Menu",
                         ["Eventos", "Agregar Evento", "Eliminar Evento"])
    if menu_option == "Eventos":
        st.title("Organizador de Eventos")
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
        
        st.header("Almacen de recursos: ")
        try:
            with open("proyect1/main/res.json", "r") as f:
                recursos = json.load(f)
            df_res = pd.DataFrame(recursos)
            st.dataframe(df_res)
        except (FileNotFoundError, json.JSONDecodeError):
            df_res = pd.DataFrame()
            st.dataframe(df_res)
        

    elif menu_option == "Agregar Evento":
        st.title("Agregar eventos")
        add_e.add_event()

    elif menu_option == "Eliminar Evento":
        st.title("Eliminar Evento")
        del_e.delete_event()

main()