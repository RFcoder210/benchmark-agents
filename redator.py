# redator.py - o "redator" do agente analista do eval.
#
# Analogia: é o repórter que só escreve com os números que a apuração entregou.
# O Python faz a apuração (fatos.py calcula tudo); o modelo local só redige o
# texto. Este arquivo: (1) transforma os fatos num texto compacto, (2) chama o
# modelo no Ollama fixado e (3) guarda os esqueletos que o usuário escreve na T06
# (o prompt e a verificação de que todo número citado existe nos fatos).
#
# Nenhuma função daqui lê o conjunto oculto: os fatos já chegam filtrados.

import json  # serializa os fatos para extrair os números permitidos
import re    # expressões regulares: procurar padrões dentro de textos
import time  # mede o tempo da chamada ao modelo

import ambiente  # aponta para o Ollama fixado; precisa vir antes de "import ollama"
import ollama

from agente import MODELO

# ---------------------------------------------------------------------------
# PROMPT DO ANALISTA  >>> PARTE PARA VOCÊ ESCREVER (T06) <<<
#
# Analogia: é o "briefing" que o editor entrega ao repórter antes da matéria.
# Roteiro do que o prompt deve pedir (escreva com suas palavras):
#   1. Papel: analista de avaliação de agentes de IA.
#   2. Português do Brasil, tom formal e objetivo.
#   3. Usar SÓ números presentes nos fatos e NUNCA calcular números novos
#      (nada de somar, subtrair ou arredondar por conta própria).
#   4. A decisão da régua vem pronta nos fatos: o modelo a RELATA, não a decide.
#   5. Numa calibração (rótulo com hífen, ex.: v15-repeticao), falar de
#      consistência e ruído (limiar de 2 a 4 casos ao só reordenar os exemplos;
#      1 execução por ordem), e não de aprovação.
#   6. Seções curtas: Resumo, O que mudou, Erros, Tempo e tokens, Conclusão.
#   7. Até cerca de 300 palavras.
#   8. Não mencionar o conjunto oculto.
# Conceito de Python: uma string de várias linhas, entre aspas triplas ("""...""").
# ---------------------------------------------------------------------------
# Escrito pela sessão a pedido do usuário (06/12/2026). O prompt não contém
# nenhum algarismo de propósito: se ele citasse "2 a 4 casos", o modelo poderia
# repetir esses números, e a verificação os marcaria como sem lastro quando não
# estivessem nos fatos daquela execução.
# Mudança de 08/12/2026 (T10, a única permitida): regra contra classificações e
# julgamentos fora dos fatos. Na 1ª análise real, o modelo leu "casos que não
# mudaram: 15" como "os 15 casos permaneceram estáveis" (o C08 é sensível) e
# chamou de "não significativa" uma diferença de tempo, sem base nos fatos.
# 2ª mudança testada e DESFEITA em 08/12/2026: trocar "as condições cumpridas
# ou não" por "para cada condição, diga se ela foi cumprida ou não cumprida"
# tirou a frase ambígua, mas o modelo voltou a dizer "todos os casos
# permaneceram estáveis" e "variação significativa" (temperatura 0: o efeito
# veio da mudança no prompt, não de sorte). Lição: num modelo pequeno, mexer
# numa regra desfaz outra; o conserto robusto é o Python dizer nos fatos quais
# casos são sensíveis.
PROMPT_ANALISTA = """Você é um analista de avaliação de agentes de IA. Recebe os fatos de uma execução de um benchmark, já calculados em Python, e redige uma análise curta para o dono do projeto.

Regras obrigatórias:
- Escreva em português do Brasil, com tom formal e objetivo.
- Use somente números que aparecem nos fatos. Nunca calcule números novos: não some, não subtraia, não faça médias nem diferenças. Se quiser comparar dois valores, cite os dois como estão nos fatos.
- Escreva decimais com vírgula (por exemplo, o fato 7.08 vira 7,08).
- A decisão da régua já vem pronta nos fatos. Relate essa decisão e as condições cumpridas ou não; não decida nem opine se a versão deveria ser aprovada.
- Se os fatos disserem que é um lote de calibração, não fale em aprovação nem em reprovação. Fale de consistência e de ruído: só reordenar os exemplos do prompt já muda alguns casos, e cada ordem roda uma única vez, então um caso "estável" pode ser sorte. Diga se a repetição confirmou a base ou se divergiu dela.
- Não invente causas que não estejam nos fatos. Para explicar um erro, use a observação que acompanha o erro.
- Não acrescente classificações nem julgamentos que não estejam nos fatos. Um caso que não mudou não é, por isso, um caso estável: só chame um caso de estável ou de sensível se os fatos o chamarem assim. Não diga se uma diferença é grande, pequena ou significativa; cite os dois valores e deixe o julgamento para o leitor.
- Não mencione nenhum conjunto de casos além dos que aparecem nos fatos.

Formato da resposta: em Markdown, com estas cinco seções e títulos de nível dois, nesta ordem:
## Resumo
## O que mudou
## Erros
## Tempo e tokens
## Conclusão

Seja breve: no máximo cerca de trezentas palavras no total, com frases curtas."""


