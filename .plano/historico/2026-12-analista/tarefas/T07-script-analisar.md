# T07 — Script analisar.py que grava a análise em Markdown

**Fase:** 3 — Script (entrega 3)
**Porte:** M
**Depende de:** T06
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
`fatos.py` calcula os fatos e `redator.py` redige e verifica os números (ambos prontos e testados). Esta tarefa cria a linha de comando que junta tudo: `analisar.py --versao v15-repeticao --base v15` grava em `resultados/analises/` um Markdown com os fatos (tabelas geradas por Python), o texto do modelo, a verificação dos números e como a análise foi gerada. A opção `--sem-modelo` grava só os fatos (sem o Ollama), o que permite testar tudo sem o modelo. As funções de montagem do Markdown serão reaproveitadas pela página "Análise" (T08/T09).

## Arquivos para ler
- `fatos.py` (`montar_fatos`, `BASE_OFICIAL`, `eh_oculto`), `redator.py` (`redigir`, `numeros_do_texto`, `numeros_sem_lastro`, `chamar_modelo`)
- `ambiente.py` (`conferir_ollama`, `versao_ollama`)
- `benchmark.py`, funções `rotulo_invalido`, `escolher_execucao` e `conferir_rotulo` (padrão de `argparse` do projeto)
- `resultados/analise_v8_2026-10-18.md` (análise antiga feita à mão: referência de tom e de tabelas)

## O que fazer
0. Confirme antes que `testar_fatos.py` e `testar_redator.py` passam inteiros; se não, pare e registre pendência.
1. Crie `analisar.py` com cabeçalho comentado (uso, analogia, "só lê o CSV; nunca lê o conjunto oculto") e:
   - `PASTA_ANALISES = os.path.join("resultados", "analises")`.
   - `escolher_opcoes(argv=None)` com `argparse`: `--versao` (obrigatória), `--base` (padrão `fatos.BASE_OFICIAL`), grupo mutuamente exclusivo `--neutra` | `--alvo CASO`, `--sem-modelo`. Rótulo `-oculto` em `--versao` ou `--base` → `parser.error(...)` com a palavra "oculto" (código 2).
   - `fatos_em_markdown(fatos) -> str`: seções determinísticas em português: resumo lado a lado (versão × base: acertos e percentual, por ação, por ordem, erros por tipo, tempo médio, tempo sem a 1ª resposta, tokens médios); régua (nome, tabela das condições com valor, limite e cumprida, e a decisão "APROVAR X" / "MANTER Y"); casos que mudaram (tabela) ou "Nenhum caso mudou de situação"; erros da versão; travas acionadas (ou "brutos indisponíveis"). Números com vírgula decimal.
   - `montar_markdown(fatos, redacao=None, sem_lastro=None, versao_ollama=None) -> str`: título `# Análise de <versao> contra <base> — DD/MM/AAAA` (data de hoje do sistema); `## Fatos (calculados pelo Python)`; `## Análise (redigida pelo modelo)` com o texto, ou o aviso "Gerada com --sem-modelo: sem texto do modelo"; `## Verificação dos números` ("Todos os N números citados existem nos fatos." ou a lista dos sem lastro; ausente com `--sem-modelo`); `## Como foi gerada` (modelo, versão do Ollama, tokens de entrada e saída, tempo, comando equivalente).
   - `gravar_analise(markdown, versao, base, pasta=None) -> str`: `pasta = pasta or PASTA_ANALISES` **resolvido dentro da função** (os testes trocam `analisar.PASTA_ANALISES`); cria a pasta; nome `analise_<versao>_vs_<base>_<AAAA-MM-DD_HHMMSS>.md`; UTF-8; devolve o caminho.
   - `main(argv=None)`: opções → `fatos.montar_fatos(...)` (`ValueError` → `sys.exit(mensagem)`) → sem `--sem-modelo`: `ambiente.conferir_ollama()`, `redator.redigir(fatos)`, `redator.numeros_sem_lastro(...)` → `montar_markdown` → `gravar_analise` → imprime o caminho e o resultado da verificação. A leitura das opções vem **antes** de qualquer acesso ao Ollama.
   - Bloco `if __name__ == "__main__":` com `sys.stdout.reconfigure(encoding="utf-8")` e `main()`.
