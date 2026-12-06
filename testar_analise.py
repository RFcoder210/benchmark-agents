# Testes da página "Análise" (app_pages/analise.py), SEM navegador e SEM modelo.
# Execução:  .venv\Scripts\python testar_analise.py
# (os avisos "missing ScriptRunContext" na saída são normais em testes)
#
# Usa o AppTest do Streamlit. Para garantir que nenhum modelo seja chamado,
# redator.ollama.chat é trocado por uma função que falha durante todo o teste.

import glob
import os
import sys

from streamlit.testing.v1 import AppTest

import fatos
import redator
from benchmark import ARQUIVO_CSV

PAGINA = "app_pages/analise.py"
resultados = []  # lista de (nome do teste, passou?, detalhe)


def conferir(nome, condicao, detalhe=""):
    resultados.append((nome, bool(condicao), detalhe))


def chat_proibido(*args, **kwargs):
    raise AssertionError("o modelo não pode ser chamado na página Análise (etapa 1)")


def textos(pagina):
    """Todo o texto visível relevante: markdown, legendas e métricas."""
    partes = [m.value for m in pagina.markdown] + [c.value for c in pagina.caption]
    for metrica in pagina.metric:
        partes.append(f"{metrica.label}: {metrica.value}")
    return "\n".join(partes)


def seletor(pagina, rotulo):
    achados = [s for s in pagina.selectbox if s.label == rotulo]
    return achados[0] if achados else None


def valor_metrica(pagina, inicio_rotulo):
    achados = [m for m in pagina.metric if m.label.startswith(inicio_rotulo)]
    return achados[0].value if achados else None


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

    # --- Nada gravado ---
    stat_depois = os.stat(ARQUIVO_CSV)
    conferir("CSV com a mesma data de modificação", stat_antes.st_mtime_ns == stat_depois.st_mtime_ns)
    conferir("nenhum arquivo novo em resultados/analises/",
             set(glob.glob("resultados/analises/*")) == analises_antes)
finally:
    redator.ollama.chat = chat_real

passaram = sum(1 for _, ok, _ in resultados if ok)
for nome, ok, detalhe in resultados:
    print(f"[{'OK' if ok else 'FALHOU'}] {nome}" + (f"  -> {detalhe}" if detalhe and not ok else ""))
print(f"\n{passaram}/{len(resultados)} verificações passaram")
sys.exit(0 if passaram == len(resultados) else 1)