# ---------------------------------------------------------------------------
# VERIFICAÇÃO DE NÚMEROS  >>> PARTES PARA VOCÊ ESCREVER (T06) <<<
#
# Ideia: "o analista é avaliado, não só confiado". Depois que o modelo escreve,
# o Python confere se cada número do texto existe nos fatos. Número sem lastro
# = o modelo inventou ou calculou por conta própria.
# ---------------------------------------------------------------------------
def numeros_do_texto(texto):
    """Devolve, na ordem, os números citados no texto, como strings.

    Ignora números que fazem parte de palavras com letras (C08, v15,
    v15-repeticao2, qwen3, 4b, 1ª). Exemplos:
        "44/45" -> ["44", "45"];  "98%" -> ["98"];  "7,08 s" -> ["7,08"]

    Roteiro:
      1. Apague as palavras que contêm letra, trocando-as por espaço:
             re.sub(r"\\b\\w*[^\\W\\d_]\\w*\\b", " ", texto)
         (analogia: riscar com caneta tudo o que é nome, sobrando só os números).
      2. Com o texto limpo, ache os números:
             re.findall(r"\\d+(?:[.,]\\d+)?", limpo)
      3. Devolva a lista (sem converter: continuam strings, com a vírgula).
    Conceitos: expressão regular, re.sub, re.findall, lista.
    """
    # Passo 1: "risca" toda palavra que tem pelo menos uma letra (C08, v15,
    # qwen3, 4b, 1ª). [^\W\d_] quer dizer "letra": um caractere de palavra (\w)
    # que não é dígito nem sublinhado. \w* dos dois lados pega o resto da palavra.
    limpo = re.sub(r"\b\w*[^\W\d_]\w*\b", " ", texto)
    # Passo 2: no que sobrou, acha os números: um ou mais dígitos, seguidos,
    # opcionalmente, de vírgula ou ponto e mais dígitos (7,08 ou 7.08).
    return re.findall(r"\d+(?:[.,]\d+)?", limpo)


def numeros_sem_lastro(texto, fatos):
    """Devolve os números do texto que NÃO existem nos fatos (sem repetição,
    na ordem em que aparecem).

    Roteiro:
      1. Pegue permitidos = numeros_permitidos(fatos).
      2. Para cada número de numeros_do_texto(texto):
           - troque a vírgula por ponto e converta para float;
           - conte as casas decimais k (o que vem depois do separador);
           - aceite se algum p de permitidos tiver round(p, k) == número
             (assim "7,1" é aceito quando o fato é 7,08: o modelo pode
             arredondar para menos casas, mas não inventar);
           - se não aceito e ainda não está na lista de saída, acrescente o
             número COMO ESTAVA ESCRITO no texto.
      3. Devolva a lista dos não aceitos.
    Conceitos: laço for, float(), round(), any(), lista sem repetição.
    """
    permitidos = numeros_permitidos(fatos)  # a "lista de convidados"
    sem_lastro = []                         # quem foi barrado na porta
    for escrito in numeros_do_texto(texto):
        com_ponto = escrito.replace(",", ".")   # "7,08" -> "7.08"
        valor = float(com_ponto)                # "7.08" -> 7.08
        # Casas decimais: o que vem depois do ponto ("7.1" -> 1; "44" -> 0).
        casas = len(com_ponto.split(".")[1]) if "." in com_ponto else 0
        # Aceito se algum permitido, arredondado às mesmas casas, dá o valor.
        aceito = any(round(p, casas) == valor for p in permitidos)
        if not aceito and escrito not in sem_lastro:
            sem_lastro.append(escrito)          # guarda como estava escrito
    return sem_lastro


# ---------------------------------------------------------------------------
# VERIFICAÇÃO DAS AFIRMAÇÕES SOBRE A RÉGUA  >>> PARTE PARA VOCÊ ESCREVER (T05) <<<
#
# Ideia: conferir os números não basta. O modelo pode citar um número que
# existe e, ainda assim, afirmar algo errado com ele (ex.: "a condição de
# perdas não foi atingida (valor 0)", quando estava cumprida). Aqui o Python
# compara o que o texto AFIRMA sobre as condições da régua e sobre a decisão
# (APROVAR/MANTER) com o que os fatos dizem.
# ---------------------------------------------------------------------------

# Radicais de palavras que indicam que o trecho está julgando uma condição
# ("cumprida", "atingida", "satisfeita"...).
VERBOS_JULGAMENTO = ("cumprid", "atingid", "satisfeit", "atendid", "respeitad")

