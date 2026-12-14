# Testes de redator.py, SEM modelo e SEM Ollama.
# Execução:  .venv\Scripts\python testar_redator.py
# Até a T06 (partes do usuário), as verificações de numeros_do_texto,
# numeros_sem_lastro e PROMPT_ANALISTA devem FALHAR de propósito.

import os
import sys

import fatos as modulo_fatos
import redator
from agente import MODELO
from benchmark import ARQUIVO_CSV

resultados = []


def conferir(nome, condicao, detalhe=""):
    ok = bool(condicao)
    resultados.append((nome, ok))
    print(f"  {'OK   ' if ok else 'FALHA'} {nome}" + (f" -> {detalhe}" if detalhe and not ok else ""))


def bloco(nome, funcao):
    try:
        funcao()
    except Exception as erro:
        conferir(f"{nome} (exceção)", False, repr(erro))


def modelo_proibido(*args, **kwargs):
    raise AssertionError("modelo chamado no teste")


mtime_antes = os.path.getmtime(ARQUIVO_CSV)
chat_original = redator.ollama.chat
redator.ollama.chat = modelo_proibido
prompt_original = redator.PROMPT_ANALISTA
chamar_original = redator.chamar_modelo
try:
    fatos = modulo_fatos.montar_fatos("v15-repeticao", "v15")
    pequeno = {
        "versao": {"rotulo": "vX", "data": "2026-01-01 10:00", "acertos": 9, "total": 10,
                   "percentual": 90, "por_acao": {"registrar": {"acertos": 9, "total": 10}},
                   "por_ordem": {"original": {"acertos": 9, "total": 10}},
                   "erros_por_tipo": {"formato": 0, "acao": 1, "campos": 0},
                   "erros": [{"caso": "C01", "ordem": "original", "tipo_erro": "acao",
                              "campos_errados": "acao", "observacao": "teste"}],
                   "tempo_medio_s": 2.5, "tempo_medio_sem_primeira_s": 2.0,
                   "tempo_max_s": 9.0, "tokens_medios": 100},
        "base": {"rotulo": "vB", "data": "2026-01-01 09:00", "acertos": 8, "total": 10,
                 "percentual": 80, "por_acao": {"registrar": {"acertos": 8, "total": 10}},
                 "por_ordem": {"original": {"acertos": 8, "total": 10}},
                 "erros_por_tipo": {"formato": 0, "acao": 2, "campos": 0}, "erros": [],
                 "tempo_medio_s": 2.0, "tempo_medio_sem_primeira_s": 1.5,
                 "tempo_max_s": 8.0, "tokens_medios": 90},
        "versao_eh_calibracao": False,
        "comparacao": {"casos": [{"caso": "C01", "base": 2, "nova": 3, "situacao_base": "sensível",
                                  "situacao_nova": "estável ✓", "mudou": True}],
                       "ganhos": ["C01"], "perdas": [], "total_base": 8, "total_nova": 9,
                       "maximo": 10, "regua": "normal", "alvo": None, "subida_alvo": None,
                       "condicoes": [{"nome": "x", "valor": 1, "limite": 2, "cumprida": False}],
                       "aprovada": False},
        "brutos": {"versao": None, "base": None},
        "travas": {"versao": None, "base": None},
    }

    def t_fatos_em_texto():
        t = redator.fatos_em_texto(fatos)
        conferir("fatos_em_texto: rótulo da versão", "v15-repeticao" in t)
        conferir("fatos_em_texto: rótulo da base", "v15" in t)
        conferir("fatos_em_texto: 44/45", "44/45" in t)
        conferir("fatos_em_texto: decisão por extenso", "MANTER v15" in t or "APROVAR v15-repeticao" in t)
        conferir("fatos_em_texto: erro do C08", "C08" in t)
        conferir("fatos_em_texto: sem 'oculto'", "oculto" not in t.lower())
        conferir("fatos_em_texto: determinístico", t == redator.fatos_em_texto(fatos))
        tp = redator.fatos_em_texto(pequeno)
        conferir("fatos_em_texto: dicionário pequeno (brutos indisponíveis)", "brutos indisponíveis" in tp)
        conferir("fatos_em_texto: ganhos do pequeno", "C01" in tp and "sensível" in tp)
    bloco("fatos_em_texto", t_fatos_em_texto)

    def t_situacao_dos_casos():
        t = redator.fatos_em_texto(fatos)
        frase = "estável ✓ 14, estável ✗ 0, sensível 1 (C08)"
        conferir("situação: versão real", f"Situação dos casos na versão: {frase}" in t)
        conferir("situação: base real", f"Situação dos casos na base: {frase}" in t)
        tp = redator.fatos_em_texto(pequeno)
        conferir("situação: pequeno, versão",
                 "Situação dos casos na versão: estável ✓ 1, estável ✗ 0, sensível 0\n" in tp)
        conferir("situação: pequeno, base",
                 "Situação dos casos na base: estável ✓ 0, estável ✗ 0, sensível 1 (C01)" in tp)
        sintetica = [{"caso": "C09", "situacao_nova": "sensível"},
                     {"caso": "C02", "situacao_nova": "estável ✗"},
                     {"caso": "C05", "situacao_nova": "sensível"},
                     {"caso": "C03", "situacao_nova": "estável ✓"}]
        conferir("situação: sensíveis em ordem alfabética",
                 redator.situacao_dos_casos(sintetica, "situacao_nova")
                 == "estável ✓ 1, estável ✗ 1, sensível 2 (C05, C09)")
        conferir("situação: números novos têm lastro",
                 redator.numeros_sem_lastro("Há 14 casos estáveis ✓ e 1 sensível.", fatos) == [])
    bloco("situação dos casos", t_situacao_dos_casos)

    def t_permitidos():
        p = redator.numeros_permitidos(fatos)
        conferir("numeros_permitidos: 44 e 45", 44 in p and 45 in p)
        conferir("numeros_permitidos: tempo médio", fatos["versao"]["tempo_medio_s"] in p)
        conferir("numeros_permitidos: sem repetição e ordenado", p == sorted(set(p)))
        conferir("numeros_permitidos: C12 não libera 12 nem v15 libera 15 sozinho",
                 redator.numeros_permitidos(pequeno) != [] and 12.0 not in redator.numeros_permitidos(pequeno))
    bloco("numeros_permitidos", t_permitidos)

    def t_redigir():
        redator.PROMPT_ANALISTA = None
        try:
            redator.redigir(fatos, chamar=lambda m: {})
            conferir("redigir sem prompt levanta RuntimeError", False)
        except RuntimeError:
            conferir("redigir sem prompt levanta RuntimeError", True)
        redator.PROMPT_ANALISTA = "PROMPT TEMPORARIO"
        vistas = []

        def falso(mensagens):
            vistas.append(mensagens)
            return {"texto": "  analise  \n", "tokens_entrada": 10, "tokens_saida": 5}
        r = redator.redigir(fatos, chamar=falso)
        m = vistas[0]
        conferir("redigir: 2 mensagens", len(m) == 2)
        conferir("redigir: system é o prompt", m[0] == {"role": "system", "content": "PROMPT TEMPORARIO"})
        conferir("redigir: user contém os fatos em texto", redator.fatos_em_texto(fatos) in m[1]["content"])
        conferir("redigir: texto sem espaços nas pontas", r["texto"] == "analise")
        conferir("redigir: modelo", r["modelo"] == MODELO)
        conferir("redigir: tokens e tempo", r["tokens_entrada"] == 10 and r["tokens_saida"] == 5
                 and isinstance(r["tempo_s"], float))
        usado = []
        redator.chamar_modelo = lambda mensagens: usado.append(1) or {
            "texto": "x", "tokens_entrada": 1, "tokens_saida": 1}
        redator.redigir(fatos)
        conferir("redigir sem chamar usa redator.chamar_modelo", usado == [1])
    bloco("redigir", t_redigir)
