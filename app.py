import streamlit as st

# Configuração da Página
st.set_page_config(page_title="Guardião de Patrimônio", layout="wide")

# --- SEGURANÇA ---
if "autenticado" not in st.session_state:
    st.session_state.autenticado = False

def login():
    st.title("🔐 Acesso Restrito")
    senha = st.text_input("Digite a senha para acessar seu Patrimônio:", type="password")
    if st.button("Entrar"):
        if senha == "12345": # Você pode mudar essa senha aqui
            st.session_state.autenticado = True
            st.rerun()
        else:
            st.error("Senha incorreta!")

if not st.session_state.autenticado:
    login()
else:
    # --- INTERFACE DO AGENTE ---
    st.sidebar.title("💰 Menu de Gestão")
    aba = st.sidebar.selectbox("O que vamos fazer?", ["Resumo Geral", "Lançar Investimentos", "Consultar Agente IA"])

    if aba == "Resumo Geral":
        st.title("💰 Visão Geral da sua Liberdade")
        col1, col2 = st.columns(2)
        col1.metric("Patrimônio Total", "R$ 0,00", "+0%")
        col2.metric("Renda Passiva Mensal", "R$ 0,00", "+0%")
        st.info("Dica: Use o menu lateral para cadastrar seus primeiros ativos.")

    elif aba == "Lançar Investimentos":
        st.title("📝 Cadastro de Ativos")
        tipo = st.selectbox("Tipo", ["FII", "Ação", "Tesouro"])
        ticker = st.text_input("Código (Ex: HGLG11)").upper()
        qtd = st.number_input("Quantidade", min_value=0)
        preco = st.number_input("Preço Médio (R$)", min_value=0.0)
        
        if st.button("Salvar no Portfólio"):
            st.success(f"Ativo {ticker} registrado com sucesso!")

    elif aba == "Consultar Agente IA":
        st.title("🤖 Consultoria do Agente")
        pergunta = st.chat_input("Pergunte algo sobre seus investimentos...")
        if pergunta:
            st.write(f"👤 Você: {pergunta}")
            st.write("🤖 Agente: Estou analisando o mercado para você. Como ainda não temos dados reais salvos, recomendo começar focando em FIIs de tijolo com bom histórico.")

    # Botão de Logoff no final do menu
    if st.sidebar.button("Sair / Bloquear"):
        st.session_state.autenticado = False
        st.rerun()