# Palavras que ligam um trecho a uma condição da régua. A chave é a primeira
# palavra do nome da condição ("perdas de casos estáveis ✓" -> "perdas").
PALAVRAS_CONDICAO = {
    "perdas": ("perda",),
    "ganhos": ("ganho",),
    "total": ("total",),
    "subida": ("alvo", "subida"),
}

# Palavras de exceção, como em "todas as condições cumpridas EXCETO a de
# ganhos" (14/12/2026, conserto do alarme falso da T07). "menos" só vale
# sozinho: "pelo menos" e "ao menos" não são exceção.
EXCECAO = re.compile(
    r"\bexceto\b|\bsalvo\b|\bcom exceção\b|\bà exceção\b|(?<!pelo )(?<!ao )\bmenos\b")


def frases_do_texto(texto):
    """Divide o texto em trechos curtos (uma afirmação por trecho).

    Divide por linha; ignora títulos (linhas que começam com #); tira
    marcadores de lista; e, dentro da linha, corta em ".", "!" ou "?" (menos
    entre dois algarismos, para não partir "7.08"), em ";" e nos conectivos
    ", mas ", ", pois ", " porque " e ", enquanto ". Devolve strings sem
    espaços nas pontas e sem vazios.
    """
    trechos = []
    for linha in texto.splitlines():
        linha = linha.strip()
        if linha.startswith("#"):          # título: não é afirmação
            continue
        # Tira o marcador de lista ("- " ou "* ") do começo.
        linha = re.sub(r"^[-*]\s+", "", linha)
        # Troca cada separador por um marcador único e depois corta nele.
        # (?<!\d)[.!?]|[.!?](?!\d): ponto que NÃO está entre dois algarismos.
        linha = re.sub(r"(?<!\d)[.!?]|[.!?](?!\d)", "|", linha)
        linha = linha.replace(";", "|")
        for conectivo in (", mas ", ", pois ", " porque ", ", enquanto "):
            linha = linha.replace(conectivo, "|")
        for parte in linha.split("|"):
            parte = parte.strip()
            if parte:
                trechos.append(parte)
    return trechos


def condicao_citada(trecho, condicoes):
    """Devolve a condição (dicionário) que o trecho cita, ou None se nenhuma
    ou mais de uma condição aparecer (nesse caso não dá para saber qual)."""
    t = trecho.lower()
    citadas = []
    for c in condicoes:
        chave = c["nome"].split()[0]                    # "perdas", "ganhos"...
        palavras = PALAVRAS_CONDICAO.get(chave, ())
        if any(p in t for p in palavras):
            citadas.append(c)
    return citadas[0] if len(citadas) == 1 else None


def situacao_das_condicoes(condicoes):
    """Texto curto com as condições cumpridas e as não cumpridas, usado como
    "fato" quando uma frase com exceção erra ("cumpridas: ...; não cumpridas: ...")."""
    sim = [c["nome"] for c in condicoes if c["cumprida"]]
    nao = [c["nome"] for c in condicoes if not c["cumprida"]]
    return (f"cumpridas: {', '.join(sim) or 'nenhuma'}; "
            f"não cumpridas: {', '.join(nao) or 'nenhuma'}")


def tem_negacao(trecho):
    """True se o trecho nega algo: palavra inteira "não"/"nao" ou "descumprid"."""
    t = trecho.lower()
    return re.search(r"\b(não|nao)\b", t) is not None or "descumprid" in t