finally:
    redator.PROMPT_ANALISTA = prompt_original
    redator.chamar_modelo = chamar_original
    redator.ollama.chat = chat_original

# --- Partes do usuário (T06): falham até serem escritas ---
def t_numeros_do_texto():
    f = redator.numeros_do_texto
    conferir("numeros_do_texto: 44/45 e 98%", f("A v15-repeticao acertou 44/45 (98%).") == ["44", "45", "98"])
    conferir("numeros_do_texto: C08 ignorado", f("O C08 errou na ordem invertida.") == [])
    conferir("numeros_do_texto: 7,08", f("Tempo médio de 7,08 s.") == ["7,08"])
    conferir("numeros_do_texto: qwen3:4b-instruct", f("qwen3:4b-instruct") == [])
    conferir("numeros_do_texto: vazio", f("") == [])
bloco("numeros_do_texto", t_numeros_do_texto)


def t_sem_lastro():
    p = redator.numeros_permitidos(fatos)
    conferir("pré-condição: 43 e 37 fora dos permitidos", 43 not in p and 37 not in p)
    conferir("numeros_sem_lastro: só números dos fatos", redator.numeros_sem_lastro("acertou 44/45 (98%)", fatos) == [])
    conferir("numeros_sem_lastro: 7,1 aceito (arredondamento)",
             redator.numeros_sem_lastro("tempo de 7,1 s", fatos) == [])
    conferir("numeros_sem_lastro: 43", redator.numeros_sem_lastro("acertou 43/45", fatos) == ["43"])
    conferir("numeros_sem_lastro: sem repetição",
             redator.numeros_sem_lastro("37 ganhos e 37 perdas", fatos) == ["37"])
