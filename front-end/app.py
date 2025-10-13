# pip install fastapi uvicorn streamlit requests psycopg2 dotenv (baixar)
import streamlit as st
import requests

#Rodar o streamlit = python -m streamlit run app.py

# URL da APi do fastapi
API_url = "http://127.0.0.1:8000"

st.set_page_config(page_title="Gerenciador de Filmes", page_icon="🎬")

st.title("🍿 Gerenciador de Filmes")

#Menu lateral sidebar
menu = st.sidebar.radio ("Navegação", {"Catalogo"})


if menu == "Catalogo":
    st.subheader("Todos os filmes disponiveis 😲")
    response = requests.get(f" {API_url}/filmes")
    if response.status_code == 200:
        filmes = response.json().get("filmes", [])
        if filmes:
            for filme in filmes:
                st.write(f" **{filme['Titulo']}** ({filme['Ano']}) - {filme['Genero']} - ⭐{filme['Avaliação']} ")
        else:
            st.info("Nenhum filme cadastrado")
    else:
        st.error("Erro ao conectar com a API")