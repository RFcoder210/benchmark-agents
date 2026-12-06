# Página "Análise" do painel (agente analista do eval, plano de 05/12/2026).
# Aparece no menu pelo app.py (st.navigation), depois de "Executar".
#
# ETAPA 1 (esta): escolhe a execução, a base e a régua e mostra os FATOS.
#   Tudo é calculado em Python (fatos.py); nenhum modelo é chamado e nada é gravado.
# ETAPA 2 (próxima, T09): botão que pede ao modelo local a redação da análise.
#
# Analogia: o boletim antes do parecer. Primeiro a secretaria entrega as notas
# conferidas (os fatos); só depois um professor escreve o comentário sobre elas.
# "Python calcula, o modelo redige."

import streamlit as st

import analisar                                      # fatos_em_markdown()
import fatos                                         # leitura do CSV e cálculo dos fatos

st.set_page_config(page_title="Análise de uma execução", layout="wide")

REGUAS = ["normal", "neutra", "dirigida"]
AJUDA_REGUAS = {
    "normal": "Normal: 0 perdas de casos estáveis, pelo menos 2 ganhos de estável e total que não cai.",
    "neutra": "Neutra: para uma trava que implementa regra explícita; 0 perdas e total que não cai, sem exigir ganhos.",
    "dirigida": "Dirigida: mira um caso declarado antes; 0 perdas, total que não cai e o caso-alvo subindo pelo menos 2 ordens.",
}

st.title("Análise de uma execução")
st.caption("Python calcula, o modelo redige. Nesta etapa só aparecem os fatos, sem modelo.")

# --- Dados: o CSV é lido uma vez (rótulos ocultos já são descartados na leitura) ---
linhas = fatos.ler_linhas()
disponiveis = fatos.execucoes_disponiveis(linhas)
if not disponiveis:
    st.info("Ainda não há execuções completas (3 ordens por caso) em resultados/resultados.csv.")
    st.stop()

# Da mais recente para a mais antiga (execucoes_disponiveis vem em ordem cronológica).
opcoes = list(reversed(disponiveis))
indice_base = opcoes.index(fatos.BASE_OFICIAL) if fatos.BASE_OFICIAL in opcoes else 0

# --- Escolhas do usuário ---
col1, col2 = st.columns(2)
versao = col1.selectbox("Execução", opcoes, index=0)
base = col2.selectbox("Base", opcoes, index=indice_base)

regua = st.radio("Régua", REGUAS, horizontal=True)
st.caption(AJUDA_REGUAS[regua])

alvo = None
if regua == "dirigida":
    casos_base = sorted(fatos.acertos_por_caso(fatos.linhas_da_execucao(linhas, base)))
    alvo = st.selectbox("Caso-alvo", casos_base)

# --- Avisos de interpretação ---
if versao == base:
    st.caption("Comparação consigo mesma: não há ganhos nem perdas por construção.")
if "-" in versao:
    st.caption("Lote de calibração: a pergunta é se ela repete a base, não se é aprovada.")

# --- Fatos ---
try:
    dados = fatos.montar_fatos(versao, base, neutra=(regua == "neutra"), alvo=alvo)
except ValueError as erro:
    st.error(str(erro))
    st.stop()

comp = dados["comparacao"]
m1, m2, m3 = st.columns(3)
m1.metric(f"Acertos de {versao}", f"{dados['versao']['acertos']}/{dados['versao']['total']}")
m2.metric(f"Acertos de {base}", f"{dados['base']['acertos']}/{dados['base']['total']}")
m3.metric("Decisão da régua",
          f"APROVAR {versao}" if comp["aprovada"] else f"MANTER {base}")

st.markdown(analisar.fatos_em_markdown(dados))
