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
from comparar_versoes import (
    MAXIMO_PERDAS,
    MINIMO_GANHOS,
    MINIMO_SUBIDA_ALVO,
    NOMES_ORDENS,
    contar_mudancas,
    situacao,
    versao_aprovada,
)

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

# Valores possíveis, fixos, para os resumos terem sempre as mesmas chaves.
ACOES = ["registrar", "perguntar", "ignorar"]
TIPOS_ERRO = ["formato", "acao", "campos"]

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


# ---------------------------------------------------------------------------
# AS DUAS FUNÇÕES CENTRAIS (roteiros mantidos; corpos escritos na T03, em 05/12)
# ---------------------------------------------------------------------------

# ROTEIRO de resumo_execucao  (sem a solução; os passos são só o caminho)
#
# Analogia: você é o professor que recebeu as provas de uma turma (as linhas
# da execução) e precisa preencher a ficha-resumo: nota geral, nota por
# matéria (ação), nota por turno (ordem), tipos de erro e tempo gasto.
#
# Passos:
#   1. Conte `total` (len) e `acertos` (sum dos valores de "acertou").
#      O percentual é round(100 * acertos / total).
#   2. Para "por_acao" e "por_ordem": percorra as linhas com `for` e vá
#      somando num dicionário. Dica: dicionario.setdefault(chave, valor_inicial)
#      devolve o valor existente ou cria um novo, e evita o "if chave not in".
#      A ação esperada está na coluna "categoria"; a ordem, na coluna "ordem".
#   3. "erros_por_tipo": comece com as 3 chaves de TIPOS_ERRO valendo 0 (assim
#      elas aparecem mesmo sem erros) e some 1 para cada linha com tipo_erro.
#   4. "erros": uma compreensão de lista com as linhas em que acertou == 0,
#      guardando só as 5 chaves pedidas, na ordem em que vieram do CSV.
#   5. Tempos: sum() / len() com round(..., 2). Para a média "sem a primeira",
#      fatie a lista (linhas_exec[1:]); com 1 linha só, devolva None.
#      max() dá o tempo máximo. Tokens: média com round(...) (inteiro).
#   6. "rotulo" e "data" vêm da primeira linha (todas as linhas da execução
#      têm os mesmos).
#
# Conceitos: dicionário, setdefault/get, laço for, sum(), len(), max(),
# round(), fatiamento de lista, compreensão de lista.
def resumo_execucao(linhas_exec):
    """Resume UMA execução (as linhas de uma versão, no protocolo de 3 ordens).

    Devolve um dicionário com as chaves:
      "rotulo", "data"              -> da execução
      "acertos", "total"            -> contagem de linhas com acertou == 1 e de linhas
      "percentual"                  -> round(100 * acertos / total)
      "por_acao"                    -> {acao: {"acertos": n, "total": n}}; a ação
                                       esperada está na coluna "categoria"
      "por_ordem"                   -> idem, pela coluna "ordem"
      "erros_por_tipo"              -> {tipo: n}, sempre com as 3 chaves de TIPOS_ERRO
      "erros"                       -> lista, na ordem do CSV, de {"caso", "ordem",
                                       "tipo_erro", "campos_errados", "observacao"}
                                       das linhas com acertou == 0
      "tempo_medio_s"               -> round(média de tempo_s, 2)
      "tempo_medio_sem_primeira_s"  -> média sem a 1ª linha (carga a frio do modelo);
                                       None se houver 1 linha só
      "tempo_max_s"                 -> round(maior tempo_s, 2)
      "tokens_medios"               -> round(média de tokens), inteiro
    """
    # --- Bloco 1a: nota geral (quantas respostas, quantas certas, percentual) ---
    total = len(linhas_exec)
    acertos = sum(linha["acertou"] for linha in linhas_exec)
    percentual = round(100 * acertos / total)

    # --- Bloco 1b: nota por ação e por ordem (dicionário de dicionários) ---
    # Cada ação/ordem é uma "gaveta" com dois contadores; setdefault cria a
    # gaveta na primeira vez em que a chave aparece e a reaproveita depois.
    por_acao = {}
    por_ordem = {}
    for linha in linhas_exec:
        gaveta_acao = por_acao.setdefault(linha["categoria"], {"acertos": 0, "total": 0})
        gaveta_acao["total"] += 1
        gaveta_acao["acertos"] += linha["acertou"]

        gaveta_ordem = por_ordem.setdefault(linha["ordem"], {"acertos": 0, "total": 0})
        gaveta_ordem["total"] += 1
        gaveta_ordem["acertos"] += linha["acertou"]

    # --- Bloco 1c: erros por tipo (as 3 chaves sempre presentes, mesmo zeradas) ---
    erros_por_tipo = {tipo: 0 for tipo in TIPOS_ERRO}
    for linha in linhas_exec:
        if linha["tipo_erro"]:  # string vazia conta como "sem erro"
            erros_por_tipo[linha["tipo_erro"]] += 1

    # --- Bloco 2a: lista de erros (só as linhas erradas, na ordem do CSV) ---
    # Compreensão de lista: um "for" com filtro que monta cada item já no
    # formato pedido (só as 5 chaves; id_caso vira "caso").
    erros = [
        {
            "caso": linha["id_caso"],
            "ordem": linha["ordem"],
            "tipo_erro": linha["tipo_erro"],
            "campos_errados": linha["campos_errados"],
            "observacao": linha["observacao"],
        }
        for linha in linhas_exec
        if linha["acertou"] == 0
    ]

    # --- Bloco 2b: tempo e tokens ---
    tempos = [linha["tempo_s"] for linha in linhas_exec]
    tempo_medio_s = round(sum(tempos) / len(tempos), 2)
    # A 1ª resposta inclui a carga a frio do modelo; tirá-la mostra o ritmo normal.
    restantes = tempos[1:]
    if restantes:
        tempo_medio_sem_primeira_s = round(sum(restantes) / len(restantes), 2)
    else:
        tempo_medio_sem_primeira_s = None  # 1 linha só: não há média sem a 1ª
    tempo_max_s = round(max(tempos), 2)
    tokens_medios = round(sum(linha["tokens"] for linha in linhas_exec) / total)

    # --- Bloco 2c: a ficha-resumo; rótulo e data vêm da 1ª linha ---
    primeira = linhas_exec[0]
    return {
        "rotulo": primeira["versao_agente"],
        "data": primeira["data"],
        "acertos": acertos,
        "total": total,
        "percentual": percentual,
        "por_acao": por_acao,
        "por_ordem": por_ordem,
        "erros_por_tipo": erros_por_tipo,
        "erros": erros,
        "tempo_medio_s": tempo_medio_s,
        "tempo_medio_sem_primeira_s": tempo_medio_sem_primeira_s,
        "tempo_max_s": tempo_max_s,
        "tokens_medios": tokens_medios,
    }


