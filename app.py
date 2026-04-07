import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Agente do 1 Milhão", page_icon="🚀")

st.title("🚀 Agente do 1 Milhão")
st.subheader("Seu mentor digital")

api_key = st.text_input("Digite sua API do Google", type="password")

if api_key:
    genai.configure(api_key=api_key)

    nicho = st.text_input("Qual nicho?")
    publico = st.text_input("Quem é seu público?")
    aparecer = st.selectbox("Vai aparecer?", ["Sim", "Não"])

    if st.button("Gerar plano"):
        model = genai.GenerativeModel("gemini-1.5-pro")

        prompt = f"""
        Crie um plano completo de produto digital:

        Nicho: {nicho}
        Público: {publico}
        Aparecer: {aparecer}

        Inclua:
        ideia, produto, copy, whatsapp, email, lançamento e lucro
        """

        resposta = model.generate_content(prompt)

        st.write(resposta.text)