def afirmacoes_erradas_da_regua(texto, fatos):
    """Devolve as afirmações do texto que contradizem os fatos sobre a régua.

    Contrato: lista de dicionários {"trecho": <trecho como está no texto>,
    "fato": <o que os fatos dizem>}, na ordem do texto; lista vazia se nada
    contradiz os fatos. Um mesmo trecho entra no máximo uma vez.

    Roteiro: para cada trecho de frases_do_texto(texto), com t = trecho.lower():
      a. CONDIÇÃO. Se algum verbo de VERBOS_JULGAMENTO está em t e "ou não"
         NÃO está em t (frase neutra), então diz_cumprida = not tem_negacao(trecho).
         - Se "todas as condições" está em t, o valor real é
           all(c["cumprida"] for c in condicoes).
         - Senão, c = condicao_citada(trecho, condicoes); se c é None, pule;
           o valor real é c["cumprida"].
         Se diz_cumprida difere do real, acrescente o trecho com fato =
           "condição '<nome>': cumprida (valor V, limite L)" ou
           "condição '<nome>': não cumprida (valor V, limite L)"
         (para "todas as condições": "nem todas as condições foram cumpridas"
         ou "todas as condições foram cumpridas").
      b. DECISÃO. Se "APROVAR" está no trecho (maiúsculas) ou "aprovad" está
         em t, a frase diz "aprovada" quando não há negação (ou quando é
         "APROVAR"); se "MANTER" está no trecho (maiúsculas), a frase diz
         "não aprovada". Se o que a frase diz difere de
         fatos["comparacao"]["aprovada"], acrescente o trecho com fato =
           "decisão da régua: APROVAR <versão>" ou
           "decisão da régua: MANTER <base>".
      c. Um mesmo trecho entra no máximo uma vez.
    As condições estão em fatos["comparacao"]["condicoes"] (lista de
    {"nome", "valor", "limite", "cumprida"}).
    Conceitos: laço for, `in` com textos, any()/all(), dicionário, lista de
    dicionários.
    """
    # Escrita pela sessão a pedido do usuário (14/12/2026, T05).

    # --- Preparação: o que os fatos dizem ---------------------------------
    # Sem comparação (ex.: fatos incompletos), não há régua para conferir.
    comparacao = fatos.get("comparacao")
    if not comparacao:
        return []
    condicoes = comparacao["condicoes"]          # lista de dicionários
    aprovada = comparacao["aprovada"]             # True ou False
    # A frase certa sobre a decisão, pronta para ir no "fato" do erro.
    if aprovada:
        decisao_certa = f"decisão da régua: APROVAR {fatos['versao']['rotulo']}"
    else:
        decisao_certa = f"decisão da régua: MANTER {fatos['base']['rotulo']}"

    erradas = []
    for trecho in frases_do_texto(texto):
        t = trecho.lower()
        fato = None          # fica None enquanto o trecho não contradiz nada

        # --- a. O trecho julga uma condição? ------------------------------
        julga = any(v in t for v in VERBOS_JULGAMENTO)
        if julga and "ou não" not in t:
            diz_cumprida = not tem_negacao(trecho)
            excecao = EXCECAO.search(t)
            if "todas as condições" in t and excecao:
                # "Todas cumpridas, exceto X": a frase diz que X teve o
                # resultado oposto ao das outras. Lemos o julgamento só na
                # parte ANTES da exceção e a condição X só na parte DEPOIS.
                antes, depois = trecho[:excecao.start()], trecho[excecao.end():]
                diz_cumprida = not tem_negacao(antes)
                x = condicao_citada(depois, condicoes)
                if x is not None:      # sem saber qual é X, não acusamos
                    certo = all(c["cumprida"] == (diz_cumprida if c is not x else not diz_cumprida)
                                for c in condicoes)
                    if not certo:
                        fato = situacao_das_condicoes(condicoes)
            elif "todas as condições" in t:
                real = all(c["cumprida"] for c in condicoes)
                if diz_cumprida != real:
                    if real:
                        fato = "todas as condições foram cumpridas"
                    else:
                        fato = "nem todas as condições foram cumpridas"
            else:
                c = condicao_citada(trecho, condicoes)
                if c is not None and diz_cumprida != c["cumprida"]:
                    situacao = "cumprida" if c["cumprida"] else "não cumprida"
                    fato = (f"condição '{c['nome']}': {situacao} "
                            f"(valor {virgula(c['valor'])}, limite {virgula(c['limite'])})")

        # --- b. O trecho fala da decisão? ---------------------------------
        # Só se a parte "a" não achou erro (um trecho entra uma vez só).
        if fato is None:
            diz_aprovada = None                   # None = não fala da decisão
            if "APROVAR" in trecho or "aprovad" in t:
                diz_aprovada = "APROVAR" in trecho or not tem_negacao(trecho)
            if "MANTER" in trecho:
                diz_aprovada = False
            if diz_aprovada is not None and diz_aprovada != aprovada:
                fato = decisao_certa

        # --- c. Guarda o trecho errado, com o que os fatos dizem ---------
        if fato is not None:
            erradas.append({"trecho": trecho, "fato": fato})
    return erradas


# ---------------------------------------------------------------------------
# VERIFICAÇÃO DAS AFIRMAÇÕES SOBRE OS CASOS
#
# Ideia: conferir os números não basta, e a régua também não é tudo. O modelo
# pode escrever "Todos os 15 casos permaneceram estáveis" com números que
# existem nos fatos (15 é o total), mas o número se refere ao grupo errado:
# eram 14 estáveis ✓ e 1 sensível (o C08). Aqui o Python liga cada número (ou
# código de caso, como C08) à palavra de situação mais próxima ("estáveis",
# "sensível", "ganhos"...) e compara com os fatos. É por palavras e só informa.
# ---------------------------------------------------------------------------

