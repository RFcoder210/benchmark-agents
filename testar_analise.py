# Testes da página "Análise" (app_pages/analise.py), SEM navegador e SEM modelo.
# Execução:  .venv\Scripts\python testar_analise.py
# (os avisos "missing ScriptRunContext" na saída são normais em testes)
#
# Usa o AppTest do Streamlit. Para garantir que nenhum modelo seja chamado,
# redator.ollama.chat é trocado por uma função que falha durante todo o teste.

import glob
import os
import sys
import tempfile

from streamlit.testing.v1 import AppTest

import ambiente
import analisar
import fatos
import redator
from benchmark import ARQUIVO_CSV

PAGINA = "app_pages/analise.py"
resultados = []  # lista de (nome do teste, passou?, detalhe)


def conferir(nome, condicao, detalhe=""):
    resultados.append((nome, bool(condicao), detalhe))


def chat_proibido(*args, **kwargs):
    raise AssertionError("o modelo não pode ser chamado na página Análise ")


def textos(pagina):
    """Todo o texto visível relevante: markdown, legendas e métricas."""
    partes = [m.value for m in pagina.markdown] + [c.value for c in pagina.caption]
    for metrica in pagina.metric:
        partes.append(f"{metrica.label}: {metrica.value}")
    return "\n".join(partes)


def seletor(pagina, rotulo):
    achados = [s for s in pagina.selectbox if s.label == rotulo]
    return achados[0] if achados else None


def botao(pagina, rotulo):
    achados = [b for b in pagina.button if b.label == rotulo]
    return achados[0] if achados else None


def avisos(pagina):
    return "\n".join(w.value for w in pagina.warning)


def erros(pagina):
    return "\n".join(e.value for e in pagina.error)


def texto_falso(mensagens):
    return {"texto": "A execução acertou 44/45 casos e 987 foram perdidos.",
            "tokens_entrada": 100, "tokens_saida": 20}


def modelo_que_falha(mensagens):
    raise RuntimeError("falha simulada do redator")


def valor_metrica(pagina, inicio_rotulo):
    achados = [m for m in pagina.metric if m.label.startswith(inicio_rotulo)]
    return achados[0].value if achados else None


host_original = os.environ.get("OLLAMA_HOST", ambiente.SERVIDOR_OLLAMA)
chat_real = redator.ollama.chat
redator.ollama.chat = chat_proibido

stat_antes = os.stat(ARQUIVO_CSV)
analises_antes = set(glob.glob("resultados/analises/*"))

