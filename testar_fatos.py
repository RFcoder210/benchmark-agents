# Testes de fatos.py, SEM modelo, SEM Ollama e SEM gravar em resultados/.
# Execução:  .venv\Scripts\python testar_fatos.py
#
# Os dados "do oculto" usados aqui são FALSOS e ficam numa pasta temporária.
# O nome do arquivo oculto falso é montado no código, nunca digitado num comando.
# Cada bloco roda dentro de try/except: um erro vira FALHA e o teste segue.

import builtins
import csv
import json
import os
import sys
import tempfile

import comparar_versoes
import fatos
from benchmark import ARQUIVO_CSV

resultados = []   # lista de (nome, passou)


def conferir(nome, condicao, detalhe=""):
    """Registra e mostra uma verificação."""
    ok = bool(condicao)
    resultados.append((nome, ok))
    print(f"  {'OK   ' if ok else 'FALHA'} {nome}" + (f" -> {detalhe}" if detalhe and not ok else ""))


def bloco(nome, funcao):
    """Roda um bloco; qualquer exceção vira FALHA e o teste continua."""
    try:
        funcao()
    except Exception as erro:
        conferir(f"{nome} (exceção)", False, repr(erro))


def levanta(funcao, trecho=""):
    """True se a função levanta ValueError cuja mensagem contém `trecho`."""
    try:
        funcao()
    except ValueError as erro:
        return trecho in str(erro)
    return False


# Pedaços montados no código para não digitar o nome oculto em lugar nenhum.
OCULTO = "-" + "oculto"
COLUNAS = ["data", "versao_agente", "id_caso", "categoria", "dificuldade", "execucao_n",
           "ordem", "acertou", "campos_errados", "tipo_erro", "tempo_s", "tokens",
           "custo", "n_passos", "observacao"]
ORDENS = ["original", "invertida", "girada"]


def linha_csv(data, rotulo, caso, ordem, acertou, obs=""):
    return [data, rotulo, caso, "registrar", "facil", 1, ordem, acertou, "", "",
            "3,25", 1500, "0,0", 1, obs]


