import streamlit as st 
st.title("Sistema de chamados")

#Criar a lista de chamadas 
if "chamados" not in st.session_state:
    st.session_state.chamados = []
#Abrir chamado 
st.subheader("Abrir chamado")
titulo=st.text_input("Titulo do chamado")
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

st.subheader("Lista de chamados")
if len(st.session_state.chamados) ==0:
    st.warning("Nenhum cadastro aberto")

else: 
    for i,chamado in enumerate(st.session_state.chamados):
        st.write(f"{chamado['titulo']}")
        st.write(f"descricao{chamado['descricao']}")
        st.write(f"status:{chamado['status']}")

        #Alterar status
        novo_status = st.selectbox(
            "Alterar status",
            ["Aberto", "Em andamento", "Finalizado"],
            key=f"status{i}"
        )

        #Botão para alterar 
        if st.button("Atualizar status", key=f"bnt{i}"):
            st.session_state.chamados[i]["status"] = novo_status
            st.success("Status atualizado!")
            st.rerun()
        st.divider()

    