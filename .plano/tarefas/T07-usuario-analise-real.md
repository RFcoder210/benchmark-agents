# T07 — (U) AGUARDA USUÁRIO: nova análise real v15-repeticao × v15 e avaliação

**Fase:** 3 — Análise real e documentação
**Porte:** P
**Depende de:** T06
**Executor:** usuário (com a sessão ao lado: a sessão roda os comandos que o usuário pedir e registra os resultados)
**Revisão:** nenhuma

## Contexto mínimo
Os quatro consertos estão prontos e testados sem modelo (T01 a T06). Falta ver o efeito com o modelo de verdade: gerar a análise de `v15-repeticao` contra `v15` com o `qwen3:4b-instruct` no Ollama 0.40.4 (custo zero, modelo local) e o usuário avaliá-la. A referência é a geração 4 de 08/12/2026 (`resultados/analises/analise_v15-repeticao_vs_v15_2026-12-08_183716.md`, nota 5, com a frase falsa sobre a condição de perdas). Temperatura 0: o mesmo prompt com os mesmos fatos dá o mesmo texto.

## Arquivos para ler
- `.plano/historico/2026-12-analista/tarefas/T10-usuario-analise-real.md` — seção Resultado (tabela das 4 gerações de 08/12/2026 e lições).
- `resultados/analises/analise_v15-repeticao_vs_v15_2026-12-08_183716.md` — a análise de referência.
- `redator.py` — `PROMPT_ANALISTA` e o histórico de mudanças comentado acima dele.

## O que fazer
1. **AGUARDA USUÁRIO:** o usuário liga o Ollama 0.40.4 (atalho "Benchmark de agentes" ou `.\iniciar_ollama.bat`) ou pede à sessão que o ligue. Conferir: `curl -s http://127.0.0.1:11500/api/version` mostra 0.40.4.
2. Conferir que nenhuma execução do benchmark está em andamento (nenhum processo `benchmark.py`; a página "Executar" sem barra de progresso ativa). Anotar a data de modificação de `resultados/resultados.csv`.
3. Geração 1 (só os consertos em Python, prompt igual ao de 08/12/2026): `.venv/Scripts/python analisar.py --versao v15-repeticao --base v15`. Registrar o arquivo gerado, os números sem lastro, as afirmações sobre a régua acusadas e os tokens de entrada.
4. Conferir os números com a régua oficial: `.venv/Scripts/python comparar_versoes.py v15 v15-repeticao` (44/45 nas duas, 0 ganhos, 0 perdas, MANTER v15, C08 sensível).
5. Conferir no arquivo gerado: títulos do modelo em `###`; decimais com vírgula; se o texto chama de estáveis só os casos estáveis (o C08 é sensível); se as frases sobre a régua batem com a seção de fatos.
6. **AGUARDA USUÁRIO:** o usuário lê e dá uma nota de 1 a 5, com comentário.
7. Opcional, só se o usuário decidir: uma mudança no `PROMPT_ANALISTA` por geração, medida da mesma forma (por exemplo, retirar a regra "Escreva decimais com vírgula", que ficou redundante desde a T02; ou pedir que o modelo não relate as condições, deixando-as só nos fatos). Cada mudança é anotada; se piorar, é desfeita. Se uma mudança ficar, registre-a no comentário de histórico acima do `PROMPT_ANALISTA` (data e motivo) e rode `testar_redator.py`.
8. Registrar no Resultado uma tabela no formato da T10 de 08/12/2026: geração, arquivo, prompt, números (citados / sem lastro), afirmações da régua acusadas, avaliação e nota.

## Arquivos a criar ou alterar
- `resultados/analises/analise_v15-repeticao_vs_v15_<carimbo>.md` (um por geração; versionados)
- `redator.py` (só se o usuário aprovar uma mudança no prompt, passo 7)

