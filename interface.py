import streamlit as st
from agent import run_agent
st.title("EduAgent")
user_input = st.text_input("Posez votre question")
if user_input:
    response=run_agent(user_input)
    st.text(response)
