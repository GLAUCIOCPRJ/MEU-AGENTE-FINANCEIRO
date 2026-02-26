import streamlit as st
import pandas as pd

# --- CONFIGURAÇÃO DE SEGURANÇA ---
SENHA_MESTRE = "suasenha123" # ALTERE ISSO DEPOIS

def check_password():
    if "password_correct" not in st.session_state:
        st.text_input("Digite a senha para acessar seu Patrimônio:", type="password", on_change=password_entered, key="password")
        return False
    return st.session_state["password_correct"]

def password_entered():
    if st.session_state["password"] == SENHA_MESTRE:
        st.session_state["password_correct"] = True
        del st.session_state["password"]
    else:
        st.error("Senha incorreta!")

# --- INÍCIO DO APP ---
if check_password():
    st.title("💰 Guardião de Patrimônio")
    st.sidebar.header("Menu de Gestão")
    
    aba = st.sidebar.selectbox("O que vamos analisar?", ["Resumo Geral", "Ações & FIIs", "Gastos & Contracheque", "Estratégia para Riqueza"])

    if aba == "Resumo Geral":
        st.subheader("Visão Geral da sua Liberdade Financeira")
        st.info("Aqui faremos o levantamento do seu patrimônio total.")
        # Simulação de dados
        col1, col2 = st.columns(2)
        col1.metric("Patrimônio Total", "R$ 0,00", "0%")
        col2.metric("Renda Passiva Mensal", "R$ 0,00", "0%")

    elif aba == "Gastos & Contracheque":
        st.subheader("Análise de Fluxo de Caixa")
        arquivo_cc = st.file_uploader("Subir PDF do Contracheque ou Planilha de Gastos", type=['pdf', 'xlsx', 'csv'])
        if arquivo_cc:
            st.success("Arquivo recebido! Iniciando análise de otimização de gastos...")

    elif aba == "Estratégia para Riqueza":
        st.subheader("Plano de Voo: Rumo ao Milhão")
        st.write("Com base nos seus gastos, o Agente calculará o aporte ideal.")
        # Aqui entra a lógica de IA que discutimos