2. Crie `testar_analisar.py` (sem modelo): troque `ollama.chat` (pelo módulo `redator.ollama`) por função que falha, `analisar.PASTA_ANALISES` por uma pasta de `tempfile.TemporaryDirectory()` e, onde preciso, `ambiente.conferir_ollama` por uma função vazia e `redator.chamar_modelo` por um falso que devolve um texto com um número inventado (ex.: "acertou 43/45") e um real ("44/45"). Restaure tudo no `finally`. Verificações:
   - Opções: sem `--base` → `BASE_OFICIAL`; `--neutra` com `--alvo` → `SystemExit` 2; `--versao v15-oculto` e `--base v15-oculto` → `SystemExit` 2; sem `--versao` → `SystemExit` 2 (silencie o stderr do argparse).
   - `main(["--versao", "v15-repeticao", "--base", "v15", "--sem-modelo"])` grava 1 arquivo na pasta temporária, com as seções de fatos e "Como foi gerada", "44/45" e "MANTER v15", sem a seção de verificação, sem chamar o modelo.
   - Com o redator falso: o arquivo traz o texto falso, a seção de verificação lista `43` e não lista `44` nem `45`.
   - `fatos_em_markdown` é determinístico (duas chamadas iguais) e não contém "oculto".
   - `resultados/resultados.csv` com a mesma data de modificação; nada criado em `resultados/analises/` real.
   - Final `N/M verificações passaram` e `sys.exit(0 ou 1)`.
3. Gere uma análise de verdade **sem modelo** para conferir o arquivo: `.venv/Scripts/python analisar.py --versao v15-repeticao --base v15 --sem-modelo` (isso cria `resultados/analises/` com um arquivo; mantenha-o como exemplo e cite-o no Resultado).

## Arquivos a criar ou alterar
- `analisar.py` (novo)
- `testar_analisar.py` (novo)
- `resultados/analises/analise_v15-repeticao_vs_v15_<carimbo>.md` (novo, gerado pelo passo 3)

## Critério de pronto (verificável)
- [ ] `export PYTHONIOENCODING=utf-8; .venv/Scripts/python testar_analisar.py; echo "saida=$?"` → `N/N verificações passaram` e `saida=0`.
- [ ] `.venv/Scripts/python analisar.py --versao v15-oculto --sem-modelo; echo "saida=$?"` → mensagem com "oculto" e `saida=2`.
- [ ] O arquivo do passo 3 existe, tem as seções "Fatos" e "Como foi gerada" e os totais 44/45 e 44/45.
- [ ] Continuam passando `testar_fatos.py` e `testar_redator.py`; `git diff --stat resultados/resultados.csv` vazio.

## Não alterar
- `fatos.py`
- `redator.py`
- `testar_fatos.py`
- `testar_redator.py`
- `resultados/resultados.csv`
- `casos/casos_ocultos.json`

## Cuidados
- **Não rode `analisar.py` sem `--sem-modelo`** nesta tarefa (a primeira análise com o modelo é a T10, do usuário).
- Datas mostradas ao usuário em DD/MM/AAAA; no nome do arquivo, AAAA-MM-DD (ordena bem).
- Não use valor-padrão de parâmetro com a pasta (`pasta=PASTA_ANALISES`): o valor seria fixado na definição e o teste não conseguiria trocá-lo.
- Não cite nomes de arquivos ocultos em comandos do Bash. Não rode `benchmark.py`.

## Resultado
(preenchido pelo executor ao terminar)

CONCLUIDA (06/12/2026). Criados `analisar.py`, `testar_analisar.py` (32/32, saida=0) e o exemplo `resultados/analises/analise_v15-repeticao_vs_v15_2026-12-06_193459.md` (gerado com --sem-modelo; 44/45 e 44/45, MANTER v15).
- `--versao v15-oculto --sem-modelo` -> mensagem com "oculto", saida=2.
- testar_fatos 67/67 e testar_redator 34/34 seguem passando; `git diff --stat resultados/resultados.csv` vazio; Ollama nunca chamado.
- Obs.: o rotulo oculto e recusado por tipo do argparse (`ArgumentTypeError`), equivalente a `parser.error` (codigo 2). O nome do arquivo usa segundos; duas analises no mesmo segundo se sobrescrevem (o teste espera 1,1 s).
