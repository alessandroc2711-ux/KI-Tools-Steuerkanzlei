import streamlit as st
from services.ai_service import ask_ai

def render():

    st.header("Mandanten Email Assistent")
    st.markdown(
        """
        Kopiere hier die Email eines Mandanten.  
        Der AI-Assistent erstellt eine professionelle Antwort auf Deutsch – kurz, freundlich und klar.  
        Perfekt, um Routineanfragen schnell und korrekt zu beantworten.
        """
    )

    email = st.text_area("Email des Mandanten")

    if st.button("Antwort generieren"):

        prompt = f"""
        Ein Mandant schreibt folgende Email an eine Steuerkanzlei:

        {email}

        Schreibe eine professionelle Antwort auf Deutsch.
        Kurz, freundlich und klar.
        """

        result = ask_ai(prompt)

        st.write(result)
