import streamlit as st 
st.title("Sistema de chamados")

#Criar a lista de chamadas 
if "chamados" not in st.session_state:
    st.session_state.chamados = []
#Abrir chamado 
st.subheader("Abrir chamado")
titulo=st.text_input("Título do chamado")
descricao=st.text_area("Descrição do serviço")

#Botão 
if st.button("Abrir chamado"):
    if titulo != "" and descricao != "":
        chamado = {
            "titulo":titulo,
            "descricao":descricao,
            "status": "Aberto"
        }
        st.session_state.chamados.append(chamado)
        st.success("Chamado aberto com sucesso")