bloco("numeros_sem_lastro", t_sem_lastro)

# --- T02: decimais com vírgula ---
def t_virgula():
    import re
    texto = redator.fatos_em_texto(fatos)
    conferir("virgula: texto dos fatos reais tem 7,08", "7,08" in texto)
    conferir("virgula: texto dos fatos reais não tem 7.08", "7.08" not in texto)
    conferir("virgula: nenhum decimal com ponto sobra no texto", re.search(r"\d\.\d", texto) is None)
    tp = redator.fatos_em_texto(pequeno)
    conferir("virgula: pequeno tem 2,5 s", "2,5 s" in tp)
    conferir("virgula: pequeno tem 9,0 s", "9,0 s" in tp)
    referencia = [0.0, 1.0, 2.0, 3.0, 4.0, 4.8, 5.41, 6.0, 6.52, 7.08, 10.0, 11.0, 14.0, 15.0, 16.0,
                  18.0, 19.0, 23.0, 24.0, 27.0, 31.41, 32.64, 33.0, 44.0, 45.0, 98.0, 1824.0,
                  1920.0, 2026.0, 2808.0]
    conferir("virgula: numeros_permitidos igual à referência", redator.numeros_permitidos(fatos) == referencia)
    conferir("virgula: 7,08 e 7,1 aceitos", redator.numeros_sem_lastro("Tempo de 7,08 s e 7,1 s.", fatos) == [])
    conferir("virgula: 7.08 com ponto ainda aceito", redator.numeros_sem_lastro("Tempo de 7.08 s.", fatos) == [])
    conferir("virgula: 9,99 inventado apontado", redator.numeros_sem_lastro("Tempo de 9,99 s.", fatos) == ["9,99"])
    conferir("virgula(None)", redator.virgula(None) == "não disponível")
    conferir("virgula(7.08)", redator.virgula(7.08) == "7,08")
    conferir("virgula(44)", redator.virgula(44) == "44")
bloco("virgula", t_virgula)

def t_titulos():
    rb = redator.rebaixar_titulos
    conferir("títulos: exemplo geral",
             rb("## Resumo\nTexto.\n# Geral\n### Sub\n###### Fundo") == "### Resumo\nTexto.\n### Geral\n#### Sub\n###### Fundo")
    conferir("títulos: #hashtag não muda", rb("#hashtag") == "#hashtag")
    conferir("títulos: ## no meio não muda", rb("Texto com ## no meio") == "Texto com ## no meio")
    conferir("títulos: bloco de código intacto", rb("```\n## x\n```\n## y") == "```\n## x\n```\n### y")
    conferir("títulos: nível 4 vira 5", rb("#### a") == "##### a")
    saida = redator.redigir(fatos, chamar=lambda m: {"texto": "## Resumo\nOk.", "tokens_entrada": 1, "tokens_saida": 1})
    conferir("títulos: redigir() rebaixa", saida["texto"].startswith("### Resumo"), saida["texto"])
bloco("titulos", t_titulos)

conferir("PROMPT_ANALISTA tem pelo menos 200 caracteres",
         isinstance(redator.PROMPT_ANALISTA, str) and len(redator.PROMPT_ANALISTA) >= 200)

# --- Lacre ---
with open("redator.py", encoding="utf-8") as arq:
    conferir("redator.py não menciona casos_ocultos", "casos_ocultos" not in arq.read())
conferir("CSV não foi modificado", os.path.getmtime(ARQUIVO_CSV) == mtime_antes)

passaram = sum(1 for _, ok in resultados if ok)
print(f"\n{passaram}/{len(resultados)} verificações passaram")
sys.exit(0 if passaram == len(resultados) else 1)
