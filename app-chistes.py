import streamlit as st
import requests

st.set_page_config(page_title="Chistes en Español", page_icon="😂", layout="centered")
st.title("🤣 Generador de chistes en español")

# Pedir al usuario cuántos chistes quiere
num_chistes = st.number_input("¿Cuántos chistes quieres?", min_value=1, max_value=20, value=1, step=1)

if st.button("Generar chistes"):
    for i in range(num_chistes):
        url = "https://v2.jokeapi.dev/joke/Any?lang=es&safe-mode"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            tipo = data.get("type", "")
            
            st.markdown(f"### Chiste {i+1}")
            
            if tipo == "single":
                st.write(f"**{data.get('joke', '')}**")
            elif tipo == "twopart":
                st.write(f"**{data.get('setup', '')}**")
                st.write(f" — {data.get('delivery', '')}")
            else:
                st.error("No se pudo interpretar el chiste.")

            categoria = data.get("category", "")
            if categoria:
                st.caption(f"Categoría: {categoria}")
        else:
            st.error(f"⚠️ Error al obtener el chiste {i+1}.")
