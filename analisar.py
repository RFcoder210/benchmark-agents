# analisar.py - linha de comando do agente analista do eval.
#
# Uso:
#   .venv\Scripts\python analisar.py --versao v15-repeticao --base v15
#   .venv\Scripts\python analisar.py --versao v16 --neutra
#   .venv\Scripts\python analisar.py --versao v16 --alvo C08
#   .venv\Scripts\python analisar.py --versao v15-repeticao --sem-modelo   (sem Ollama)
#
# Analogia: é a mesa de redação. O Python (fatos.py) entrega a apuração pronta;
# o modelo local (redator.py) escreve o texto; este arquivo monta a página final
# (fatos + texto + conferência dos números) e a arquiva em resultados/analises/.
#
# Só lê o CSV de resultados e os brutos; NUNCA lê o conjunto oculto (os rótulos
# terminados em "-oculto" são recusados já na leitura das opções).
# As funções de montagem do Markdown são reaproveitadas pela página "Análise".

import argparse  # lê as opções da linha de comando
import os        # pastas e caminhos
import sys       # encerrar o programa e configurar a saída
from datetime import datetime  # data e hora de hoje

import ambiente  # confere o Ollama fixado; vem antes do redator (que importa o ollama)
import fatos as modulo_fatos
import redator

PASTA_ANALISES = os.path.join("resultados", "analises")


def _virgula(valor):
    """Número com vírgula decimal (7.08 -> '7,08'); None vira '—'."""
    if valor is None:
        return "—"
    return str(valor).replace(".", ",")


def _pct(acertos, total):
    return f"{round(100 * acertos / total)}%" if total else "0%"


def _tabela(cabecalho, linhas):
    """Tabela Markdown a partir de um cabeçalho e uma lista de linhas."""
    saida = ["| " + " | ".join(cabecalho) + " |",
             "|" + "|".join("---" for _ in cabecalho) + "|"]
    for linha in linhas:
        saida.append("| " + " | ".join(str(c).replace("|", "/") for c in linha) + " |")
    return saida


def _rotulo_conferido(texto):
    """Tipo do argparse: recusa rótulos do conjunto oculto."""
    if modulo_fatos.eh_oculto(texto):
        raise argparse.ArgumentTypeError(
            f"o rótulo {texto!r} é do conjunto oculto e não pode ser analisado")
    return texto


def escolher_opcoes(argv=None):
    """Lê as opções da linha de comando. Devolve o objeto com versao, base,
    neutra, alvo e sem_modelo. Encerra com código 2 (argparse) se algo estiver
    errado. argv=None significa usar sys.argv[1:]."""
    parser = argparse.ArgumentParser(
        description="Analisa uma execução do benchmark contra a base e grava um "
                    "Markdown em resultados/analises/.")
    parser.add_argument("--versao", required=True, type=_rotulo_conferido,
                        help="rótulo da execução a analisar (ex.: v15-repeticao)")
    parser.add_argument("--base", default=modulo_fatos.BASE_OFICIAL, type=_rotulo_conferido,
                        help=f"rótulo da base (padrão: {modulo_fatos.BASE_OFICIAL})")
    grupo = parser.add_mutually_exclusive_group()
    grupo.add_argument("--neutra", action="store_true",
                       help="usa a régua neutra (trava de segurança)")
    grupo.add_argument("--alvo", metavar="CASO",
                       help="usa a régua dirigida, mirando um caso (ex.: C08)")
    parser.add_argument("--sem-modelo", action="store_true",
                        help="grava só os fatos, sem chamar o Ollama")
    return parser.parse_args(argv)


def _bloco_resumo(fatos):
    """Resumo lado a lado: versão x base."""
    v, b = fatos["versao"], fatos["base"]
    linhas = []
    linhas.append(f"- Tipo: {'lote de calibração (repetição para medir ruído)' if fatos['versao_eh_calibracao'] else 'versão candidata do agente'}")
    linhas.append(f"- Execução de {v['rotulo']}: {v['data']}; execução de {b['rotulo']}: {b['data']}")
    linhas.append("")
    cab = ["Medida", v["rotulo"], b["rotulo"]]
    corpo = [["Acertos", f"{v['acertos']}/{v['total']} ({v['percentual']}%)",
              f"{b['acertos']}/{b['total']} ({b['percentual']}%)"]]
    for acao in modulo_fatos.ACOES:
        dv, db = v["por_acao"].get(acao), b["por_acao"].get(acao)
        corpo.append([f"Ação {acao}",
                      f"{dv['acertos']}/{dv['total']}" if dv else "—",
                      f"{db['acertos']}/{db['total']}" if db else "—"])
    for ordem in v["por_ordem"]:
        dv, db = v["por_ordem"][ordem], b["por_ordem"].get(ordem)
        corpo.append([f"Ordem {ordem}", f"{dv['acertos']}/{dv['total']}",
                      f"{db['acertos']}/{db['total']}" if db else "—"])
    for tipo in modulo_fatos.TIPOS_ERRO:
        corpo.append([f"Erros de {tipo}", v["erros_por_tipo"][tipo], b["erros_por_tipo"][tipo]])
    corpo.append(["Tempo médio (s)", _virgula(v["tempo_medio_s"]), _virgula(b["tempo_medio_s"])])
    corpo.append(["Tempo médio sem a 1ª resposta (s)", _virgula(v["tempo_medio_sem_primeira_s"]),
                  _virgula(b["tempo_medio_sem_primeira_s"])])
    corpo.append(["Tokens médios por mensagem", v["tokens_medios"], b["tokens_medios"]])
    return linhas + _tabela(cab, corpo)


