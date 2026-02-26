import streamlit as st
import pandas as pd
from datetime import datetime

# Configuração da Página
st.set_page_config(page_title="Guardião de Patrimônio Pro", layout="wide")

# Segurança
if "autenticado" not in st.session_state:
    st.session_state.autenticado = False

if not st.session_state.autenticado:
    st.title("🔐 Acesso Restrito")
    senha = st.text_input("Senha:", type="password")
    if st.button("Acessar"):
        if senha == "12345": 
            st.session_state.autenticado = True
            st.rerun()
else:
    # --- MENU LATERAL ---
    st.sidebar.title("💎 Gestão Inteligente")
    opcao = st.sidebar.selectbox("Escolha uma área:", 
        ["Painel Geral", "Contracheque & Renda", "Gastos Mensais", "Investimentos", "Biblioteca", "Exportar Relatórios"])

    # --- NOVA ÁREA: EXPORTAR RELATÓRIOS ---
    if opcao == "Exportar Relatórios":
        st.title("📄 Gerar Relatórios da Carteira")
        st.write("Selecione o período para consolidar seus dados em um arquivo.")

        col1, col2 = st.columns(2)
        mes = col1.selectbox("Mês", ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"])
        ano = col2.selectbox("Ano", [2024, 2025, 2026])

        tipo_relatorio = st.radio("Formato do Relatório", ["Resumo Mensal (PDF/HTML)", "Tabela de Ativos (Excel/CSV)"])

        st.divider()
        
        # Simulação de dados para o relatório
        dados_relatorio = f"""
        --- RELATÓRIO PATRIMONIAL: {mes}/{ano} ---
        Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}
        
        1. RESUMO FINANCEIRO
        - Total de Entradas: R$ 0,00
        - Total de Gastos: R$ 0,00
        - Saldo Líquido: R$ 0,00
        
        2. INVESTIMENTOS
        - Ativos Cadastrados: Nenhum dado disponível no período.
        
        3. PARECER DO AGENTE IA
        - Mantenha sua reserva de emergência atualizada antes de novos aportes.
        -------------------------------------------
        """

        if st.button("Gerar Relatório"):
            st.text_area("Prévia do Relatório", dados_relatorio, height=200)
            
            # Botão de Download Real
            st.download_button(
                label="📥 Baixar Relatório Agora",
                data=dados_relatorio,
                file_name=f"Relatorio_Patrimonial_{mes}_{ano}.txt",
                mime="text/plain"
            )
            st.info("Nota: Para salvar como PDF no celular, escolha 'Imprimir' e selecione 'Salvar como PDF' ao abrir o arquivo.")

    # --- (As outras abas permanecem iguais, basta manter o código anterior abaixo) ---
    elif opcao == "Painel Geral":
        st.title("📊 Resumo da sua Liberdade")
        st.write("Seus gráficos aparecerão aqui conforme você alimentar as abas de Renda e Gastos.")

    elif opcao == "Contracheque & Renda":
        st.title("📂 Gestão de Entradas")
        st.file_uploader("Suba seu contracheque (PDF)", type=["pdf"])
        
    elif opcao == "Gastos Mensais":
        st.title("📉 Controle de Gastos")
        st.number_input("Valor (R$)", min_value=0.0)

    elif opcao == "Investimentos":
        st.title("📈 Carteira de Investimentos")
        st.file_uploader("Subir Informe de Rendimentos (PDF)", type=["pdf"])

    elif opcao == "Biblioteca":
        st.title("📚 Fontes de Conhecimento")
        st.text_input("Link de site/artigo (URL)")
        st.file_uploader("Subir Livro ou Relatório (PDF)", type=["pdf"])

    # Logout
    if st.sidebar.button("Sair"):
        st.session_state.autenticado = False
        st.rerun()
