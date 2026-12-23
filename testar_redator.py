# Testes de redator.py, SEM modelo e SEM Ollama.
# Execução:  .venv\Scripts\python testar_redator.py
# Até a T06 (partes do usuário), as verificações de numeros_do_texto,
# numeros_sem_lastro e PROMPT_ANALISTA devem FALHAR de propósito.
# Até a T05 (parte do usuário), as verificações de afirmacoes_erradas_da_regua
# devem FALHAR de propósito (a função ainda levanta NotImplementedError).
# Até a T03 (parte do usuário), as verificações de afirmacoes_erradas_sobre_casos
# também falham de propósito (NotImplementedError).

import os
import sys

import fatos as modulo_fatos
import redator
from agente import MODELO
from benchmark import ARQUIVO_CSV

# A saída redirecionada no Windows não usa UTF-8 e falharia ao imprimir o ✓.
sys.stdout.reconfigure(encoding="utf-8")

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


# --- T04: afirmações sobre a régua ---
def t_regua():
    import copy
    import glob
    f = redator.frases_do_texto
    conferir("frases_do_texto: 7.08 não é dividido", f("Tempo de 7.08 s. Fim.") == ["Tempo de 7.08 s", "Fim"])
    conferir("frases_do_texto: títulos ignorados", f("## Título\n### Sub\nTexto.") == ["Texto"])
    conferir("frases_do_texto: marcadores de lista", f("- Um item.\n* Outro item") == ["Um item", "Outro item"])
    conferir("frases_do_texto: ', mas ' divide",
             f("A condição de ganhos não foi cumprida, mas a de perdas foi cumprida.")
             == ["A condição de ganhos não foi cumprida", "a de perdas foi cumprida"])
    conferir("frases_do_texto: vazio", f("") == [])

    condicoes = fatos["comparacao"]["condicoes"]
    cc = redator.condicao_citada
    conferir("condicao_citada: perdas", cc("a condição de perdas", condicoes)["nome"].startswith("perdas"))
    conferir("condicao_citada: ganhos", cc("o ganho de casos", condicoes)["nome"].startswith("ganhos"))
    conferir("condicao_citada: total", cc("o total de acertos", condicoes)["nome"].startswith("total"))
    dirigida = copy.deepcopy(fatos)
    dirigida["comparacao"]["condicoes"].append(
        {"nome": "subida do caso-alvo C08 (ordens)", "valor": 0, "limite": 2, "cumprida": False})
    conferir("condicao_citada: alvo", cc("a condição do caso-alvo", dirigida["comparacao"]["condicoes"])["nome"].startswith("subida"))
    conferir("condicao_citada: duas condições -> None", cc("perdas e ganhos", condicoes) is None)
    conferir("condicao_citada: nenhuma -> None", cc("nada a ver", condicoes) is None)
    conferir("tem_negacao: 'também não foi atingida'", redator.tem_negacao("também não foi atingida") is True)
    conferir("tem_negacao: 'anotação'", redator.tem_negacao("anotação") is False)
    conferir("tem_negacao: 'descumprida'", redator.tem_negacao("foi descumprida") is True)
bloco("partes prontas da régua", t_regua)