def escrever_csv_falso(caminho):
    """CSV falso: vA em 2 datas, vA-rep, e vX-oculto com um segredo."""
    with open(caminho, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(COLUNAS)
        for data, rotulo, acertos in [("2026-01-01 10:00", "vA", 0),     # antiga: não vale
                                      ("2026-01-02 10:00", "vA", 1),     # recente
                                      ("2026-01-03 10:00", "vA-rep", 1),
                                      ("2026-01-04 10:00", "vX" + OCULTO, 1)]:
            for caso in ["C01", "C02"]:
                for ordem in ORDENS:
                    obs = "SEGREDO-OCULTO" if rotulo.endswith(OCULTO) else ""
                    w.writerow(linha_csv(data, rotulo, caso, ordem, acertos, obs))


# ---------------------------------------------------------------------------
# PARTE A — leitura e lacre do oculto
# ---------------------------------------------------------------------------
print("PARTE A — leitura e lacre do oculto")

mtime_antes = os.stat(ARQUIVO_CSV).st_mtime

# Espião de open: anota todos os caminhos abertos durante os testes.
abertos = []
open_original = builtins.open


def open_espiao(arquivo, *args, **kwargs):
    abertos.append(str(arquivo))
    return open_original(arquivo, *args, **kwargs)


def parte_a():
    with tempfile.TemporaryDirectory() as pasta:
        csv_falso = os.path.join(pasta, "resultados.csv")
        escrever_csv_falso(csv_falso)
        # Brutos falsos: dois carimbos de vA e um "oculto" cujo conteúdo não é JSON.
        for carimbo in ["2026-01-02_1030", "2026-01-02_1130"]:
            with open_original(os.path.join(pasta, f"brutos_vA_{carimbo}.json"), "w",
                               encoding="utf-8") as f:
                json.dump([{"id_caso": "C01", "ordem": "original", "resposta": {}}], f)
        nome_oculto = os.path.join(pasta, "brutos_vX" + OCULTO + "_2026-01-04_1030.json")
        with open_original(nome_oculto, "w", encoding="utf-8") as f:
            f.write("SEGREDO-OCULTO")
        with open_original(os.path.join(pasta, "brutos_vA" + OCULTO + "_2026-01-02_1030.json"),
                           "w", encoding="utf-8") as f:
            f.write("SEGREDO-OCULTO")

        builtins.open = open_espiao
        try:
            # --- ler_linhas ---
            linhas = fatos.ler_linhas(csv_falso)
            conferir("ler_linhas não devolve linha oculta",
                     all(not l["versao_agente"].endswith(OCULTO) for l in linhas))
            conferir("SEGREDO não aparece nas linhas lidas",
                     "SEGREDO" not in json.dumps(linhas, ensure_ascii=False))
            conferir("linhas lidas: 3 rótulos x 6 = 18", len(linhas) == 18, len(linhas))
            l0 = linhas[0]
            conferir("tipos convertidos (int, float)",
                     isinstance(l0["acertou"], int) and isinstance(l0["execucao_n"], int)
                     and isinstance(l0["tokens"], int) and isinstance(l0["tempo_s"], float)
                     and l0["tempo_s"] == 3.25, l0)
            conferir("CSV inexistente -> []",
                     fatos.ler_linhas(os.path.join(pasta, "nao_existe.csv")) == [])

            # --- execucoes_disponiveis / linhas_da_execucao ---
            conferir("execucoes_disponiveis == ['vA', 'vA-rep']",
                     fatos.execucoes_disponiveis(linhas) == ["vA", "vA-rep"],
                     fatos.execucoes_disponiveis(linhas))
            # Defesa extra: linhas que (por engano) trazem uma linha oculta.
            intruso = dict(linhas[0], versao_agente="vX" + OCULTO)
            conferir("execucoes_disponiveis ignora oculto mesmo se vier nas linhas",
                     "vX" + OCULTO not in fatos.execucoes_disponiveis(linhas + [intruso] * 6))
            exec_a = fatos.linhas_da_execucao(linhas, "vA")
            conferir("linhas_da_execucao(vA) só tem a data mais recente",
                     len(exec_a) == 6 and {l["data"] for l in exec_a} == {"2026-01-02 10:00"},
                     len(exec_a))
            conferir("rótulo oculto -> ValueError com 'oculto'",
                     levanta(lambda: fatos.linhas_da_execucao(linhas, "vX" + OCULTO), "oculto"))
            conferir("rótulo inexistente -> ValueError 'Nenhuma execução'",
                     levanta(lambda: fatos.linhas_da_execucao(linhas, "vZ"), "Nenhuma execução"))
            incompleto = [l for l in exec_a if not (l["id_caso"] == "C02" and l["ordem"] == "girada")]
            conferir("caso com 2 linhas -> ValueError 'protocolo'",
                     levanta(lambda: fatos.linhas_da_execucao(incompleto, "vA"), "protocolo"))
            conferir("acertos_por_caso soma por caso",
                     fatos.acertos_por_caso(exec_a) == {"C01": 3, "C02": 3})

            # --- caminho_brutos / ler_brutos ---
            c1 = fatos.caminho_brutos("vA", "2026-01-02 10:00", pasta)
            conferir("caminho_brutos escolhe o menor carimbo >= data",
                     c1 and c1.endswith("brutos_vA_2026-01-02_1030.json"), c1)
            c2 = fatos.caminho_brutos("vA", "2026-01-02 10:45", pasta)
            conferir("caminho_brutos com data posterior pega o carimbo seguinte",
                     c2 and c2.endswith("brutos_vA_2026-01-02_1130.json"), c2)
            conferir("caminho_brutos sem candidato -> None",
                     fatos.caminho_brutos("vA", "2026-02-01 00:00", pasta) is None)
            conferir("caminho_brutos de rótulo oculto -> ValueError",
                     levanta(lambda: fatos.caminho_brutos("vX" + OCULTO, "2026-01-01 00:00", pasta)))
            conferir("ler_brutos recusa caminho oculto",
                     levanta(lambda: fatos.ler_brutos(nome_oculto), "oculto"))
            conferir("ler_brutos lê o JSON permitido",
                     fatos.ler_brutos(c1)[0]["id_caso"] == "C01")

            # --- dados reais (sob o espião) ---
            reais = fatos.ler_linhas()
            disp = fatos.execucoes_disponiveis(reais)
            conferir("real: 'v15-oculto' fora de execucoes_disponiveis", "v15" + OCULTO not in disp)
            conferir("real: v15 e v15-repeticao disponíveis", "v15" in disp and "v15-repeticao" in disp)
            conferir("real: v2-t0.7 não disponível", "v2-t0.7" not in disp)
            conferir("real: nenhuma linha oculta lida",
                     all(not l["versao_agente"].endswith(OCULTO) for l in reais))
            for v in ["v15", "v15-repeticao", "v8", "v4"]:
                esperado = comparar_versoes.acertos_por_caso(v)
                obtido = fatos.acertos_por_caso(fatos.linhas_da_execucao(reais, v))
                conferir(f"real: acertos_por_caso({v}) igual ao de comparar_versoes",
                         obtido == esperado)

            p15 = fatos.caminho_brutos("v15", "2026-10-27 19:16")
            conferir("real: caminho_brutos v15",
                     p15 and p15.endswith("brutos_v15_2026-10-27_1920.json"), p15)
            pr = fatos.caminho_brutos("v15-repeticao", "2026-11-27 18:19")
            conferir("real: caminho_brutos v15-repeticao",
                     pr and pr.endswith("brutos_v15-repeticao_2026-11-27_1824.json"), pr)

            registros = fatos.ler_brutos(pr)
            travas = fatos.contar_travas(registros)
            independente = {s: [f"{r['id_caso']} ({r['ordem']})" for r in registros
                                if r["resposta"].get(s)] for s in fatos.SINAIS_BRUTOS}
            conferir("real: contar_travas confere com contagem independente",
                     travas["casos"] == independente
                     and travas["contagem"] == {s: len(v) for s, v in independente.items()})
        finally:
            builtins.open = open_original


bloco("parte A", parte_a)

conferir("espião: nenhum caminho aberto contém 'oculto'",
         not any("oculto" in caminho.lower() for caminho in abertos),
         [c for c in abertos if "oculto" in c.lower()])
conferir("espião registrou aberturas (o teste realmente observou)", len(abertos) > 0)

with open_original(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fatos.py"),
                   encoding="utf-8") as f:
    codigo = f.read()
conferir("fatos.py não contém 'casos_ocultos' nem 'ARQUIVO_CASOS_OCULTOS'",
         "casos_ocultos" not in codigo and "ARQUIVO_CASOS_OCULTOS" not in codigo)

conferir("CSV real intacto (mtime igual antes e depois)",
         os.stat(ARQUIVO_CSV).st_mtime == mtime_antes)

# ---------------------------------------------------------------------------
# PARTE B — resumo, comparação e montar_fatos
# ---------------------------------------------------------------------------
# Os valores esperados abaixo foram calculados À MÃO a partir das linhas
# inventadas; nada é calculado pelo código testado.
print("\nPARTE B — resumo, comparação e montar_fatos")


def linha_mao(caso, acao, ordem, acertou, tipo="", campos="", obs="", tempo=2.0, tokens=1000):
    """Linha no formato de fatos.ler_linhas (já com os números convertidos)."""
    return {"data": "2026-02-01 10:00", "versao_agente": "vT", "id_caso": caso,
            "categoria": acao, "dificuldade": "facil", "execucao_n": 1, "ordem": ordem,
            "acertou": acertou, "campos_errados": campos, "tipo_erro": tipo,
            "tempo_s": tempo, "tokens": tokens, "custo": "0,0", "n_passos": 1,
            "observacao": obs}


# 3 casos x 3 ordens. Tempos: 10 + 2+2 + 2+4+2 + 2+2+2 = 28 (média 28/9 = 3,11;
# sem a 1ª: 18/8 = 2,25; máximo 10). Tokens: 3x1000 + 3x2000 + 3x3000 -> média 2000.
LINHAS_MAO = [
    linha_mao("C01", "registrar", "original", 1, tempo=10.0, tokens=1000),
    linha_mao("C01", "registrar", "invertida", 1, tokens=1000),
    linha_mao("C01", "registrar", "girada", 1, tokens=1000),
    linha_mao("C02", "perguntar", "original", 1, tokens=2000),
    linha_mao("C02", "perguntar", "invertida", 0, tipo="acao", obs="registrou", tempo=4.0, tokens=2000),
    linha_mao("C02", "perguntar", "girada", 1, tokens=2000),
    linha_mao("C03", "ignorar", "original", 0, tipo="formato", obs="sem JSON", tokens=3000),
    linha_mao("C03", "ignorar", "invertida", 0, tipo="campos", campos="valor", obs="valor errado", tokens=3000),
    linha_mao("C03", "ignorar", "girada", 1, tokens=3000),
]

RESUMO_ESPERADO = {
    "rotulo": "vT", "data": "2026-02-01 10:00",
    "acertos": 6, "total": 9, "percentual": 67,
    "por_acao": {"registrar": {"acertos": 3, "total": 3},
                 "perguntar": {"acertos": 2, "total": 3},
                 "ignorar": {"acertos": 1, "total": 3}},
    "por_ordem": {"original": {"acertos": 2, "total": 3},
                  "invertida": {"acertos": 1, "total": 3},
                  "girada": {"acertos": 3, "total": 3}},
    "erros_por_tipo": {"formato": 1, "acao": 1, "campos": 1},
    "erros": [
        {"caso": "C02", "ordem": "invertida", "tipo_erro": "acao",
         "campos_errados": "", "observacao": "registrou"},
        {"caso": "C03", "ordem": "original", "tipo_erro": "formato",
         "campos_errados": "", "observacao": "sem JSON"},
        {"caso": "C03", "ordem": "invertida", "tipo_erro": "campos",
         "campos_errados": "valor", "observacao": "valor errado"},
    ],
    "tempo_medio_s": 3.11, "tempo_medio_sem_primeira_s": 2.25,
    "tempo_max_s": 10.0, "tokens_medios": 2000,
}


def teste_resumo():
    r = fatos.resumo_execucao(LINHAS_MAO)
    conferir("resumo: resultado inteiro igual ao esperado", r == RESUMO_ESPERADO, r)
    conferir("resumo: tempo_medio_sem_primeira_s = 2.25 (18/8)",
             r["tempo_medio_sem_primeira_s"] == 2.25)
    conferir("resumo: tokens_medios é inteiro", isinstance(r["tokens_medios"], int))


def teste_resumo_uma_linha():
    r = fatos.resumo_execucao([LINHAS_MAO[0]])
    conferir("resumo de 1 linha: tempo_medio_sem_primeira_s é None",
             r["tempo_medio_sem_primeira_s"] is None)
    conferir("resumo de 1 linha: erros_por_tipo tem as 3 chaves zeradas",
             r["erros_por_tipo"] == {"formato": 0, "acao": 0, "campos": 0}
             and r["erros"] == [])


def teste_comparacao_normal():
    base = {"C01": 3, "C02": 3, "C03": 1, "C04": 0}
    nova = {"C01": 3, "C02": 2, "C03": 3}   # C04 ausente na nova -> conta 0
    c = fatos.comparar_com_base(base, nova)
    conferir("comparar normal: ganhos e perdas", c["ganhos"] == ["C03"] and c["perdas"] == ["C02"], c)
    conferir("comparar normal: totais e máximo",
             (c["total_base"], c["total_nova"], c["maximo"]) == (7, 8, 12))
    conferir("comparar normal: régua e alvo", c["regua"] == "normal" and c["alvo"] is None
             and c["subida_alvo"] is None)
    conferir("comparar normal: casos em ordem, com C04 ausente valendo 0",
             [x["caso"] for x in c["casos"]] == ["C01", "C02", "C03", "C04"]
             and c["casos"][3]["nova"] == 0 and c["casos"][3]["base"] == 0)
    c02 = c["casos"][1]
    conferir("comparar normal: caso C02 (estável -> sensível) mudou",
             c02 == {"caso": "C02", "base": 3, "nova": 2, "situacao_base": "estável ✓",
                     "situacao_nova": "sensível", "mudou": True}, c02)
    conferir("comparar normal: C01 e C04 não mudaram",
             c["casos"][0]["mudou"] is False and c["casos"][3]["mudou"] is False)
    nomes = [x["nome"] for x in c["condicoes"]]
    conferir("comparar normal: 3 condições (perdas, ganhos, total)",
             len(nomes) == 3 and "perdas" in nomes[0] and "ganhos" in nomes[1]
             and "total" in nomes[2], nomes)
    conferir("comparar normal: cumpridas = [False, False, True]",
             [x["cumprida"] for x in c["condicoes"]] == [False, False, True])
    conferir("comparar normal: aprovada igual a versao_aprovada e a all(cumprida)",
             c["aprovada"] is comparar_versoes.versao_aprovada(base, nova) is False
             and c["aprovada"] == all(x["cumprida"] for x in c["condicoes"]))


def teste_comparacao_neutra():
    base, nova = {"C01": 3, "C02": 1}, {"C01": 3, "C02": 2}
    c = fatos.comparar_com_base(base, nova, neutra=True)
    nomes = [x["nome"] for x in c["condicoes"]]
    conferir("comparar neutra: régua 'neutra' e 2 condições (perdas, total)",
             c["regua"] == "neutra" and len(nomes) == 2 and "perdas" in nomes[0]
             and "total" in nomes[1], nomes)
    conferir("comparar neutra: aprovada (0 perdas, total subiu, sem ganhos)",
             c["aprovada"] is True and c["aprovada"] == comparar_versoes.versao_aprovada(base, nova, neutra=True)
             and all(x["cumprida"] for x in c["condicoes"]))
    conferir("comparar normal com os mesmos dados: reprova (0 ganhos)",
             fatos.comparar_com_base(base, nova)["aprovada"] is False)


def teste_comparacao_dirigida():
    base, nova = {"C01": 3, "C02": 0}, {"C01": 3, "C02": 2}
    c = fatos.comparar_com_base(base, nova, alvo="C02")
    nomes = [x["nome"] for x in c["condicoes"]]
    conferir("comparar dirigida: régua, alvo e subida_alvo = 2",
             c["regua"] == "dirigida" and c["alvo"] == "C02" and c["subida_alvo"] == 2)
    conferir("comparar dirigida: 3 condições (perdas, subida, total)",
             len(nomes) == 3 and "perdas" in nomes[0] and "subida" in nomes[1]
             and "total" in nomes[2], nomes)
    conferir("comparar dirigida: aprovada igual a versao_aprovada",
             c["aprovada"] is True and c["aprovada"] == comparar_versoes.versao_aprovada(base, nova, alvo="C02")
             and all(x["cumprida"] for x in c["condicoes"]))
    c2 = fatos.comparar_com_base(base, {"C01": 3, "C02": 1}, alvo="C02")
    conferir("comparar dirigida: subida 1 (< 2) reprova",
             c2["subida_alvo"] == 1 and c2["aprovada"] is False
             and c2["condicoes"][1]["cumprida"] is False)


def soma_acertou_csv(rotulo):
    """Conta direto no CSV (sem usar fatos) os acertos das linhas do rótulo."""
    total = 0
    with open_original(ARQUIVO_CSV, encoding="utf-8-sig", newline="") as f:
        for linha in csv.DictReader(f, delimiter=";"):
            if linha["versao_agente"] == rotulo and linha["ordem"] in ORDENS:
                total += int(linha["acertou"])
    return total


def teste_montar_real():
    fa = fatos.montar_fatos("v15-repeticao", "v15")
    texto = json.dumps(fa, ensure_ascii=False)   # falha se não for serializável
    conferir("montar_fatos real: serializável em JSON", len(texto) > 0)
    conferir("montar_fatos real: acertos da versão = soma contada direto no CSV",
             fa["versao"]["acertos"] == soma_acertou_csv("v15-repeticao"), fa["versao"]["acertos"])
    conferir("montar_fatos real: base v15 = soma contada direto no CSV",
             fa["base"]["acertos"] == soma_acertou_csv("v15"))
    conferir("montar_fatos real: sem ganhos nem perdas, não aprovada",
             fa["comparacao"]["ganhos"] == [] and fa["comparacao"]["perdas"] == []
             and fa["comparacao"]["aprovada"] is False)
    conferir("montar_fatos real: versão de calibração", fa["versao_eh_calibracao"] is True)
    conferir("montar_fatos real: nomes dos brutos",
             fa["brutos"] == {"versao": "brutos_v15-repeticao_2026-11-27_1824.json",
                              "base": "brutos_v15_2026-10-27_1920.json"}, fa["brutos"])
    conferir("montar_fatos real: travas de versão e base presentes",
             fa["travas"]["versao"] is not None and fa["travas"]["base"] is not None)
    conferir("montar_fatos real: 'oculto' não aparece nos fatos", "oculto" not in texto.lower())
    fb = fatos.montar_fatos("v15")
    conferir("montar_fatos real: v15 contra a própria base não é de calibração",
             fb["versao_eh_calibracao"] is False)


def teste_montar_erros():
    conferir("montar_fatos: rótulo oculto na versão -> ValueError",
             levanta(lambda: fatos.montar_fatos("v15" + OCULTO), "oculto"))
    conferir("montar_fatos: rótulo oculto na base -> ValueError",
             levanta(lambda: fatos.montar_fatos("v15", base="v15" + OCULTO), "oculto"))
    conferir("montar_fatos: alvo fora dos casos -> ValueError",
             levanta(lambda: fatos.montar_fatos("v15", alvo="C99")))
    conferir("montar_fatos: neutra e alvo juntos -> ValueError",
             levanta(lambda: fatos.montar_fatos("v15", neutra=True, alvo="C08")))


for nome_b, func_b in [("resumo", teste_resumo), ("resumo 1 linha", teste_resumo_uma_linha),
                       ("comparação normal", teste_comparacao_normal),
                       ("comparação neutra", teste_comparacao_neutra),
                       ("comparação dirigida", teste_comparacao_dirigida),
                       ("montar_fatos real", teste_montar_real),
                       ("montar_fatos erros", teste_montar_erros)]:
    bloco(nome_b, func_b)

# ---------------------------------------------------------------------------
passaram =sum(1 for _, ok in resultados if ok)
print(f"\n{passaram}/{len(resultados)} verificações passaram")
sys.exit(0 if passaram == len(resultados) else 1)