# ROTEIRO de comparar_com_base  (sem a solução)
#
# Analogia: é o boletim de uma turma comparado com o da turma do ano passado:
# lista aluno a aluno quem melhorou e quem piorou, e no fim diz se a nova
# turma "passa de ano" segundo regras já escritas.
#
# Passos:
#   1. NÃO reescreva as regras: reaproveite as funções importadas.
#      situacao(n) traduz 0 a 3 acertos em palavras; contar_mudancas(base, nova)
#      devolve (ganhos, perdas); versao_aprovada(...) decide a aprovação.
#   2. "casos": percorra sorted(acertos_base). Para cada caso, o valor na nova
#      é acertos_nova.get(caso, 0) (caso ausente conta 0). "mudou" é
#      situacao_base != situacao_nova.
#   3. Totais: sum(dicionario.values()); "maximo" é 3 * len(acertos_base).
#   4. "regua": "dirigida" se há alvo, senão "neutra" se neutra, senão "normal".
#      "subida_alvo" = nova - base do alvo (None fora da dirigida).
#   5. "condicoes": lista de dicionários {"nome", "valor", "limite", "cumprida"}.
#      Use as constantes MAXIMO_PERDAS, MINIMO_GANHOS e MINIMO_SUBIDA_ALVO como
#      limites. Normal: perdas, ganhos, total. Neutra: perdas, total.
#      Dirigida: perdas, subida do caso-alvo, total. Os nomes devem conter as
#      palavras "perdas", "ganhos", "subida" e "total".
#   6. "aprovada" é o resultado de versao_aprovada(...), nunca recalculado.
#
# Conceitos: laço for, dict.get, sorted(), sum(), len(), listas de
# dicionários, if/elif/else, reaproveitar funções em vez de reescrevê-las.
def comparar_com_base(acertos_base, acertos_nova, neutra=False, alvo=None):
    """Compara duas execuções caso a caso e aplica a régua de aprovação.

    Recebe dois dicionários {id_caso: acertos de 0 a 3}. Devolve um dicionário:
      "casos"       -> lista, em sorted(acertos_base), de {"caso", "base", "nova",
                       "situacao_base", "situacao_nova", "mudou"}
      "ganhos", "perdas"          -> listas de contar_mudancas()
      "total_base", "total_nova"  -> somas de acertos
      "maximo"      -> 3 * len(acertos_base)
      "regua"       -> "normal", "neutra" ou "dirigida"
      "alvo"        -> o caso-alvo ou None
      "subida_alvo" -> acertos_nova[alvo] - acertos_base[alvo]; None fora da dirigida
      "condicoes"   -> lista de {"nome", "valor", "limite", "cumprida"}:
                       normal: perdas, ganhos, total; neutra: perdas, total;
                       dirigida: perdas, subida do caso-alvo, total
      "aprovada"    -> o resultado de versao_aprovada(...)
    """
    # --- 1. Ganhos e perdas: a regra já existe, só reaproveitamos ---
    ganhos, perdas = contar_mudancas(acertos_base, acertos_nova)

    # --- 2. Boletim caso a caso, em ordem alfabética dos casos da base ---
    casos = []
    for caso in sorted(acertos_base):
        base = acertos_base[caso]
        nova = acertos_nova.get(caso, 0)  # caso ausente na nova conta como 0
        situacao_base = situacao(base)
        situacao_nova = situacao(nova)
        casos.append({
            "caso": caso,
            "base": base,
            "nova": nova,
            "situacao_base": situacao_base,
            "situacao_nova": situacao_nova,
            "mudou": situacao_base != situacao_nova,
        })

    # --- 3. Totais (somas dos valores dos dicionários) ---
    total_base = sum(acertos_base.values())
    total_nova = sum(acertos_nova.values())
    maximo = 3 * len(acertos_base)

    # --- 4 e 5. Régua e condições: cada condição mostra valor, limite e se foi cumprida ---
    # Perdas e total valem em todas as réguas; a do meio muda (ou some, na neutra).
    cond_perdas = {"nome": "perdas de casos estáveis ✓", "valor": len(perdas),
                   "limite": MAXIMO_PERDAS, "cumprida": len(perdas) <= MAXIMO_PERDAS}
    cond_total = {"nome": "total de acertos não cai", "valor": total_nova,
                  "limite": total_base, "cumprida": total_nova >= total_base}

    subida_alvo = None
    if alvo is not None:
        regua = "dirigida"
        subida_alvo = acertos_nova.get(alvo, 0) - acertos_base.get(alvo, 0)
        cond_meio = {"nome": f"subida do caso-alvo {alvo} (ordens)", "valor": subida_alvo,
                     "limite": MINIMO_SUBIDA_ALVO, "cumprida": subida_alvo >= MINIMO_SUBIDA_ALVO}
        condicoes = [cond_perdas, cond_meio, cond_total]
    elif neutra:
        regua = "neutra"
        condicoes = [cond_perdas, cond_total]  # a neutra não exige ganhos
    else:
        regua = "normal"
        cond_meio = {"nome": "ganhos de casos estáveis ✓", "valor": len(ganhos),
                     "limite": MINIMO_GANHOS, "cumprida": len(ganhos) >= MINIMO_GANHOS}
        condicoes = [cond_perdas, cond_meio, cond_total]

    # --- 6. A decisão vem da função oficial; as condições acima só a explicam ---
    aprovada = versao_aprovada(acertos_base, acertos_nova, neutra=neutra, alvo=alvo)

    return {
        "casos": casos,
        "ganhos": ganhos,
        "perdas": perdas,
        "total_base": total_base,
        "total_nova": total_nova,
        "maximo": maximo,
        "regua": regua,
        "alvo": alvo,
        "subida_alvo": subida_alvo,
        "condicoes": condicoes,
        "aprovada": aprovada,
    }