def t_afirmacoes():
    import copy
    import glob
    a = redator.afirmacoes_erradas_da_regua
    tabela = [
        ("A condição de perdas não foi atingida.", 1),
        ("A condição de perdas foi cumprida.", 0),
        ("A condição de ganhos foi cumprida.", 1),
        ("A condição de ganhos não foi cumprida.", 0),
        ("Todas as condições foram cumpridas.", 1),
        ("A régua decidiu MANTER v15, com todas as condições cumpridas ou não conforme definido.", 0),
        ("Não houve ganho de casos estáveis (valor 0).", 0),
        ("A condição de ganhos não foi cumprida, mas a de perdas foi cumprida.", 0),
        ("A versão foi aprovada pela régua.", 1),
        ("A régua decidiu MANTER v15.", 0),
        ("Por ser calibração, não se fala em aprovação.", 0),
    ]
    for texto, esperado in tabela:
        r = a(texto, fatos)
        conferir(f"afirmações: {texto[:50]!r} -> {esperado}", len(r) == esperado, r)
    r = a("A condição de perdas não foi atingida.", fatos)
    conferir("afirmações: trecho com 'perdas' e fato com 'cumprida (valor 0'",
             len(r) == 1 and "perdas" in r[0]["trecho"] and "cumprida (valor 0" in r[0]["fato"], r)
    r = a("A versão foi aprovada pela régua.", fatos)
    conferir("afirmações: fato com 'MANTER v15'", len(r) == 1 and "MANTER v15" in r[0]["fato"], r)

    aprovada = copy.deepcopy(fatos)
    aprovada["comparacao"]["aprovada"] = True
    for c in aprovada["comparacao"]["condicoes"]:
        c["cumprida"] = True
    conferir("afirmações (aprovada): MANTER -> 1", len(a("A régua decidiu MANTER v15.", aprovada)) == 1)
    conferir("afirmações (aprovada): aprovada -> 0", len(a("A versão foi aprovada.", aprovada)) == 0)
    conferir("afirmações (aprovada): não aprovada -> 1", len(a("A versão não foi aprovada.", aprovada)) == 1)

    neutra = copy.deepcopy(fatos)
    neutra["comparacao"]["condicoes"] = [c for c in neutra["comparacao"]["condicoes"]
                                         if not c["nome"].startswith("ganhos")]
    conferir("afirmações (neutra): ganhos inexistente -> 0",
             len(a("A condição de ganhos foi cumprida.", neutra)) == 0)

    dirigida = copy.deepcopy(fatos)
    dirigida["comparacao"]["condicoes"].append(
        {"nome": "subida do caso-alvo C08 (ordens)", "valor": 0, "limite": 2, "cumprida": False})
    conferir("afirmações (dirigida): alvo cumprido -> 1",
             len(a("A condição do caso-alvo foi cumprida.", dirigida)) == 1)

    # Frases com exceção (14/12/2026: alarme falso da T07). Na régua dos fatos,
    # perdas e total foram cumpridas; só ganhos não foi.
    excecoes = [
        ("A régua decidiu MANTER v15, com todas as condições cumpridas exceto a de ganhos de casos estáveis.", 0),
        ("Todas as condições foram cumpridas, salvo a de ganhos.", 0),
        ("Todas as condições foram cumpridas, com exceção da de ganhos.", 0),
        ("Todas as condições foram cumpridas, menos a de ganhos.", 0),
        ("Todas as condições foram cumpridas, exceto a de perdas.", 1),
        ("Todas as condições foram cumpridas, exceto a de ganhos, que não foi atingida.", 0),
        ("Todas as condições foram cumpridas, exceto uma.", 0),
    ]
    for texto, esperado in excecoes:
        r = a(texto, fatos)
        conferir(f"exceção: {texto[:55]!r} -> {esperado}", len(r) == esperado, r)
    r = a("Todas as condições foram cumpridas, exceto a de perdas.", fatos)
    conferir("exceção: fato lista as não cumpridas",
             len(r) == 1 and "não cumpridas: ganhos" in r[0]["fato"], r)
    conferir("exceção (aprovada): 'exceto a de ganhos' -> 1",
             len(a("Todas as condições foram cumpridas, exceto a de ganhos.", aprovada)) == 1)
    conferir("'pelo menos' não é exceção: 'todas cumpridas' segue acusada",
             len(a("Todas as condições foram cumpridas, com pelo menos 2 ganhos.", fatos)) == 1)

    # Análises reais de 08/12/2026 e 14/12/2026 (só o trecho do modelo)
    esperado_real = {"174959": 0, "180114": 1, "182005": 0, "183716": 1}
    for hora, esperado in esperado_real.items():
        caminho = glob.glob(f"resultados/analises/analise_v15-repeticao_vs_v15_2026-12-08_{hora}.md")[0]
        with open(caminho, encoding="utf-8") as arq:
            md = arq.read()
        trecho = md.split("## Análise (redigida pelo modelo)")[1].split("## Verificação dos números")[0]
        r = a(trecho, fatos)
        ok = len(r) == esperado and all("perdas" in x["trecho"] for x in r)
        conferir(f"afirmações: análise real {hora} -> {esperado}", ok, r)
    caminho = "resultados/analises/analise_v15-repeticao_vs_v15_2026-12-14_124034.md"
    with open(caminho, encoding="utf-8") as arq:
        md = arq.read()
    trecho = md.split("## Análise (redigida pelo modelo)")[1].split("## Verificação dos números")[0]
    r = a(trecho, fatos)
    conferir("afirmações: análise real de 14/12 (frase com 'exceto') -> 0", r == [], r)