try:
    linhas = fatos.ler_linhas()
    disponiveis = fatos.execucoes_disponiveis(linhas)
    mais_recente = disponiveis[-1]

    # --- Abertura e padrões ---
    pagina = AppTest.from_file(PAGINA, default_timeout=60)
    pagina.run()
    conferir("abre sem exceção", not pagina.exception, str(pagina.exception))
    sel_exec, sel_base = seletor(pagina, "Execução"), seletor(pagina, "Base")
    conferir("seletores Execução e Base existem", sel_exec is not None and sel_base is not None)
    opcoes_todas = list(sel_exec.options) + list(sel_base.options)
    conferir("nenhuma opção contém 'oculto'", not any("oculto" in o for o in opcoes_todas))
    conferir("padrão da execução = a mais recente", sel_exec.value == mais_recente,
             f"{sel_exec.value} vs {mais_recente}")
    conferir("padrão da base = BASE_OFICIAL", sel_base.value == fatos.BASE_OFICIAL)
    conferir("régua padrão = normal", pagina.radio[0].value == "normal")
    conferir("sem seletor de caso-alvo na régua normal", seletor(pagina, "Caso-alvo") is None)

    # --- v15-repeticao x v15, régua normal ---
    pagina = AppTest.from_file(PAGINA, default_timeout=60)
    pagina.run()
    seletor(pagina, "Execução").select("v15-repeticao")
    seletor(pagina, "Base").select("v15")
    pagina.run()
    conferir("v15-repeticao x v15: sem exceção", not pagina.exception, str(pagina.exception))
    esperado = fatos.montar_fatos("v15-repeticao", "v15")
    ev, eb = esperado["versao"], esperado["base"]
    texto = textos(pagina)
    conferir("aparece 44/45", "44/45" in texto)
    conferir("aparece MANTER v15", "MANTER v15" in texto)
    conferir("métrica da execução confere com montar_fatos",
             valor_metrica(pagina, "Acertos de v15-repeticao") == f"{ev['acertos']}/{ev['total']}")
    conferir("métrica da base confere com montar_fatos",
             valor_metrica(pagina, "Acertos de v15") == f"{eb['acertos']}/{eb['total']}")
    conferir("decisão confere com montar_fatos",
             valor_metrica(pagina, "Decisão") == ("APROVAR v15-repeticao"
                                                  if esperado["comparacao"]["aprovada"]
                                                  else "MANTER v15"))
    conferir("aviso de calibração aparece", "Lote de calibração" in texto)
    conferir("tabelas dos fatos aparecem (Régua de aprovação)", "Régua de aprovação" in texto)

    # --- Execução igual à base ---
    pagina = AppTest.from_file(PAGINA, default_timeout=60)
    pagina.run()
    seletor(pagina, "Execução").select("v15")
    pagina.run()
    conferir("v15 x v15: sem exceção", not pagina.exception, str(pagina.exception))
    conferir("v15 x v15: aviso de comparação consigo mesma",
             "consigo mesma" in textos(pagina))

    # --- Régua dirigida, alvo C08, v15 x v14 ---
    pagina = AppTest.from_file(PAGINA, default_timeout=60)
    pagina.run()
    seletor(pagina, "Execução").select("v15")
    seletor(pagina, "Base").select("v14")
    pagina.radio[0].set_value("dirigida")
    pagina.run()
    conferir("dirigida: aparece o seletor Caso-alvo", seletor(pagina, "Caso-alvo") is not None)
    seletor(pagina, "Caso-alvo").select("C08")
    pagina.run()
    conferir("dirigida: sem exceção", not pagina.exception, str(pagina.exception))
    conferir("dirigida C08 v15 x v14: APROVAR v15",
             valor_metrica(pagina, "Decisão") == "APROVAR v15", str(valor_metrica(pagina, "Decisão")))
    conferir("dirigida: nome da condição cita C08", "caso-alvo C08" in textos(pagina))

    # --- Régua neutra ---
    pagina = AppTest.from_file(PAGINA, default_timeout=60)
    pagina.run()
    pagina.radio[0].set_value("neutra")
    pagina.run()
    conferir("neutra: sem exceção", not pagina.exception, str(pagina.exception))
    conferir("neutra: texto cita a régua neutra", "**neutra**" in textos(pagina)
             or "neutra" in textos(pagina))

    # --- Botão "Gerar análise" com o Ollama desligado ---
    os.environ["OLLAMA_HOST"] = "127.0.0.1:1"   # porta sem servidor
    pagina = AppTest.from_file(PAGINA, default_timeout=60)
    pagina.run()
    b = botao(pagina, "Gerar análise")
    conferir("desligado: botão Gerar análise existe e está desligado", b is not None and b.disabled)
    conferir("desligado: aviso de 'não está ligado'", "não está ligado" in avisos(pagina))
    os.environ["OLLAMA_HOST"] = host_original

    # --- Ollama simulado, redator falso, pasta temporária ---
    versao_real = ambiente.versao_ollama
    modelo_real = redator.chamar_modelo
    pasta_real = analisar.PASTA_ANALISES
    ambiente.versao_ollama = lambda: ambiente.VERSAO_OLLAMA
    redator.chamar_modelo = texto_falso
    with tempfile.TemporaryDirectory() as pasta_tmp:
        analisar.PASTA_ANALISES = pasta_tmp
        try:
            pagina = AppTest.from_file(PAGINA, default_timeout=60)
            pagina.run()
            b = botao(pagina, "Gerar análise")
            conferir("simulado: botão ligado", b is not None and not b.disabled)
            b.click().run()
            conferir("simulado: sem exceção ao gerar", not pagina.exception, str(pagina.exception))
            conferir("simulado: mostra o texto falso",
                     any("987 foram perdidos" in m.value for m in pagina.markdown))
            conferir("simulado: lista o número inventado", "987" in avisos(pagina), avisos(pagina))
            conferir("simulado: 44/45 não é listado como sem lastro",
                     "44" not in avisos(pagina).replace("987", ""), avisos(pagina))
            conferir("simulado: sem acusação sobre a régua",
                     "Nenhuma afirmação sobre a régua" in "\n".join(x.value for x in pagina.success))
            conferir("simulado: sem acusação sobre os casos",
                     "Nenhuma afirmação sobre os casos" in "\n".join(x.value for x in pagina.success))
            conferir("simulado: grava 1 arquivo na pasta temporária", len(os.listdir(pasta_tmp)) == 1)
            conferir("simulado: mostra o caminho gravado",
                     any("Gravada em" in c.value for c in pagina.caption))
            conferir("simulado: mostra tokens e tempo",
                     any("100 tokens de entrada" in c.value for c in pagina.caption))
            # Outra combinação: o texto guardado não deve aparecer.
            pagina.radio[0].set_value("neutra")
            pagina.run()
            conferir("outra régua: texto guardado não aparece",
                     not any("987 foram perdidos" in m.value for m in pagina.markdown))

            # --- Títulos do modelo rebaixados na página ---
            redator.chamar_modelo = lambda mensagens: {
                "texto": "## Resumo\nAcertou 44/45.", "tokens_entrada": 10, "tokens_saida": 5}
            pagina = AppTest.from_file(PAGINA, default_timeout=60)
            pagina.run()
            botao(pagina, "Gerar análise").click().run()
            linhas_md = [l for m in pagina.markdown for l in m.value.split("\n")]
            conferir("títulos: página mostra ### Resumo", "### Resumo" in linhas_md)
            conferir("títulos: página não tem linha ## Resumo", "## Resumo" not in linhas_md)

            # --- Frase falsa sobre a régua ---
            redator.chamar_modelo = lambda mensagens: {
                "texto": "A condição de perdas não foi atingida. A régua decidiu MANTER v15.",
                "tokens_entrada": 10, "tokens_saida": 5}
            pagina = AppTest.from_file(PAGINA, default_timeout=60)
            pagina.run()
            botao(pagina, "Gerar análise").click().run()
            conferir("régua falsa: sem exceção", not pagina.exception, str(pagina.exception))
            conferir("régua falsa: aviso cita régua e perdas",
                     "régua" in avisos(pagina) and "perdas" in avisos(pagina), avisos(pagina))

            # --- Frase falsa sobre um caso ---
            redator.chamar_modelo = lambda mensagens: {
                "texto": "O C08 é estável.", "tokens_entrada": 10, "tokens_saida": 5}
            pagina = AppTest.from_file(PAGINA, default_timeout=60)
            pagina.run()
            seletor(pagina, "Execução").select("v15-repeticao")
            seletor(pagina, "Base").select("v15")
            pagina.run()
            botao(pagina, "Gerar análise").click().run()
            conferir("caso falso: sem exceção", not pagina.exception, str(pagina.exception))
            conferir("caso falso: aviso cita casos e C08",
                     "casos" in avisos(pagina) and "C08" in avisos(pagina), avisos(pagina))

            # --- Redator que levanta exceção ---
            for arquivo in os.listdir(pasta_tmp):
                os.remove(os.path.join(pasta_tmp, arquivo))
            redator.chamar_modelo = modelo_que_falha
            pagina = AppTest.from_file(PAGINA, default_timeout=60)
            pagina.run()
            botao(pagina, "Gerar análise").click().run()
            conferir("falha do redator: st.error aparece", "falha simulada" in erros(pagina), erros(pagina))
            conferir("falha do redator: nada gravado", os.listdir(pasta_tmp) == [])
        finally:
            ambiente.versao_ollama = versao_real
            redator.chamar_modelo = modelo_real
            analisar.PASTA_ANALISES = pasta_real

    # --- Nada gravado ---
    stat_depois = os.stat(ARQUIVO_CSV)
    conferir("CSV com a mesma data de modificação", stat_antes.st_mtime_ns == stat_depois.st_mtime_ns)
    conferir("nenhum arquivo novo em resultados/analises/",
             set(glob.glob("resultados/analises/*")) == analises_antes)
finally:
    redator.ollama.chat = chat_real
    os.environ["OLLAMA_HOST"] = host_original

passaram = sum(1 for _, ok, _ in resultados if ok)
for nome, ok, detalhe in resultados:
    print(f"[{'OK' if ok else 'FALHOU'}] {nome}" + (f"  -> {detalhe}" if detalhe and not ok else ""))
print(f"\n{passaram}/{len(resultados)} verificações passaram")
sys.exit(0 if passaram == len(resultados) else 1)