# Palavras de situação. É uma lista ORDENADA de (categoria, regex): as mais
# específicas vêm primeiro, porque depois de achar uma, o trecho casado é
# apagado (vira espaços) e a mais geral não casa de novo dentro dele. Ex.:
# "ganhos de casos estáveis" é "ganhos", e não "estáveis".
# Atenção: o \b (limite de palavra) só vale depois de LETRA. ✓ e ✗ não são
# caracteres de palavra, então "✓\b" falharia antes de um espaço.
PALAVRAS_SITUACAO = [
    ("ganhos", r"\bganhos?(?: de casos estáveis)?(?: ✓)?"),
    ("perdas", r"\bperdas?(?: de casos estáveis)?(?: ✓)?"),   # "perdidos" não é perda de caso
    ("não mudaram", r"\bnão mudaram\b|\bnão mudou\b|\binalterad\w*"),
    ("mudaram", r"\bmudaram\b|\bmudou\b"),                    # "mudança" não conta
    ("estável ✓", r"\bestáve(?:l|is)(?: ✓| corret\w*| cert\w*)"),
    ("estável ✗", r"\bestáve(?:l|is)(?: ✗| errad\w*)"),
    ("sensível", r"\bsensíve(?:l|is)\b"),
    ("estáveis", r"\bestáve(?:l|is)\b"),                      # sem qualificador
]

# Palavras que valem por um número: "nenhum caso" é 0; "todos os casos" é o
# total de casos (que a função recebe). Lista de (regex, valor).
QUANTIFICADORES = [
    (r"\bnenhuma?\b", 0),
    (r"\bnão houve\b", 0),
    (r"\btodos os (\d+ )?casos\b", "total"),
]

# Quantas palavras podem separar o item (número ou código) da palavra de situação.
DISTANCIA_MAXIMA = 5

# O que cada categoria diz sobre UM caso (para "O C08 é estável").
SITUACOES_DE_CASO = {
    "estável ✓": {"estável ✓"},
    "estável ✗": {"estável ✗"},
    "sensível": {"sensível"},
    "estáveis": {"estável ✓", "estável ✗"},
}


def pares_no_trecho(trecho, total):
    """Devolve a lista de pares (item, categoria) de um trecho, sem repetição.

    O item é um número, um código de caso ("C08") ou um quantificador
    ("nenhum", "todos os casos"); a categoria é a palavra de situação mais
    próxima, a no máximo DISTANCIA_MAXIMA palavras. Ordem: a do item no trecho.
    """
    # a. Tudo em minúsculas, para as regex não dependerem de maiúsculas.
    t = trecho.lower()

    # b. Acha as categorias, na ordem da lista, e apaga o trecho casado
    # (espaços do mesmo tamanho: as posições não mudam).
    categorias = []                       # (início, fim, categoria)
    apagado = t
    for categoria, regex in PALAVRAS_SITUACAO:
        for m in re.finditer(regex, apagado):
            categorias.append((m.start(), m.end(), categoria))
            apagado = apagado[:m.start()] + " " * (m.end() - m.start()) + apagado[m.end():]

    # c. Acha os itens no texto original (minúsculo, antes de apagar nada).
    itens = []                            # (início, fim, valor)
    for regex, valor in QUANTIFICADORES:
        for m in re.finditer(regex, t):
            itens.append((m.start(), m.end(), total if valor == "total" else valor))
    for m in re.finditer(r"\bc\d{2}\b", t):
        itens.append((m.start(), m.end(), m.group().upper()))
    # Número inteiro que NÃO faz parte de palavra (v15, c08), de fração (44/45)
    # nem de decimal (7,08 e 7.08).
    for m in re.finditer(r"(?<![\w/])(?<!\d[,.])\d+(?![\w/])(?![,.]\d)", t):
        itens.append((m.start(), m.end(), int(m.group())))
    itens.sort()

    # d. Para cada item, a categoria mais próxima (contando palavras entre eles).
    pares = []
    for inicio, fim, valor in itens:
        melhor = None                     # (distância, 0 se vem depois / 1 se antes, categoria)
        for c_ini, c_fim, categoria in categorias:
            if c_ini >= fim:              # a categoria vem depois do item
                candidato = (len(re.findall(r"\w+", t[fim:c_ini])), 0, categoria)
            elif c_fim <= inicio:         # a categoria vem antes do item
                candidato = (len(re.findall(r"\w+", t[c_fim:inicio])), 1, categoria)
            else:                         # sobrepostos: distância zero
                candidato = (0, 0, categoria)
            if melhor is None or candidato[:2] < melhor[:2]:
                melhor = candidato
        if melhor is not None and melhor[0] <= DISTANCIA_MAXIMA:
            par = (valor, melhor[2])
            if par not in pares:
                pares.append(par)
    return pares


def contagens_por_situacao(fatos):
    """Para cada categoria, o conjunto de valores que os fatos aceitam."""
    comparacao = fatos["comparacao"]
    casos = comparacao["casos"]

    def quantos(chave, situacao):
        return sum(1 for c in casos if c[chave] == situacao)

    ok_nova, err_nova = quantos("situacao_nova", "estável ✓"), quantos("situacao_nova", "estável ✗")
    ok_base, err_base = quantos("situacao_base", "estável ✓"), quantos("situacao_base", "estável ✗")
    mudaram = sum(1 for c in casos if c["mudou"])
    return {
        "estável ✓": {ok_nova, ok_base},
        "estável ✗": {err_nova, err_base},
        "sensível": {quantos("situacao_nova", "sensível"), quantos("situacao_base", "sensível")},
        "estáveis": {ok_nova, ok_nova + err_nova, ok_base, ok_base + err_base},
        "mudaram": {mudaram},
        "não mudaram": {len(casos) - mudaram},
        "ganhos": {len(comparacao["ganhos"])},
        "perdas": {len(comparacao["perdas"])},
    }