bloco("afirmacoes_erradas_da_regua", t_afirmacoes)


# --- Conferência dos casos: partes prontas ---
def t_casos():
    import copy
    p = redator.pares_no_trecho
    tabela = [
        ("14 estáveis, 1 sensível (C08)", [(14, "estáveis"), (1, "sensível"), ("C08", "sensível")]),
        ("Não houve ganho de casos estáveis (valor 0)", [(0, "ganhos")]),
        ("Ganhos de casos estáveis: 0", [(0, "ganhos")]),
        ("A condição de perdas de casos estáveis também não foi atingida (valor 0)", [(0, "perdas")]),
        ("Todos os 15 casos que foram testados permaneceram estáveis", [(15, "estáveis")]),
        ("Todos os casos permaneceram estáveis", [(15, "estáveis")]),
        ("Todos os 15 casos que não mudaram permaneceram inalterados", [(15, "não mudaram")]),
        ("Nenhum caso mudou entre a base e a versão", [(0, "mudaram")]),
        ("Há 15 casos estáveis ✓", [(15, "estável ✓")]),
        ("0 estáveis ✗", [(0, "estável ✗")]),
        ("O C08 é estável", [("C08", "estáveis")]),
        ("A versão acertou 44/45 casos e 987 foram perdidos", []),
        ("Tempo médio: 7,08 s", []),
        ("com todas as condições cumpridas exceto a de ganhos de casos estáveis", []),
        ("Um erro ocorreu em C08, ordem invertida, tipo ação", []),
        ("A régua decidiu MANTER v15", []),
        ("Não houve mudança significativa", []),
    ]
    for texto, esperado in tabela:
        r = p(texto, 15)
        conferir(f"pares_no_trecho: {texto!r}", r == esperado, r)

    c = redator.contagens_por_situacao(fatos)
    conferir("contagens_por_situacao: fatos reais",
             c == {"estável ✓": {14}, "estável ✗": {0}, "sensível": {1}, "estáveis": {14},
                   "mudaram": {0}, "não mudaram": {15}, "ganhos": {0}, "perdas": {0}}, c)
    alterado = copy.deepcopy(fatos)
    for caso in alterado["comparacao"]["casos"]:
        if caso["caso"] == "C08":
            caso["situacao_nova"] = "estável ✓"
            caso["mudou"] = True
    c2 = redator.contagens_por_situacao(alterado)
    conferir("contagens_por_situacao: C08 mudou",
             c2["estável ✓"] == {14, 15} and c2["sensível"] == {0, 1}
             and c2["mudaram"] == {1} and c2["não mudaram"] == {14}, c2)
    conferir("fato_da_contagem: estável ✓ tem 14", "14" in redator.fato_da_contagem("estável ✓", fatos))
    conferir("fato_do_caso: C08 sensível",
             "C08" in redator.fato_do_caso("C08", fatos) and "sensível" in redator.fato_do_caso("C08", fatos))
bloco("partes prontas dos casos", t_casos)

