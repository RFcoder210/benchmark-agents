# T04 — (U) AGUARDA USUÁRIO: conferir as acusações nas 6 análises gravadas

**Fase:** 2 — Conferência nas análises gravadas
**Porte:** P
**Depende de:** T03
**Executor:** usuário (a sessão roda o comando, apresenta a tabela e registra o veredito; não decide pelo usuário)
**Revisão:** nenhuma

## Contexto mínimo
A função `redator.afirmacoes_erradas_sobre_casos()` (T03) passou nos testes com frases de exemplo. Falta saber como ela se sai em textos reais do modelo. Há 6 análises gravadas em `resultados/analises/` (06/12, quatro de 08/12 e 14/12/2026). O critério do objetivo pede que **cada acusação seja conferida pelo usuário** como verdadeira ou alarme falso, e que os alarmes falsos apontados por ele sejam consertados (na T05). As análises são registro histórico: só são lidas.

## Arquivos para ler
- `redator.py` — `afirmacoes_erradas_sobre_casos()` e `pares_no_trecho()`.
- `.plano/tarefas/T02-esqueleto-e-testes-conferencia-casos.md` — seção Resultado (prévia da implementação provisória nas 6 análises).
- As 6 análises `resultados/analises/analise_v15-repeticao_vs_v15_*.md` (só leitura).

## O que fazer
1. A sessão roda, sem modelo (Git Bash, na raiz do projeto):
   ```bash
   export PYTHONIOENCODING=utf-8
   .venv/Scripts/python - <<'EOF'
   import glob, re
   import fatos, redator
   f = fatos.montar_fatos("v15-repeticao", "v15")
   for caminho in sorted(glob.glob("resultados/analises/analise_v15-repeticao_vs_v15_*.md")):
       md = open(caminho, encoding="utf-8").read()
       trecho = md.split("## Análise (redigida pelo modelo)")[1]
       trecho = re.split(r"^## (?:Verificação dos números|Como foi gerada)", trecho, flags=re.M)[0]
       erradas = redator.afirmacoes_erradas_sobre_casos(trecho, f)
       print(caminho, "->", len(erradas))
       for item in erradas:
           print("   trecho:", item["trecho"])
           print("   fato:  ", item["fato"])
   EOF
   ```
2. A sessão apresenta ao usuário uma tabela: arquivo, trecho acusado, fato, e o que a sessão acha (verdadeira ou alarme falso, com o motivo em uma linha). Mostra também, para cada análise, as frases com número ou código de caso que **não** foram acusadas (saída de `pares_no_trecho()`), para o usuário poder apontar alguma frase falsa que passou. **AGUARDA USUÁRIO.**
3. O usuário dá o veredito de cada acusação: **verdadeira** ou **alarme falso**. Para cada alarme falso, decide como consertar: (a) a sessão ajusta as partes prontas (listas de palavras, quantificadores, distância) na T05; ou (b) é preciso mudar a lógica da função dele — nesse caso, ele diz se conserta ele mesmo ou pede à sessão. Frases falsas que passaram sem acusação são registradas como limite (não fazem parte do critério), a menos que o usuário peça o conserto.
4. Registrar no Resultado: a tabela com o veredito do usuário, a data e a decisão de conserto de cada alarme falso. Se houver alarme falso, também em `.plano/PENDENCIAS.md` (criar o arquivo com a tabela `data | tarefa | pendência | status`, se não existir), status ABERTA.

## Arquivos a criar ou alterar
- Esta tarefa (seção Resultado)
- `.plano/PENDENCIAS.md` (só se houver alarme falso)

## Critério de pronto (verificável)
- [ ] O Resultado tem uma linha por análise (6 linhas), com o número de acusações e, para cada acusação, trecho, fato e veredito do usuário (verdadeira / alarme falso), com a data.
- [ ] Para cada alarme falso, a decisão de conserto (a ou b) está registrada.
- [ ] `git status --short resultados/` vazio (nenhuma análise alterada ou criada).

## Não alterar
- `resultados/` inteiro; código e testes (`*.py`): esta tarefa só confere e registra.

## Cuidados
- O veredito é do usuário; a opinião da sessão vem separada e marcada como opinião.
- Não chamar o modelo; não abrir o conjunto oculto.
- O arquivo de 06/12 foi gerado com `--sem-modelo`: 0 acusações é o esperado (não há texto do modelo).

## Resultado
CONCLUIDA em 23/12/2026. Veredito do usuário em 23/12/2026: "As duas verdadeiras".

| Análise | Acusações | Trecho | Fato | Veredito do usuário |
|---|---|---|---|---|
| 2026-12-06_193459 | 0 | (sem texto do modelo) | - | - |
| 2026-12-08_174959 | 1 | Todos os 15 casos que foram testados permaneceram estáveis | 14 estáveis ✓ e 0 estáveis ✗ na versão e na base | verdadeira |
| 2026-12-08_180114 | 0 | - | - | - |
| 2026-12-08_182005 | 1 | Todos os casos permaneceram estáveis | 14 estáveis ✓ e 0 estáveis ✗ na versão e na base | verdadeira |
| 2026-12-08_183716 | 0 | - | - | - |
| 2026-12-14_124034 | 0 | - | - | - |

- Nenhum alarme falso; nenhum conserto pedido.
- As frases não acusadas com número ou caso foram listadas e lidas pela sessão, que não achou contagem ou situação falsa; o usuário não apontou nenhuma.