def fato_da_contagem(categoria, fatos):
    """Texto curto com o valor real de uma categoria, para mostrar ao usuário."""
    comparacao = fatos["comparacao"]
    casos = comparacao["casos"]

    def quantos(chave, situacao):
        return sum(1 for c in casos if c[chave] == situacao)

    if categoria == "estáveis":
        return (f"estáveis: {quantos('situacao_nova', 'estável ✓')} estáveis ✓ e "
                f"{quantos('situacao_nova', 'estável ✗')} estáveis ✗ na versão; "
                f"{quantos('situacao_base', 'estável ✓')} estáveis ✓ e "
                f"{quantos('situacao_base', 'estável ✗')} estáveis ✗ na base")
    if categoria in ("estável ✓", "estável ✗", "sensível"):
        return (f"{categoria}: {quantos('situacao_nova', categoria)} na versão, "
                f"{quantos('situacao_base', categoria)} na base")
    if categoria in ("ganhos", "perdas"):
        lista = comparacao[categoria]
        texto = f"{categoria}: {len(lista)}"
        return texto + (f" ({', '.join(lista)})" if lista else "")
    mudaram = sum(1 for c in casos if c["mudou"])
    return f"{categoria}: {mudaram if categoria == 'mudaram' else len(casos) - mudaram}"


def fato_do_caso(codigo, fatos):
    """Texto curto com a situação real de um caso (ex.: 'C08: sensível na versão, ...')."""
    for c in fatos["comparacao"]["casos"]:
        if c["caso"] == codigo:
            return f"{codigo}: {c['situacao_nova']} na versão, {c['situacao_base']} na base"
    return f"{codigo}: não consta nos fatos"


def afirmacoes_erradas_sobre_casos(texto, fatos):
    """Devolve as afirmações do texto que contradizem os fatos sobre os casos.

    Contrato: lista de dicionários {"trecho": <trecho como está no texto>,
    "fato": <o que os fatos dizem>}, na ordem do texto; lista vazia se nada
    contradiz os fatos ou se `fatos` não tem "comparacao". Um mesmo trecho
    entra no máximo uma vez.

    Roteiro:
      a. Prepare: comparacao = fatos.get("comparacao") (sem ela, devolva []);
         contagens = contagens_por_situacao(fatos); total = len(comparacao["casos"]);
         um dicionário `situacoes` de código -> conjunto {situacao_nova, situacao_base}.
      b. Para cada trecho de frases_do_texto(texto) e cada (item, categoria) de
         pares_no_trecho(trecho, total):
         - se item é número (isinstance(item, int)) e não está em
           contagens[categoria]: o fato é fato_da_contagem(categoria, fatos);
         - se item é código de caso: pule se o código não está em `situacoes`,
           se tem_negacao(trecho) ou se a categoria não está em SITUACOES_DE_CASO;
           senão, se nenhuma situação real do caso está em
           SITUACOES_DE_CASO[categoria] (interseção de conjuntos vazia), o fato
           é fato_do_caso(item, fatos).
      c. No primeiro erro do trecho, acrescente {"trecho", "fato"} e passe ao
         trecho seguinte.
    Conceitos: laço for dentro de laço, isinstance(), conjunto (set) e
    interseção (&), dicionário por compreensão, break.
    """
    # Escrita pela sessão a pedido do usuário (23/12/2026, T03).

    # --- a. Preparação: o que os fatos dizem -------------------------------
    # Sem comparação (ex.: fatos incompletos), não há casos para conferir.
    comparacao = fatos.get("comparacao")
    if not comparacao:
        return []
    contagens = contagens_por_situacao(fatos)     # categoria -> valores aceitos
    total = len(comparacao["casos"])              # quanto vale "todos os casos"
    # Código do caso -> conjunto com a situação dele na versão e na base.
    situacoes = {c["caso"]: {c["situacao_nova"], c["situacao_base"]}
                 for c in comparacao["casos"]}

    erradas = []
    for trecho in frases_do_texto(texto):
        # --- b. Confere cada par (item, categoria) do trecho ---------------
        for item, categoria in pares_no_trecho(trecho, total):
            fato = None          # fica None enquanto o par não contradiz nada

            if isinstance(item, int):
                # Número: tem de ser um dos valores aceitos da categoria.
                if item not in contagens[categoria]:
                    fato = fato_da_contagem(categoria, fatos)
            elif (item in situacoes and categoria in SITUACOES_DE_CASO
                    and not tem_negacao(trecho)):
                # Código de caso: a situação dita e a real têm algo em comum?
                # Interseção vazia (conjunto vazio vale False) = contradição.
                if not (situacoes[item] & SITUACOES_DE_CASO[categoria]):
                    fato = fato_do_caso(item, fatos)

            # --- c. Guarda o primeiro erro e passa ao trecho seguinte -------
            if fato is not None:
                erradas.append({"trecho": trecho, "fato": fato})
                break
    return erradas