def _bloco_regua(fatos):
    comp = fatos["comparacao"]
    linhas = [f"Régua usada: **{comp['regua']}**"]
    if comp["alvo"] is not None:
        linhas.append(f"Caso-alvo: {comp['alvo']} (subida: {comp['subida_alvo']} ordens)")
    linhas.append("")
    corpo = [[c["nome"], c["valor"], c["limite"], "sim" if c["cumprida"] else "não"]
             for c in comp["condicoes"]]
    linhas += _tabela(["Condição", "Valor", "Limite", "Cumprida"], corpo)
    linhas.append("")
    if comp["aprovada"]:
        linhas.append(f"**Decisão da régua: APROVAR {fatos['versao']['rotulo']}**")
    else:
        linhas.append(f"**Decisão da régua: MANTER {fatos['base']['rotulo']}**")
    linhas.append("")
    linhas.append(f"Total de acertos (casos x ordens): versão {comp['total_nova']}, "
                  f"base {comp['total_base']}, máximo {comp['maximo']}.")
    return linhas


def _bloco_mudancas(fatos):
    comp = fatos["comparacao"]
    mudaram = [c for c in comp["casos"] if c["mudou"]]
    if not mudaram:
        return [f"Nenhum caso mudou de situação ({len(comp['casos'])} casos comparados)."]
    corpo = [[c["caso"], f"{c['base']}/3 ({c['situacao_base']})",
              f"{c['nova']}/3 ({c['situacao_nova']})"] for c in mudaram]
    return _tabela(["Caso", "Base", "Versão"], corpo)


def _bloco_erros(fatos):
    erros = fatos["versao"]["erros"]
    if not erros:
        return ["Nenhum erro na versão."]
    corpo = [[e["caso"], e["ordem"], e["tipo_erro"], e["campos_errados"], e["observacao"]]
             for e in erros]
    return _tabela(["Caso", "Ordem", "Tipo", "Campos errados", "Observação"], corpo)


def _bloco_travas(fatos):
    nomes = ("versao", "base")
    if not any(fatos["travas"].get(n) for n in nomes):
        return ["Brutos indisponíveis: as travas acionadas não puderam ser contadas."]
    sinais = list(modulo_fatos.SINAIS_BRUTOS)
    cab = ["Trava"] + [fatos[n]["rotulo"] for n in nomes]
    corpo = []
    for sinal in sinais:
        linha = [sinal]
        for n in nomes:
            t = fatos["travas"].get(n)
            linha.append(t["contagem"].get(sinal, 0) if t else "brutos indisponíveis")
        corpo.append(linha)
    return _tabela(cab, corpo)


def fatos_em_markdown(fatos):
    """Seções determinísticas (sem modelo) com os fatos: mesma entrada, mesmo texto."""
    partes = ["### Resumo", ""] + _bloco_resumo(fatos)
    partes += ["", "### Régua de aprovação", ""] + _bloco_regua(fatos)
    partes += ["", "### Casos que mudaram", ""] + _bloco_mudancas(fatos)
    partes += ["", "### Erros da versão", ""] + _bloco_erros(fatos)
    partes += ["", "### Travas em Python acionadas", ""] + _bloco_travas(fatos)
    return "\n".join(partes)


def _comando_equivalente(fatos, sem_modelo):
    comp = fatos["comparacao"]
    cmd = f"analisar.py --versao {fatos['versao']['rotulo']} --base {fatos['base']['rotulo']}"
    if comp["regua"] == "neutra":
        cmd += " --neutra"
    elif comp["regua"] == "dirigida":
        cmd += f" --alvo {comp['alvo']}"
    if sem_modelo:
        cmd += " --sem-modelo"
    return cmd