def montar_fatos(versao, base=BASE_OFICIAL, neutra=False, alvo=None,
                 caminho_csv=ARQUIVO_CSV, pasta_brutos=PASTA_RESULTADOS):
    """Junta tudo num dicionário serializável em JSON (é o que o redator recebe):
    resumo da versão e da base, comparação, nomes dos brutos e contagem de travas.
    Levanta ValueError se neutra e alvo vêm juntos, se algum rótulo é oculto
    (conferido antes de ler qualquer arquivo) ou se o alvo não é um caso da base."""

    if neutra and alvo is not None:
        raise ValueError("As réguas neutra e dirigida (alvo) não podem ser usadas juntas.")
    # Lacre: confere os rótulos ANTES de abrir qualquer arquivo.
    for rotulo in (versao, base):
        if eh_oculto(rotulo):
            raise ValueError(f"O rótulo {rotulo!r} é do conjunto oculto e não pode ser lido.")

    linhas = ler_linhas(caminho_csv)
    exec_nova = linhas_da_execucao(linhas, versao)
    exec_base = linhas_da_execucao(linhas, base)
    acertos_nova = acertos_por_caso(exec_nova)
    acertos_base = acertos_por_caso(exec_base)
    if alvo is not None and alvo not in acertos_base:
        raise ValueError(f"O alvo {alvo!r} não é um caso da base {base!r}.")

    brutos = {}
    travas = {}
    for nome, rotulo, execucao in (("versao", versao, exec_nova), ("base", base, exec_base)):
        caminho = caminho_brutos(rotulo, execucao[0]["data"], pasta_brutos)
        brutos[nome] = os.path.basename(caminho) if caminho else None
        travas[nome] = None
        if caminho:
            registros = ler_brutos(caminho)
            # Só conta se os brutos casam com a execução (mesmo número de respostas).
            if len(registros) == len(execucao):
                travas[nome] = contar_travas(registros)

    return {
        "versao": resumo_execucao(exec_nova),
        "base": resumo_execucao(exec_base),
        "versao_eh_calibracao": "-" in versao,
        "comparacao": comparar_com_base(acertos_base, acertos_nova, neutra, alvo),
        "brutos": brutos,
        "travas": travas,
    }
