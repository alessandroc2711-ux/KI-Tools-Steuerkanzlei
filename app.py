import streamlit as st

from modules import finanzamt_analyzer
from modules import email_assistant
from modules import beleg_classifier

st.set_page_config(page_title="KI Tools Steuerkanzlei")

st.title("KI Tools für Steuerkanzleien")

tool = st.sidebar.selectbox(
    "Tool auswählen",
    [
        "Finanzamt Analyse",
        "Email Assistent",
        "Beleg Klassifizierung"
    ]
)

if tool == "Finanzamt Analyse":
    finanzamt_analyzer.render()

elif tool == "Email Assistent":
    email_assistant.render()

elif tool == "Beleg Klassifizierung":
    beleg_classifier.render()
