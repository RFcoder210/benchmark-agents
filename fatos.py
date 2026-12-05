# Fatos de uma execução do benchmark (parte 1: leitura dos dados e lacre do oculto).
#
# Analogia: este módulo é o arquivista que só entrega as pastas liberadas.
# Quem pede um documento recebe apenas o que está no arquivo comum; as pastas
# do "conjunto oculto" ficam trancadas e o arquivista nem as abre para olhar.
#
# Sem modelo e sem tela: só lê resultados/resultados.csv e resultados/brutos_*.json
# e conta. Nunca lê o conjunto oculto: toda linha ou arquivo com "-oculto" no
# rótulo é descartado na leitura, antes de qualquer conversão ou armazenamento.
#
# Não usa comparar_versoes.acertos_por_caso(): aquela função encerra o programa
# (sys.exit) quando falta a versão e não filtra o oculto. Aqui a regra é refeita
# com erros comuns (ValueError) e com o lacre.

import csv
import glob
import json
import os
from datetime import datetime

from benchmark import ARQUIVO_CSV, PASTA_RESULTADOS
from comparar_versoes import NOMES_ORDENS

# Versão oficial de referência. Atualize junto do HISTORICO do dashboard.py
# ao aprovar uma nova versão.
BASE_OFICIAL = "v15"

# Rótulos que terminam assim são do conjunto oculto e nunca são lidos.
SUFIXO_OCULTO = "-oculto"

# Sinais gravados nas respostas cruas (brutos) que indicam que uma trava em
# Python agiu. Brutos antigos podem não ter todos.
SINAIS_BRUTOS = [
    "chamada_recuperada",
    "valor_travado",
    "pagamento_retirado",
    "pagamento_travado",
    "categoria_travada",
    "categoria_divergente",
    "dica_categoria",
]

# Formatos de data: o CSV grava o início da execução; o nome do brutos, o fim.
FORMATO_DATA_CSV = "%Y-%m-%d %H:%M"
FORMATO_CARIMBO = "%Y-%m-%d_%H%M"


def eh_oculto(rotulo):
    """True se o rótulo é do conjunto oculto (termina em '-oculto')."""
    return str(rotulo).endswith(SUFIXO_OCULTO)


def ler_linhas(caminho=ARQUIVO_CSV):
    """Lê o CSV de resultados e devolve uma lista de dicionários (uma por linha).
    A linha oculta é descartada assim que é lida; os números são convertidos
    (acertou, execucao_n e tokens para int; tempo_s para float). CSV inexistente
    devolve lista vazia."""

    if not os.path.exists(caminho):
        return []

    linhas = []
    with open(caminho, encoding="utf-8-sig", newline="") as arquivo:
        for linha in csv.DictReader(arquivo, delimiter=";"):
            # Lacre: a linha oculta nem chega a ser convertida ou guardada.
            if eh_oculto(linha["versao_agente"]):
                continue
            linha["acertou"] = int(linha["acertou"])
            linha["execucao_n"] = int(linha["execucao_n"])
            linha["tokens"] = int(linha["tokens"])
            linha["tempo_s"] = float(linha["tempo_s"].replace(",", "."))
            linhas.append(linha)
    return linhas


def _contar_por_caso(linhas_rotulo):
    """Devolve {id_caso: quantidade de linhas} (apoio para checar o protocolo)."""
    contagem = {}
    for linha in linhas_rotulo:
        contagem[linha["id_caso"]] = contagem.get(linha["id_caso"], 0) + 1
    return contagem


def _ultima_execucao(linhas, rotulo):
    """Linhas da execução mais recente do rótulo, só das 3 ordens do protocolo,
    na ordem do CSV. Lista vazia se não houver nenhuma."""

    do_rotulo = [l for l in linhas
                 if l["versao_agente"] == rotulo and l["ordem"] in NOMES_ORDENS]
    if not do_rotulo:
        return []
    ultima = max(l["data"] for l in do_rotulo)
    return [l for l in do_rotulo if l["data"] == ultima]


def _no_protocolo(linhas_exec):
    """True se todo caso tem exatamente 3 linhas (uma por ordem)."""
    return all(n == 3 for n in _contar_por_caso(linhas_exec).values())


