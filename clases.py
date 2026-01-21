import streamlit as st
import pandas as pd 

def Registrar_Clases(nombreClase, maestro, campus, hora_registro, hora_inicio, hora_final, aula ):
     tabla={
        "Nombre_Clase": nombreClase,
        "Nombre_Maestro": maestro,
        "Campus":campus,
        "Registro": hora_registro,
        "Inicio": hora_inicio,
        "Final": hora_final,
        "Aula": aula,
    }
     
     st.session_state.table_data=pd.concat(
        [st.session_state.table_data, 
        pd.DataFrame([tabla,])],
        ignore_index=True
    )
if "table_data" not in st.session_state:
    st.session_state.table_data=pd.DataFrame(
        columns=["Nombre_Clase", "Nombre_Maestro", "Campus", "Registro", "Inicio", "Final", "Aula"]
    )




st.title("Registro de Clases")     
with st.form("Registro_Clases"):
    nombreClase=st.selectbox("Seleccione el nombre de la clase", ["Español", "Matematicas", "Ciencias Sociales"])
    campus=st.selectbox("Ingrese el Campus", ["Tegucigalpa", "San Pedro Sula"])
    maestro=st.selectbox("Seleccione un Maestro", ["Juan Peres", "Leticia Martines", "Juana Quiroz"])
    hora_registro=st.datetime_input("Registro")
    hora_inicio=st.datetime_input("Inicio de clases")
    hora_final=st.datetime_input("Fin de clases")
    aula = st.selectbox("Aula", [100, 101, 102])
    Registrar_button=st.form_submit_button("Registrar Clase")


if Registrar_button:
    if nombreClase == "":
        st.warning("Ingrese el nombre de la clase")
    elif hora_inicio >= hora_final:
        st.error("La hora de inicio debe ser menor que la hora final")
    else:
        Registrar_Clases(nombreClase, maestro, campus, hora_registro, hora_inicio, hora_final, aula)
        st.success("Clase registrada correctamente")

st.subheader("Clases Registradas")
st.dataframe(st.session_state.table_data)