# ---------------------------------------------------------------------------
# Partes prontas (executor)
# ---------------------------------------------------------------------------
def _pct(acertos, total):
    """Percentual inteiro de acertos/total, como texto (ex.: '98%')."""
    return f"{round(100 * acertos / total)}%" if total else "0%"


def virgula(valor):
    """Formata um número com vírgula decimal (padrão do projeto), para o texto
    enviado ao modelo já sair como 7,08 em vez de 7.08. None vira 'não disponível'."""
    if valor is None:
        return "não disponível"
    return str(valor).replace(".", ",")


def _linhas_resumo(titulo, resumo):
    """Linhas de texto de uma execução (versão ou base)."""
    linhas = [
        f"{titulo}: {resumo['rotulo']} (execução de {resumo['data']})",
        f"  acertos: {resumo['acertos']}/{resumo['total']} ({resumo['percentual']}%)",
    ]
    por_acao = ", ".join(f"{a} {d['acertos']}/{d['total']}" for a, d in resumo["por_acao"].items())
    por_ordem = ", ".join(f"{o} {d['acertos']}/{d['total']}" for o, d in resumo["por_ordem"].items())
    por_tipo = ", ".join(f"{t} {n}" for t, n in resumo["erros_por_tipo"].items())
    linhas.append(f"  por ação: {por_acao}")
    linhas.append(f"  por ordem dos exemplos: {por_ordem}")
    linhas.append(f"  erros por tipo: {por_tipo}")
    if resumo["erros"]:
        linhas.append("  erros:")
        for e in resumo["erros"]:
            linhas.append(f"    - {e['caso']}, ordem {e['ordem']}, tipo {e['tipo_erro']}: {e['observacao']}")
    else:
        linhas.append("  erros: nenhum")
    linhas.append(
        f"  tempo médio: {virgula(resumo['tempo_medio_s'])} s; sem a 1ª resposta: "
        f"{virgula(resumo['tempo_medio_sem_primeira_s'])} s; máximo: {virgula(resumo['tempo_max_s'])} s; "
        f"tokens médios por mensagem: {virgula(resumo['tokens_medios'])}")
    return linhas


def situacao_dos_casos(casos, chave):
    """Resume quantos casos estão em cada situação (estável ✓, estável ✗,
    sensível) e lista os sensíveis. 'chave' é "situacao_nova" ou "situacao_base"."""
    # Dicionário de contagem: cada situação começa em zero, para aparecer sempre.
    contagem = {"estável ✓": 0, "estável ✗": 0, "sensível": 0}
    sensiveis = []
    for c in casos:
        situacao = c[chave]
        contagem[situacao] += 1  # soma 1 na situação deste caso
        if situacao == "sensível":
            sensiveis.append(c["caso"])
    texto = (f"estável ✓ {contagem['estável ✓']}, estável ✗ {contagem['estável ✗']}, "
             f"sensível {contagem['sensível']}")
    if sensiveis:
        # sorted() devolve a lista em ordem alfabética, sem alterar a original
        texto += f" ({', '.join(sorted(sensiveis))})"
    return texto


