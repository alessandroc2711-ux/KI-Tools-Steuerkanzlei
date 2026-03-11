import streamlit as st
from services.ai_service import ask_ai

def render():

    st.header("Finanzamt Schreiben Analyse")
    st.markdown(
        """
        Füge hier den Text Ihres Schreibens vom Finanzamt ein.  
        Der AI-Assistent extrahiert automatisch den Dokumenttyp, die Fristen, die angeforderten Unterlagen 
        und schlägt die nächsten Schritte vor.  
        So behalten Sie den Überblick und wissen genau, was zu tun ist.
        """
    )

    text = st.text_area("Text aus dem Finanzamt-Schreiben einfügen")

    if st.button("Analyse starten"):

        prompt = f"""
        Analysiere dieses Schreiben vom Finanzamt.

        Extrahiere:

        - Dokumenttyp
        - Frist
        - Was verlangt das Finanzamt
        - Benötigte Unterlagen
        - Empfohlene nächste Schritte

        Text:
        {text}

        Antworte strukturiert auf Deutsch.
        """

        result = ask_ai(prompt)

        st.write(result)
