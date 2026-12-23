# Testes de analisar.py, SEM modelo e SEM Ollama.
# Execução:  .venv\Scripts\python testar_analisar.py

import contextlib
import glob
import io
import os
import sys
import time
import tempfile

import ambiente
import analisar
import fatos as modulo_fatos
import redator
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


def codigo_de_saida(argv):
    """Roda escolher_opcoes silenciando o stderr do argparse; devolve o código."""
    try:
        with contextlib.redirect_stderr(io.StringIO()):
            analisar.escolher_opcoes(argv)
    except SystemExit as saida:
        return saida.code
    return None


def ler(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        return arquivo.read()


mtime_antes = os.path.getmtime(ARQUIVO_CSV)
existia_pasta_real = os.path.isdir(analisar.PASTA_ANALISES)
arquivos_reais_antes = set(glob.glob(os.path.join(analisar.PASTA_ANALISES, "*")))
chat_original = redator.ollama.chat
pasta_original = analisar.PASTA_ANALISES
conferir_original = ambiente.conferir_ollama
versao_original = ambiente.versao_ollama
chamar_original = redator.chamar_modelo
redator.ollama.chat = modelo_proibido
try:
    with tempfile.TemporaryDirectory() as pasta_temp:
        analisar.PASTA_ANALISES = pasta_temp
        fatos = modulo_fatos.montar_fatos("v15-repeticao", "v15")

        def t_opcoes():
            op = analisar.escolher_opcoes(["--versao", "v15-repeticao"])
            conferir("opções: --base padrão é a base oficial", op.base == modulo_fatos.BASE_OFICIAL)
            conferir("opções: --sem-modelo desligado por padrão", op.sem_modelo is False)
            conferir("opções: --alvo lido", analisar.escolher_opcoes(["--versao", "v16", "--alvo", "C08"]).alvo == "C08")
            conferir("opções: --neutra com --alvo recusa (2)",
                     codigo_de_saida(["--versao", "v16", "--neutra", "--alvo", "C08"]) == 2)
            conferir("opções: versão oculta recusa (2)", codigo_de_saida(["--versao", "v15-oculto"]) == 2)
            conferir("opções: base oculta recusa (2)",
                     codigo_de_saida(["--versao", "v16", "--base", "v15-oculto"]) == 2)
            conferir("opções: sem --versao recusa (2)", codigo_de_saida([]) == 2)
            erro = io.StringIO()
            with contextlib.redirect_stderr(erro):
                try:
                    analisar.escolher_opcoes(["--versao", "v15-oculto"])
                except SystemExit:
                    pass
            conferir("opções: mensagem cita 'oculto'", "oculto" in erro.getvalue())
        bloco("opções", t_opcoes)

        def t_sem_modelo():
            antes = set(os.listdir(pasta_temp))
            saida = io.StringIO()
            with contextlib.redirect_stdout(saida):
                analisar.main(["--versao", "v15-repeticao", "--base", "v15", "--sem-modelo"])
            novos = set(os.listdir(pasta_temp)) - antes
            conferir("--sem-modelo grava 1 arquivo", len(novos) == 1, str(novos))
            if len(novos) == 1:
                nome = novos.pop()
                texto = ler(os.path.join(pasta_temp, nome))
                conferir("nome do arquivo segue o padrão",
                         nome.startswith("analise_v15-repeticao_vs_v15_") and nome.endswith(".md"))
                conferir("seção de fatos", "## Fatos (calculados pelo Python)" in texto)
                conferir("seção 'Como foi gerada'", "## Como foi gerada" in texto)
                conferir("traz 44/45", "44/45" in texto)
                conferir("traz a decisão MANTER v15", "MANTER v15" in texto)
                conferir("traz o aviso de --sem-modelo", "sem texto do modelo" in texto)
                conferir("sem seção de verificação", "## Verificação dos números" not in texto)
                conferir("título com data DD/MM/AAAA", texto.startswith("# Análise de v15-repeticao contra v15 — ")
                         and len(texto.split("\n")[0].split("— ")[1]) == 10)
            conferir("main imprime o caminho", "Análise gravada em" in saida.getvalue())
        bloco("sem modelo", t_sem_modelo)

        def t_modelo_falso():
            ambiente.conferir_ollama = lambda: None
            ambiente.versao_ollama = lambda: "0.40.4"
            time.sleep(1.1)  # o nome do arquivo usa segundos: evita sobrescrever o anterior
            redator.chamar_modelo = lambda mensagens: {
                "texto": "A versão acertou 43/45, contra 44/45 da base.",
                "tokens_entrada": 1000, "tokens_saida": 50}
            antes = set(os.listdir(pasta_temp))
            with contextlib.redirect_stdout(io.StringIO()) as saida:
                analisar.main(["--versao", "v15-repeticao", "--base", "v15"])
            novos = set(os.listdir(pasta_temp)) - antes
            conferir("com redator falso grava 1 arquivo", len(novos) == 1)
            texto = ler(os.path.join(pasta_temp, novos.pop()))
            conferir("traz o texto do modelo falso", "acertou 43/45" in texto)
            secao = texto.split("## Verificação dos números")[1].split("## Como foi gerada")[0] \
                if "## Verificação dos números" in texto else ""
            conferir("verificação lista 43", "43" in secao)
            conferir("verificação não lista 44 nem 45", "44" not in secao and "45" not in secao, secao)
            conferir("'Como foi gerada' traz o modelo e o Ollama", "0.40.4" in texto and "1000" in texto)
            conferir("main imprime os números sem lastro", "43" in saida.getvalue())
        bloco("modelo falso", t_modelo_falso)

        def t_titulos_rebaixados():
            ambiente.conferir_ollama = lambda: None
            ambiente.versao_ollama = lambda: "0.40.4"
            time.sleep(1.1)  # nome do arquivo usa segundos
            redator.chamar_modelo = lambda mensagens: {
                "texto": "## Resumo\nAcertou 44/45.\n## O que mudou\nNada.",
                "tokens_entrada": 10, "tokens_saida": 5}
            antes = set(os.listdir(pasta_temp))
            with contextlib.redirect_stdout(io.StringIO()):
                analisar.main(["--versao", "v15-repeticao", "--base", "v15"])
            novos = set(os.listdir(pasta_temp)) - antes
            conferir("títulos: grava 1 arquivo", len(novos) == 1)
            texto = ler(os.path.join(pasta_temp, novos.pop()))
            conferir("títulos: arquivo tem ### Resumo", "### Resumo" in texto)
            trecho = texto.split("## Análise (redigida pelo modelo)")[1].split("## Verificação dos números")[0]
            ruins = [l for l in trecho.split("\n") if l.startswith("## ") or l.startswith("# ")]
            conferir("títulos: nenhuma linha # ou ## no trecho do modelo", ruins == [], str(ruins))
        bloco("titulos rebaixados", t_titulos_rebaixados)

        def t_sem_lastro_vazio():
            md = analisar.montar_markdown(
                fatos, {"texto": "Acertou 44/45.", "tokens_entrada": 1, "tokens_saida": 2,
                        "tempo_s": 1.5, "modelo": "m"}, [], "0.40.4")
            conferir("sem lastro vazio: frase de sucesso", "Todos os 2 números citados existem nos fatos." in md)
        bloco("sem lastro vazio", t_sem_lastro_vazio)

        def t_regua():
            ambiente.conferir_ollama = lambda: None
            ambiente.versao_ollama = lambda: "0.40.4"
            casos = [("A condição de perdas não foi atingida. A régua decidiu MANTER v15.", True),
                     ("A régua decidiu MANTER v15.", False)]
            for frase, errada in casos:
                time.sleep(1.1)  # o nome do arquivo usa segundos
                redator.chamar_modelo = lambda mensagens, f=frase: {
                    "texto": f, "tokens_entrada": 10, "tokens_saida": 5}
                antes = set(os.listdir(pasta_temp))
                with contextlib.redirect_stdout(io.StringIO()) as saida:
                    analisar.main(["--versao", "v15-repeticao", "--base", "v15"])
                novos = set(os.listdir(pasta_temp)) - antes
                texto = ler(os.path.join(pasta_temp, novos.pop()))
                titulo = "## Verificação das afirmações sobre a régua"
                conferir("régua: seção presente", titulo in texto)
                secao = texto.split(titulo)[1].split("## Como foi gerada")[0] if titulo in texto else ""
                if errada:
                    conferir("régua: lista 1 item com 'perdas' e 'cumprida'",
                             secao.count("\n- ") == 1 and "perdas" in secao and "cumprida" in secao, secao)
                    conferir("régua: main imprime 'contradizem os fatos: 1'",
                             "contradizem os fatos: 1" in saida.getvalue(), saida.getvalue())
                else:
                    conferir("régua: diz que nenhuma contradiz",
                             "Nenhuma afirmação sobre a régua contradiz os fatos." in secao, secao)
                    conferir("régua: main imprime 'nenhuma contradiz'",
                             "nenhuma contradiz os fatos" in saida.getvalue(), saida.getvalue())
            # --sem-modelo: sem a seção
            time.sleep(1.1)
            antes = set(os.listdir(pasta_temp))
            with contextlib.redirect_stdout(io.StringIO()):
                analisar.main(["--versao", "v15-repeticao", "--base", "v15", "--sem-modelo"])
            novos = set(os.listdir(pasta_temp)) - antes
            conferir("régua: --sem-modelo sem a seção nova",
                     "Verificação das afirmações sobre a régua" not in ler(os.path.join(pasta_temp, novos.pop())))
            # chamada antiga com 4 argumentos posicionais
            md = analisar.montar_markdown(
                fatos, {"texto": "Acertou 44/45.", "tokens_entrada": 1, "tokens_saida": 2,
                        "tempo_s": 1.5, "modelo": "m"}, [], "0.40.4")
            conferir("régua: 4 argumentos posicionais sem a seção nova",
                     "Verificação das afirmações sobre a régua" not in md
                     and "## Verificação dos números" in md)
        bloco("regua", t_regua)

        def t_casos():
            ambiente.conferir_ollama = lambda: None
            ambiente.versao_ollama = lambda: "0.40.4"
            titulo = "## Verificação das afirmações sobre os casos"

            def rodar(frase, extras=()):
                time.sleep(1.1)  # o nome do arquivo usa segundos
                redator.chamar_modelo = lambda mensagens: {
                    "texto": frase, "tokens_entrada": 10, "tokens_saida": 5}
                antes = set(os.listdir(pasta_temp))
                with contextlib.redirect_stdout(io.StringIO()) as saida:
                    analisar.main(["--versao", "v15-repeticao", "--base", "v15", *extras])
                novos = set(os.listdir(pasta_temp)) - antes
                texto = ler(os.path.join(pasta_temp, novos.pop()))
                secao = texto.split(titulo)[1].split("## Como foi gerada")[0] if titulo in texto else ""
                return texto, secao, saida.getvalue()

            texto, secao, saida = rodar(
                "Todos os 15 casos permaneceram estáveis. A régua decidiu MANTER v15.")
            conferir("casos: seção presente", titulo in texto)
            conferir("casos: lista 1 item com 'estáveis' e '14'",
                     secao.count("\n- ") == 1 and "estáveis" in secao and "14" in secao, secao)
            conferir("casos: seção vem depois da régua e antes de 'Como foi gerada'",
                     texto.find("## Verificação das afirmações sobre a régua") < texto.find(titulo)
                     < texto.find("## Como foi gerada"))
            conferir("casos: main imprime 'contradizem os fatos: 1'",
                     "sobre os casos que contradizem os fatos: 1" in saida, saida)

            texto, secao, saida = rodar("Há 14 casos estáveis e 1 sensível (C08).")
            conferir("casos: diz que nenhuma contradiz",
                     "Nenhuma afirmação sobre os casos contradiz os fatos." in secao, secao)
            conferir("casos: main imprime 'nenhuma contradiz'",
                     "Afirmações sobre os casos: nenhuma contradiz os fatos." in saida, saida)

            texto, _, _ = rodar("Não é usado.", ["--sem-modelo"])
            conferir("casos: --sem-modelo sem a seção nova", titulo not in texto)

            # chamada antiga com 5 argumentos posicionais
            md = analisar.montar_markdown(
                fatos, {"texto": "Acertou 44/45.", "tokens_entrada": 1, "tokens_saida": 2,
                        "tempo_s": 1.5, "modelo": "m"}, [], "0.40.4", [])
            conferir("casos: 5 argumentos posicionais sem a seção nova",
                     titulo not in md and "## Verificação das afirmações sobre a régua" in md)
        bloco("casos", t_casos)

        def t_determinismo():
            a, b = analisar.fatos_em_markdown(fatos), analisar.fatos_em_markdown(fatos)
            conferir("fatos_em_markdown determinístico", a == b)
            conferir("fatos_em_markdown sem 'oculto'", "oculto" not in a.lower())
            conferir("vírgula decimal nos tempos", "7,08" in a)
        bloco("determinismo", t_determinismo)

        def t_valor_erro():
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    analisar.main(["--versao", "v15-repeticao", "--alvo", "C99", "--sem-modelo"])
                conferir("alvo inexistente encerra com mensagem", False)
            except SystemExit as saida:
                conferir("alvo inexistente encerra com mensagem", isinstance(saida.code, str) and "C99" in saida.code)
        bloco("valor erro", t_valor_erro)

        def t_pasta():
            conferir("pasta temporária foi usada (PASTA_ANALISES trocada)", analisar.PASTA_ANALISES == pasta_temp)
        bloco("pasta", t_pasta)
finally:
    redator.ollama.chat = chat_original
    analisar.PASTA_ANALISES = pasta_original
    ambiente.conferir_ollama = conferir_original
    ambiente.versao_ollama = versao_original
    redator.chamar_modelo = chamar_original

conferir("CSV não foi modificado", os.path.getmtime(ARQUIVO_CSV) == mtime_antes)
conferir("pasta real de análises intacta",
         set(glob.glob(os.path.join(pasta_original, "*"))) == arquivos_reais_antes
         and os.path.isdir(pasta_original) == existia_pasta_real)

passou = sum(1 for _, ok in resultados if ok)
print(f"\n{passou}/{len(resultados)} verificações passaram")
sys.exit(0 if passou == len(resultados) else 1)