## Critério de pronto (verificável)
- [ ] Pelo menos um arquivo novo `resultados/analises/analise_v15-repeticao_vs_v15_2026-12-*.md` gerado com o modelo, com as seções "## Verificação dos números" e "## Verificação das afirmações sobre a régua" e "Versão do Ollama: 0.40.4".
- [ ] Os números da seção de fatos conferem com a saída de `comparar_versoes.py v15 v15-repeticao` (registrado no Resultado).
- [ ] Nota do usuário (1 a 5) e comentário registrados no Resultado.
- [ ] `resultados/resultados.csv` com a mesma data de modificação do passo 2 (`git diff --stat resultados/resultados.csv` vazio).
- [ ] Se o prompt mudou: `testar_redator.py` passando e o histórico comentado atualizado.

## Não alterar
- `resultados/resultados.csv`, brutos, análises antigas em `resultados/analises/`.
- `fatos.py`, `testar_*.py`.
- `agente.py` (o agente de gastos não muda neste objetivo).

## Cuidados
- Nunca gerar análise com uma execução do benchmark em andamento.
- Só o Ollama 0.40.4 (porta 11500); se a versão for outra, `analisar.py` para com aviso: não contornar.
- Não analisar rótulos `-oculto` nem abrir o conjunto oculto.
- Nada é assumido pelo usuário: ligar o Ollama, a nota e qualquer mudança de prompt são decisões dele.

## Resultado
Concluída em 14/12/2026 (Dia 22). O Ollama 0.40.4 foi ligado pela sessão, a pedido do usuário, na aba de terminal "Ollama 0.40.4" (`curl` → `{"version":"0.40.4"}`). Nenhum benchmark estava rodando. `resultados/resultados.csv` foi modificado pela última vez em 27/11/2026 18:24, antes e depois da geração, e `git diff --stat` saiu vazio.

| Geração | Arquivo | Prompt | Números (citados / sem lastro) | Régua acusada | Avaliação | Nota |
|---|---|---|---|---|---|---|
| 1 | `analise_v15-repeticao_vs_v15_2026-12-14_124034.md` | igual ao de 08/12/2026 (só consertos em Python) | 12 / 0 | 1 (alarme falso) | texto correto; títulos em `###`; decimais com vírgula; "14 estáveis, 1 sensível (C08)" | **5** |

- **Dados da geração:** 1349 tokens de entrada, 373 de saída e 37,9 s de chamada.
- **Conferência com `comparar_versoes.py v15 v15-repeticao`:** 44/45 nas duas, 0 ganhos e 0 perdas, decisão MANTER v15, C08 sensível. Os números batem com a seção de fatos.
- **Alarme falso da régua:** a frase "A régua decidiu MANTER v15, com todas as condições cumpridas exceto a de ganhos de casos estáveis" está correta. `afirmacoes_erradas_da_regua()` viu "todas as condições" e "cumprid" sem negação e não tratou o "exceto". Por isso a acusou com o fato "nem todas as condições foram cumpridas". O conserto proposto é em Python: com "exceto", "menos", "salvo" ou "com exceção", conferir se a condição citada depois é a única não cumprida, com um teste que use esta frase real. Fica aguardando a decisão do usuário (registrado em PENDENCIAS.md).
- **Passo 7 (mudança no prompt):** não houve; o prompt não mudou.
- **Conserto do alarme falso (14/12/2026, a pedido do usuário, depois da nota):** em `redator.py`, a nova constante `EXCECAO` reconhece exceto, salvo, com exceção, à exceção e menos (mas não "pelo menos" nem "ao menos"). Numa frase com "todas as condições" e exceção, o julgamento é lido antes da palavra de exceção e a condição excetuada depois dela. A frase só é acusada se a condição excetuada não for a única com resultado oposto. Se a condição excetuada não for identificada, nada é acusado. O fato vem de `situacao_das_condicoes()`. `testar_redator.py` ganhou 11 verificações, entre elas a frase real e a análise de 14/12, que agora dá 0 acusações. Resultados: testar_redator 105/105, testar_analisar 43/43, testar_analise 43/43, testar_fatos 67/67. O arquivo gerado às 12:40 não foi alterado e guarda o alarme falso como registro histórico.
