# Página "Análise" do painel (agente analista do eval, plano de 05/12/2026).
# Aparece no menu pelo app.py (st.navigation), depois de "Executar".
#
# ETAPA 1 (esta): escolhe a execução, a base e a régua e mostra os FATOS.
#   Tudo é calculado em Python (fatos.py); nenhum modelo é chamado e nada é gravado.
# ETAPA 2 (T09): botão "Gerar análise": confere o Ollama fixado, pede ao modelo local a
#   redação, verifica os números citados e grava o Markdown em resultados/analises/.
#
# Analogia: o boletim antes do parecer. Primeiro a secretaria entrega as notas
# conferidas (os fatos); só depois um professor escreve o comentário sobre elas.
# "Python calcula, o modelo redige."

import streamlit as st

import os

import ambiente                                      # versão exigida e pergunta ao servidor
import analisar                                      # fatos_em_markdown(), montar_markdown()
import fatos                                         # leitura do CSV e cálculo dos fatos
import redator                                       # redigir() e verificação dos números

st.set_page_config(page_title="Análise de uma execução", layout="wide")

REGUAS = ["normal", "neutra", "dirigida"]
AJUDA_REGUAS = {
    "normal": "Normal: 0 perdas de casos estáveis, pelo menos 2 ganhos de estável e total que não cai.",
    "neutra": "Neutra: para uma trava que implementa regra explícita; 0 perdas e total que não cai, sem exigir ganhos.",
    "dirigida": "Dirigida: mira um caso declarado antes; 0 perdas, total que não cai e o caso-alvo subindo pelo menos 2 ordens.",
}

st.title("Análise de uma execução")
st.caption("Python calcula, o modelo redige. Os fatos abaixo não usam modelo; a redação só começa no botão.")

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

# --- Análise redigida pelo modelo (etapa 2) ---
st.subheader("Análise redigida pelo modelo")
st.caption("A geração leva de 30 s a alguns minutos (a primeira carrega o modelo). "
           "Não gere com uma execução do benchmark em andamento: o tempo medido por ela seria afetado.")

versao_servidor = ambiente.versao_ollama()   # texto da versão, ou None se ninguém responder
servidor = os.environ.get("OLLAMA_HOST", ambiente.SERVIDOR_OLLAMA)
ollama_ok = versao_servidor == ambiente.VERSAO_OLLAMA

if versao_servidor is None:
    st.warning(f"O Ollama {ambiente.VERSAO_OLLAMA} não está ligado em {servidor}. "
               "Abra o painel pelo atalho **Benchmark de agentes**, que liga o servidor, "
               "ou rode `.\\iniciar_ollama.bat` num terminal.")
elif not ollama_ok:
    st.warning(f"O servidor em {servidor} está na versão {versao_servidor}, mas o benchmark exige a "
               f"{ambiente.VERSAO_OLLAMA}. Outra versão muda as respostas e quebra a comparação "
               "com o histórico.")

# Chave da combinação: o resultado guardado só aparece para a mesma escolha.
chave = (versao, base, regua, alvo)

if ollama_ok:
    gerar = st.button("Gerar análise", type="primary")
else:
    gerar = st.button("Gerar análise", disabled=True)

if gerar:
    try:
        with st.spinner("Pedindo a análise ao modelo local..."):
            redacao = redator.redigir(dados)
            sem_lastro = redator.numeros_sem_lastro(redacao["texto"], dados)
            regua_errada = redator.afirmacoes_erradas_da_regua(redacao["texto"], dados)
            casos_errados = redator.afirmacoes_erradas_sobre_casos(redacao["texto"], dados)
            markdown = analisar.montar_markdown(dados, redacao, sem_lastro, versao_servidor,
                                                regua_errada, casos_errados)
            caminho = analisar.gravar_analise(markdown, versao, base)
        st.session_state["analise_gerada"] = {
            "chave": chave, "redacao": redacao, "sem_lastro": sem_lastro, "regua_errada": regua_errada,
            "casos_errados": casos_errados, "caminho": caminho}
    except Exception as erro:  # qualquer falha do modelo ou da gravação
        st.session_state.pop("analise_gerada", None)
        st.error(f"Não foi possível gerar a análise: {erro}")

guardada = st.session_state.get("analise_gerada")
if guardada and guardada["chave"] == chave:
    redacao = guardada["redacao"]
    st.markdown(redacao["texto"])
    if guardada["sem_lastro"]:
        st.warning("Números do texto que não existem nos fatos: "
                   + ", ".join(guardada["sem_lastro"]) + ".")
    else:
        n = len(redator.numeros_do_texto(redacao["texto"]))
        st.success(f"Todos os {n} números citados existem nos fatos.")
    if guardada["regua_errada"]:
        itens = "\n".join(f'- "{i["trecho"]}" — fato: {i["fato"]}' for i in guardada["regua_errada"])
        st.warning("Afirmações sobre a régua que contradizem os fatos:\n\n" + itens)
    else:
        st.success("Nenhuma afirmação sobre a régua contradiz os fatos.")
    # .get: um resultado guardado antes desta conferência não tem a chave.
    if guardada.get("casos_errados"):
        itens = "\n".join(f'- "{i["trecho"]}" — fato: {i["fato"]}' for i in guardada["casos_errados"])
        st.warning("Afirmações sobre os casos que contradizem os fatos:\n\n" + itens)
    else:
        st.success("Nenhuma afirmação sobre os casos contradiz os fatos.")
    st.caption(f"Gravada em {guardada['caminho']}")
    st.caption(f"{redacao['tokens_entrada']} tokens de entrada, {redacao['tokens_saida']} de saída, "
               f"{redacao['tempo_s']} s.")