def execucoes_disponiveis(linhas):
    """Rótulos cuja execução mais recente está no protocolo (3 linhas por caso),
    em ordem cronológica da data dessa execução. Nunca inclui rótulo oculto."""

    rotulos = {l["versao_agente"] for l in linhas if not eh_oculto(l["versao_agente"])}
    validos = []   # lista de (data, rotulo)
    for rotulo in rotulos:
        execucao = _ultima_execucao(linhas, rotulo)
        if execucao and _no_protocolo(execucao):
            validos.append((execucao[0]["data"], rotulo))
    validos.sort()
    return [rotulo for _, rotulo in validos]


def linhas_da_execucao(linhas, rotulo):
    """Linhas da execução mais recente do rótulo, no protocolo de 3 ordens.
    Levanta ValueError se o rótulo é oculto, se não há execução ou se algum
    caso não tem exatamente 3 linhas."""

    if eh_oculto(rotulo):
        raise ValueError(f"O rótulo {rotulo!r} é do conjunto oculto e não pode ser lido.")
    execucao = _ultima_execucao(linhas, rotulo)
    if not execucao:
        raise ValueError(f"Nenhuma execução do rótulo {rotulo!r} no protocolo de 3 ordens.")
    if not _no_protocolo(execucao):
        raise ValueError(f"A execução de {rotulo!r} foge do protocolo: "
                         "cada caso deve ter exatamente 3 linhas.")
    return execucao


def acertos_por_caso(linhas_exec):
    """Devolve {id_caso: soma de acertou}, de 0 a 3 por caso."""
    acertos = {}
    for linha in linhas_exec:
        acertos[linha["id_caso"]] = acertos.get(linha["id_caso"], 0) + linha["acertou"]
    return acertos


def caminho_brutos(rotulo, data, pasta=PASTA_RESULTADOS):
    """Acha o arquivo de respostas cruas da execução do rótulo que começou em `data`.
    O carimbo no nome do arquivo é o FIM da execução e a `data` do CSV é o INÍCIO;
    por isso vale o menor carimbo que seja maior ou igual à `data`.
    Devolve None se não houver candidato. Rótulo oculto levanta ValueError."""

    if eh_oculto(rotulo):
        raise ValueError(f"O rótulo {rotulo!r} é do conjunto oculto e não pode ser lido.")

    inicio = datetime.strptime(data, FORMATO_DATA_CSV)
    prefixo = f"brutos_{rotulo}_"
    melhor = None   # (carimbo, caminho)
    for caminho in glob.glob(os.path.join(pasta, f"brutos_{rotulo}_*.json")):
        nome = os.path.basename(caminho)
        if SUFIXO_OCULTO in nome:
            continue   # lacre: nunca considera arquivo oculto
        texto_carimbo = nome[len(prefixo):-len(".json")]
        try:
            carimbo = datetime.strptime(texto_carimbo, FORMATO_CARIMBO)
        except ValueError:
            continue   # nome fora do formato (ex.: outro rótulo com o mesmo começo)
        if carimbo >= inicio and (melhor is None or carimbo < melhor[0]):
            melhor = (carimbo, caminho)
    return melhor[1] if melhor else None


def ler_brutos(caminho):
    """Lê o JSON de respostas cruas. Recusa (ValueError), sem abrir, caminho oculto."""

    if SUFIXO_OCULTO in os.path.basename(caminho):
        raise ValueError("Arquivo do conjunto oculto: leitura recusada.")
    with open(caminho, encoding="utf-8") as arquivo:
        return json.load(arquivo)


def contar_travas(registros):
    """Conta quantas vezes cada sinal de SINAIS_BRUTOS foi verdadeiro.
    Devolve {"contagem": {sinal: n}, "casos": {sinal: ["C08 (invertida)", ...]}}."""

    contagem = {sinal: 0 for sinal in SINAIS_BRUTOS}
    casos = {sinal: [] for sinal in SINAIS_BRUTOS}
    for registro in registros:
        for sinal in SINAIS_BRUTOS:
            if registro["resposta"].get(sinal):   # brutos antigos podem não ter o sinal
                contagem[sinal] += 1
                casos[sinal].append(f"{registro['id_caso']} ({registro.get('ordem', 'original')})")
    return {"contagem": contagem, "casos": casos}