def fatos_em_texto(fatos):
    """Transforma o dicionário de fatos num texto em português, compacto e
    determinístico (mesma entrada, mesmo texto). Nunca devolve o JSON inteiro:
    o contexto do modelo é pequeno."""
    versao, base, comp = fatos["versao"], fatos["base"], fatos["comparacao"]
    linhas = []
    if fatos["versao_eh_calibracao"]:
        linhas.append("Tipo: lote de calibração (repetição para medir ruído), não é uma versão nova do agente.")
    else:
        linhas.append("Tipo: versão candidata do agente.")
    linhas += _linhas_resumo("Versão", versao)
    linhas += _linhas_resumo("Base de comparação", base)

    linhas.append(f"Régua usada: {comp['regua']}")
    if comp["alvo"] is not None:
        linhas.append(f"  caso-alvo: {comp['alvo']}; subida do alvo: {virgula(comp['subida_alvo'])} ordens")
    for c in comp["condicoes"]:
        situacao = "cumprida" if c["cumprida"] else "não cumprida"
        linhas.append(f"  condição '{c['nome']}': valor {virgula(c['valor'])}, limite {virgula(c['limite'])}, {situacao}")
    if comp["aprovada"]:
        linhas.append(f"Decisão da régua: APROVAR {versao['rotulo']}")
    else:
        linhas.append(f"Decisão da régua: MANTER {base['rotulo']}")
    linhas.append(f"Total de acertos: versão {comp['total_nova']}, base {comp['total_base']}, máximo {comp['maximo']}")
    linhas.append(f"Ganhos de casos estáveis: {', '.join(comp['ganhos']) or 'nenhum'}")
    linhas.append(f"Perdas de casos estáveis: {', '.join(comp['perdas']) or 'nenhuma'}")

    mudaram = [c for c in comp["casos"] if c["mudou"]]
    if mudaram:
        linhas.append("Casos que mudaram (base -> versão):")
        for c in mudaram:
            linhas.append(f"  - {c['caso']}: {c['base']}/3 ({c['situacao_base']}) -> "
                          f"{c['nova']}/3 ({c['situacao_nova']})")
    else:
        linhas.append("Casos que mudaram (base -> versão): nenhum")
    linhas.append(f"Casos que não mudaram: {len(comp['casos']) - len(mudaram)}")
    linhas.append(f"Situação dos casos na versão: {situacao_dos_casos(comp['casos'], 'situacao_nova')}")
    linhas.append(f"Situação dos casos na base: {situacao_dos_casos(comp['casos'], 'situacao_base')}")

    linhas.append("Travas em Python acionadas:")
    for nome in ("versao", "base"):
        rotulo = fatos[nome]["rotulo"]
        travas = fatos["travas"].get(nome)
        if not travas:
            linhas.append(f"  {rotulo}: brutos indisponíveis")
            continue
        partes = ", ".join(f"{k} {v}" for k, v in travas["contagem"].items())
        linhas.append(f"  {rotulo}: {partes}")
    return "\n".join(linhas)


def numeros_permitidos(fatos):
    """Todos os números que o modelo recebeu: os do JSON dos fatos e os do
    texto. Permitido = tudo o que o modelo recebeu. Devolve floats, sem
    repetição e ordenados."""
    juntos = json.dumps(fatos, ensure_ascii=False) + "\n" + fatos_em_texto(fatos)
    # Apaga palavras com letra, para que C12 ou v15 não liberem 12 ou 15.
    limpo = re.sub(r"\b\w*[^\W\d_]\w*\b", " ", juntos)
    achados = re.findall(r"\d+(?:[.,]\d+)?", limpo)
    return sorted({float(n.replace(",", ".")) for n in achados})


def chamar_modelo(mensagens):
    """Chama o modelo local (temperatura 0) e devolve texto e tokens."""
    resposta = ollama.chat(model=MODELO, messages=mensagens, options={"temperature": 0})
    return {
        "texto": resposta.message.content,
        "tokens_entrada": resposta.prompt_eval_count,
        "tokens_saida": resposta.eval_count,
    }


def rebaixar_titulos(texto):
    """Desce os títulos Markdown do texto do modelo para o nível ### (no
    máximo ######), para não competirem com os títulos ## do arquivo.

    Analogia: é como recuar o texto de um tópico num sumário, para que ele
    fique "dentro" do capítulo e não no mesmo nível dele. Linhas dentro de um
    bloco de código (entre linhas que começam com três crases) não são tocadas.
    """
    linhas = []
    em_codigo = False  # True enquanto estivermos dentro de um bloco de código
    for linha in texto.split("\n"):
        if linha.startswith("```"):
            em_codigo = not em_codigo  # cada cerca abre ou fecha o bloco
        elif not em_codigo:
            achou = re.match(r"^(#{1,6})\s", linha)
            if achou:
                nivel = len(achou.group(1))
                # níveis 1 e 2 viram 3; 3 a 5 descem um; 6 fica 6
                novo = 3 if nivel <= 2 else min(nivel + 1, 6)
                linha = "#" * novo + linha[nivel:]
        linhas.append(linha)
    return "\n".join(linhas)


def redigir(fatos, chamar=None):
    """Pede ao modelo a análise dos fatos. `chamar` permite trocar a chamada
    (testes). Devolve texto, tokens, tempo e modelo."""
    if not PROMPT_ANALISTA:
        raise RuntimeError("PROMPT_ANALISTA ainda não foi escrito (tarefa T06).")
    mensagens = [
        {"role": "system", "content": PROMPT_ANALISTA},
        {"role": "user", "content": "Fatos da execução:\n" + fatos_em_texto(fatos)},
    ]
    if chamar is None:
        chamar = chamar_modelo  # buscado agora, para os testes poderem trocá-lo
    inicio = time.perf_counter()
    saida = chamar(mensagens)
    tempo_s = time.perf_counter() - inicio
    return {
        "texto": rebaixar_titulos(saida["texto"].strip()),
        "tokens_entrada": saida["tokens_entrada"],
        "tokens_saida": saida["tokens_saida"],
        "tempo_s": round(tempo_s, 2),
        "modelo": MODELO,
    }