def montar_markdown(fatos, redacao=None, sem_lastro=None, versao_ollama=None,
                    regua_errada=None, casos_errados=None):
    """Monta o documento final. redacao é o dicionário de redator.redigir()
    (ou None com --sem-modelo); sem_lastro é a lista de números sem lastro;
    regua_errada é a lista de afirmações sobre a régua que contradizem os fatos
    (None = não conferida, a seção não aparece); casos_errados é o mesmo para as
    afirmações sobre os casos."""
    hoje = datetime.now().strftime("%d/%m/%Y")
    versao, base = fatos["versao"]["rotulo"], fatos["base"]["rotulo"]
    linhas = [f"# Análise de {versao} contra {base} — {hoje}", "",
              "## Fatos (calculados pelo Python)", "", fatos_em_markdown(fatos), "",
              "## Análise (redigida pelo modelo)", ""]
    if redacao is None:
        linhas.append("Gerada com --sem-modelo: sem texto do modelo.")
    else:
        linhas.append(redacao["texto"])
        linhas += ["", "## Verificação dos números", ""]
        if sem_lastro:
            linhas.append("Números do texto que não existem nos fatos: "
                          + ", ".join(sem_lastro) + ".")
        else:
            n = len(redator.numeros_do_texto(redacao["texto"]))
            linhas.append(f"Todos os {n} números citados existem nos fatos.")
        if regua_errada is not None:
            linhas += ["", "## Verificação das afirmações sobre a régua", ""]
            if regua_errada:
                linhas.append("Afirmações que contradizem os fatos:")
                for item in regua_errada:
                    linhas.append(f'- "{item["trecho"]}" — fato: {item["fato"]}')
            else:
                linhas.append("Nenhuma afirmação sobre a régua contradiz os fatos.")
        # Terceira conferência: contagens por situação e casos citados pelo código.
        if casos_errados is not None:
            linhas += ["", "## Verificação das afirmações sobre os casos", ""]
            if casos_errados:
                linhas.append("Afirmações que contradizem os fatos:")
                for item in casos_errados:
                    linhas.append(f'- "{item["trecho"]}" — fato: {item["fato"]}')
            else:
                linhas.append("Nenhuma afirmação sobre os casos contradiz os fatos.")
    linhas += ["", "## Como foi gerada", ""]
    if redacao is None:
        linhas.append("- Modelo: nenhum (--sem-modelo)")
    else:
        linhas.append(f"- Modelo: {redacao['modelo']}")
        linhas.append(f"- Versão do Ollama: {versao_ollama or 'não informada'}")
        linhas.append(f"- Tokens: {redacao['tokens_entrada']} de entrada e "
                      f"{redacao['tokens_saida']} de saída")
        linhas.append(f"- Tempo da chamada: {_virgula(redacao['tempo_s'])} s")
    linhas.append(f"- Comando equivalente: `{_comando_equivalente(fatos, redacao is None)}`")
    return "\n".join(linhas) + "\n"


def gravar_analise(markdown, versao, base, pasta=None):
    """Grava o Markdown em UTF-8 e devolve o caminho do arquivo."""
    pasta = pasta or PASTA_ANALISES  # resolvido aqui para os testes poderem trocar a pasta
    os.makedirs(pasta, exist_ok=True)
    carimbo = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    caminho = os.path.join(pasta, f"analise_{versao}_vs_{base}_{carimbo}.md")
    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(markdown)
    return caminho


def main(argv=None):
    # As opções vêm ANTES de qualquer acesso ao Ollama.
    opcoes = escolher_opcoes(argv)
    try:
        fatos = modulo_fatos.montar_fatos(opcoes.versao, opcoes.base,
                                          neutra=opcoes.neutra, alvo=opcoes.alvo)
    except ValueError as erro:
        sys.exit(str(erro))

    redacao = sem_lastro = versao_ollama = regua_errada = casos_errados = None
    if not opcoes.sem_modelo:
        ambiente.conferir_ollama()
        versao_ollama = ambiente.versao_ollama()
        redacao = redator.redigir(fatos)
        sem_lastro = redator.numeros_sem_lastro(redacao["texto"], fatos)
        regua_errada = redator.afirmacoes_erradas_da_regua(redacao["texto"], fatos)
        casos_errados = redator.afirmacoes_erradas_sobre_casos(redacao["texto"], fatos)

    markdown = montar_markdown(fatos, redacao, sem_lastro, versao_ollama, regua_errada,
                               casos_errados)
    caminho = gravar_analise(markdown, opcoes.versao, opcoes.base)
    print(f"Análise gravada em {caminho}")
    if redacao is not None:
        if sem_lastro:
            print("Números sem lastro nos fatos: " + ", ".join(sem_lastro))
        else:
            print("Verificação dos números: todos existem nos fatos.")
        if regua_errada:
            print(f"Afirmações sobre a régua que contradizem os fatos: {len(regua_errada)}")
        else:
            print("Afirmações sobre a régua: nenhuma contradiz os fatos.")
        if casos_errados:
            print(f"Afirmações sobre os casos que contradizem os fatos: {len(casos_errados)}")
        else:
            print("Afirmações sobre os casos: nenhuma contradiz os fatos.")
    return caminho


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
