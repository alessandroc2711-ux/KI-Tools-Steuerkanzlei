import streamlit as st
from services.ai_service import ask_ai

def render():

    st.header("Beleg Klassifizierung")
    st.markdown(
        """
        Füge hier den Text oder die Details eines Belegs oder einer Rechnung ein.  
        Der AI-Assistent erkennt automatisch Typ, Lieferant, Datum, Kategorie und Mehrwertsteuersatz.  
        Ideal, um Belege schnell korrekt zuordnen zu können.
        """
    )

    text = st.text_area("Text der Rechnung / des Belegs")

    if st.button("Beleg analysieren"):

        prompt = f"""
        Analysiere diesen Beleg.

        Extrahiere:

        - Dokumenttyp
        - Lieferant
        - Datum
        - Kategorie
        - MwSt Satz

        Text:
        {text}

        Antworte strukturiert auf Deutsch.
        """

        result = ask_ai(prompt)

        st.write(result)