# --- Conferência dos casos: afirmacoes_erradas_sobre_casos (parte do usuário, T03) ---
def t_afirmacoes_casos():
    import copy
    a = redator.afirmacoes_erradas_sobre_casos
    tabela = [
        ('Todos os 15 casos permaneceram estáveis.', 1),
        ('Os 14 casos estáveis e o 1 sensível não mudaram.', 0),
        ('Há 14 casos estáveis ✓.', 0),
        ('Há 15 casos estáveis ✓.', 1),
        ('Nenhum caso é estável ✗.', 0),
        ('Há 2 casos sensíveis.', 1),
        ('Nenhum caso mudou.', 0),
        ('3 casos mudaram.', 1),
        ('Os 15 casos que não mudaram seguem iguais.', 0),
        ('Não houve ganho de casos estáveis (valor 0).', 0),
        ('Houve 2 ganhos de casos estáveis.', 1),
        ('Perdas de casos estáveis: 0.', 0),
        ('O C08 é estável.', 1),
        ('O C08 é sensível.', 0),
        ('O C01 é estável ✓.', 0),
        ('O C01 é sensível.', 1),
        ('O C08 não é estável.', 0),
        ('O C99 é estável.', 0),
        ('A versão acertou 44/45 casos e 987 foram perdidos.', 0),
        ('Um erro ocorreu em C08, ordem invertida.', 0),
        ('Todos os 15 casos são estáveis e o C08 é estável ✓.', 1),
        ('Todos os 15 casos permaneceram estáveis. O C08 é estável.', 2),
    ]
    for texto, esperado in tabela:
        r = a(texto, fatos)
        conferir(f"afirmacoes_erradas_sobre_casos: {texto!r} -> {esperado}", len(r) == esperado, r)
    r = a("Todos os 15 casos permaneceram estáveis.", fatos)
    conferir("afirmacoes_erradas_sobre_casos: fato do 15 contém 14",
             len(r) == 1 and "14" in r[0]["fato"], r)
    r = a("O C08 é estável.", fatos)
    conferir("afirmacoes_erradas_sobre_casos: fato do C08 contém C08 e sensível",
             len(r) == 1 and "C08" in r[0]["fato"] and "sensível" in r[0]["fato"], r)
    r = a("Todos os 15 casos permaneceram estáveis. O C08 é estável.", fatos)
    conferir("afirmacoes_erradas_sobre_casos: dois trechos, na ordem do texto",
             len(r) == 2 and r[0]["trecho"].startswith("Todos") and "C08" in r[1]["trecho"], r)
    conferir("afirmacoes_erradas_sobre_casos: sem comparação -> []",
             a("Todos os casos permaneceram estáveis.", {}) == [])
    alterado = copy.deepcopy(fatos)
    for caso in alterado["comparacao"]["casos"]:
        if caso["caso"] == "C08":
            caso["situacao_nova"] = "estável ✓"
            caso["mudou"] = True
    for texto, esperado in [("O C08 é estável ✓.", 0), ("O C08 é sensível.", 0),
                            ("O C08 é estável ✗.", 1), ("1 caso mudou.", 0),
                            ("Nenhum caso mudou.", 1)]:
        r = a(texto, alterado)
        conferir(f"afirmacoes_erradas_sobre_casos (C08 mudou): {texto!r} -> {esperado}",
                 len(r) == esperado, r)
bloco("afirmacoes_erradas_sobre_casos", t_afirmacoes_casos)

# --- Conferência dos casos: análises reais gravadas (T05) ---
def t_casos_analises_reais():
    import glob
    import re
    # Veredito do usuário na T04 (23/12/2026): as 2 acusações são verdadeiras.
    # Cada item: horário do arquivo -> palavra esperada no trecho de cada acusação.
    esperado_real = {
        "2026-12-06_193459": [],
        "2026-12-08_174959": ["estáveis"],
        "2026-12-08_180114": [],
        "2026-12-08_182005": ["estáveis"],
        "2026-12-08_183716": [],
        "2026-12-14_124034": [],
    }
    for quando, palavras in esperado_real.items():
        caminho = glob.glob(f"resultados/analises/analise_v15-repeticao_vs_v15_{quando}.md")[0]
        with open(caminho, encoding="utf-8") as arq:
            md = arq.read()
        # Só o texto do modelo; os títulos "##" que ele escreveu continuam no trecho.
        trecho = md.split("## Análise (redigida pelo modelo)")[1]
        trecho = re.split(r"^## (?:Verificação dos números|Como foi gerada)", trecho, flags=re.M)[0]
        r = redator.afirmacoes_erradas_sobre_casos(trecho, fatos)
        ok = len(r) == len(palavras) and all(p in x["trecho"] for p, x in zip(palavras, r))
        conferir(f"casos: análise real {quando} -> {len(palavras)}", ok, r)
bloco("análises reais (casos)", t_casos_analises_reais)

# --- Lacre ---
with open("redator.py", encoding="utf-8") as arq:
    conferir("redator.py não menciona casos_ocultos", "casos_ocultos" not in arq.read())
conferir("CSV não foi modificado", os.path.getmtime(ARQUIVO_CSV) == mtime_antes)

passaram = sum(1 for _, ok in resultados if ok)
print(f"\n{passaram}/{len(resultados)} verificações passaram")
sys.exit(0 if passaram == len(resultados) else 1)
