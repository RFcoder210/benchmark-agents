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
passaram = sum(1 for _, ok in resultados if ok)
print(f"\n{passaram}/{len(resultados)} verificações passaram")
sys.exit(0 if passaram == len(resultados) else 1)
