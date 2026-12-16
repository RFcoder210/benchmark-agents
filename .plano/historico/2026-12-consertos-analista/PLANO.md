# Plano — Consertos do agente analista do eval

Planejado em 14/12/2026.

## Resumo do objetivo
Corrigir os quatro pontos fracos que a primeira análise real (08/12/2026) revelou no agente analista do eval, mantendo o princípio **"Python calcula, o modelo redige"**: (1) o modelo recebe a lista dos casos sensíveis e estáveis; (2) os títulos `##` do modelo viram `###`; (3) os decimais chegam ao modelo com vírgula; (4) as afirmações do texto sobre as condições da régua e a decisão são conferidas em Python. Depois, uma nova análise real `v15-repeticao` × `v15` é gerada e avaliada pelo usuário, e a documentação é atualizada. O `PROMPT_ANALISTA` só muda se for indispensável, uma mudança por geração, medida (lição de 08/12/2026: num modelo de 4B, mexer numa regra do prompt desfaz outra).

### Critérios de conclusão (de `.plano/OBJETIVO.md`)
- `fatos_em_texto()` lista os casos sensíveis da execução; testado sem modelo. -> T01
- `analisar.py` e a página "Análise" rebaixam os títulos `##` do modelo para `###`; testado sem modelo. -> T03
- Decimais com vírgula para o modelo; `numeros_sem_lastro()` aceita o número com vírgula e aponta número inventado; testado. -> T02
- Afirmações sobre as condições da régua e a decisão conferidas em Python; "condição de perdas não atingida" com 0 perdas é detectada; testado sem modelo. -> T04, T05, T06
- Nova análise real `v15-repeticao` × `v15` com o Ollama 0.40.4, avaliada pelo usuário, números conferidos contra `comparar_versoes.py`. -> T07, T08
- Todos os testes sem modelo passando. -> T08 (e cada tarefa)
- README e CLAUDE.md atualizados. -> T09

## Desenho da solução (referência para todas as tarefas)

| Ponto | Onde muda | Como |
|---|---|---|
| 1. Casos sensíveis | `redator.fatos_em_texto()` | Duas linhas novas, uma para a versão e outra para a base: `Situação dos casos na versão: estável ✓ N, estável ✗ N, sensível N (C08, ...)`. Os dados vêm de `fatos["comparacao"]["casos"]` (`situacao_nova` / `situacao_base`); `fatos.py` não muda. |
| 2. Títulos | `redator.redigir()` (nova função `rebaixar_titulos()`) | Cada linha de título Markdown de nível 1 ou 2 vira nível 3; nível 3 ou mais desce um nível (máximo 6). Aplicado dentro de `redigir()`, que serve tanto ao `analisar.py` quanto à página, sem mudar esses dois arquivos. |
| 3. Decimais | `redator._linhas_resumo()` (nova função `virgula()` em `redator.py`) | `7.08` vira `7,08`; `None` vira "não disponível". `numeros_permitidos()` já troca vírgula por ponto; listas continuam separadas por ", " (vírgula e espaço). O prompt NÃO muda nesta tarefa. |
| 4. Régua | `redator.py` (funções novas) + `analisar.py` + página | **Conferência em Python, informativa (não bloqueia)**, como a dos números. Executor: `frases_do_texto()` (divide em trechos), `condicao_citada()` (qual condição o trecho cita), `tem_negacao()` e as listas de palavras. **Usuário**: `afirmacoes_erradas_da_regua(texto, fatos)`, o coração da conferência. Integração: seção nova "## Verificação das afirmações sobre a régua" no Markdown e aviso na página. |

**Por que conferência, e não "por construção"?** "Por construção" exigiria tirar do prompt o pedido de relatar as condições e pôr um parágrafo escrito pelo Python no lugar: é uma mudança de prompt, com risco de gangorra. A conferência não toca no prompt e é testável com as análises reais de 08/12/2026 (a 2ª e a 4ª têm a frase falsa sobre a condição de perdas; a 1ª e a 3ª não têm frase falsa sobre a régua). Se, na T07, o usuário quiser também a versão "por construção", ela entra como mudança de prompt medida, uma por geração.

Regras comuns:
- Os testes nunca chamam o modelo (`ollama.chat` trocado por uma função que falha; redator falso) e provam que `resultados/resultados.csv` não muda.
- Nenhum arquivo de teste novo: as verificações novas entram em `testar_redator.py`, `testar_analisar.py` e `testar_analise.py`, já ligados ao hook `testar-ao-editar.py`.
- Nenhuma verificação existente é apagada ou enfraquecida; só pode ser ajustada a que afirmava o comportamento antigo que o objetivo manda mudar (por exemplo, "7.08" no texto dos fatos), com registro no Resultado.
- O conjunto oculto não é lido; o lacre de `fatos.py` não muda; o CSV só é lido.

## Pré-requisitos do ambiente
O ambiente do objetivo anterior já está pronto; o `preparacao-terreno` só **verifica e registra** em `.plano/AMBIENTE.md`. Nada a instalar.

| Item | Esperado | Comando de verificação (Git Bash, na raiz do projeto) |
|---|---|---|
| Python | 3.14.x | `py --version` |
| Ambiente virtual | streamlit, altair, pandas e o cliente `ollama` importáveis | `.venv/Scripts/python -c "import streamlit, altair, pandas, ollama; print(streamlit.__version__)"` |
| Testes do analista (linha de base) | 67/67, 34/34, 32/32, 38/38 | `export PYTHONIOENCODING=utf-8; for t in testar_fatos testar_redator testar_analisar testar_analise; do .venv/Scripts/python $t.py \| tail -1; done` |
| Demais testes sem modelo | todos passando | `testar_comparar.py` (14/14 e 6/6), `testar_regua.py` (11/11), `testar_trava_pagamento.py` ("Tudo certo."), `testar_rotulo.py` (25/25), `testar_execucao.py` (15/15), `testar_processo.py` (13/13), `testar_executar.py` (36/36; 39/39 com o Ollama ligado), `testar_dashboard.py` (43/43). `testar_mutacao.py` (demorado) só na T08. |
| Análises reais de 08/12/2026 (dados de teste da T04) | 4 arquivos | `ls resultados/analises/analise_v15-repeticao_vs_v15_2026-12-08_*.md` |
| Ollama 0.40.4 portátil | arquivo presente | `ls "$LOCALAPPDATA/Programs/Ollama-0.40.4/ollama.exe"` |
| Servidor 0.40.4 ligado com `qwen3:4b-instruct` | só na T07 | **AGUARDA USUÁRIO** (atalho "Benchmark de agentes" ou `.\iniciar_ollama.bat`). Quando ligado: `curl -s http://127.0.0.1:11500/api/version` e `curl -s http://127.0.0.1:11500/api/tags` |
| Git | árvore limpa antes da T01 | `git status --short` |

Outros itens:
- **Skills, bibliotecas, contas**: nenhuma nova. Custo: zero (modelo local).
- **Pastas**: nenhuma nova; `resultados/analises/` já existe e é versionada.
- **Git**: há renomeações já preparadas (o plano anterior movido para `.plano/historico/2026-12-analista/`). Antes da T01, o orquestrador commita esse arquivamento junto deste planejamento (aprovação permanente de 20/11/2026) e faz `git push`, para o fiscal não confundir arquivos pendentes com alterações das tarefas.

## Fases e tarefas

### Fase 1 — Consertos 1 a 3 (Python, sem modelo)
| ID | Tarefa | Porte | Depende de |
|---|---|---|---|
| T01 | Casos sensíveis e estáveis em `fatos_em_texto()` (`redator.py`, `testar_redator.py`) | P | nenhuma |
| T02 | Decimais com vírgula nos fatos enviados ao modelo (`redator.py`, `testar_redator.py`) | P | T01 |
| T03 | Rebaixar os títulos do modelo para `###` (`redator.py`, `testar_redator.py`, `testar_analisar.py`, `testar_analise.py`) | M | T02 |

As três mexem em `redator.py` e por isso vêm em fila, não em paralelo.

### Fase 2 — Conserto 4 (afirmações sobre a régua)
| ID | Tarefa | Porte | Depende de |
|---|---|---|---|
| T04 | Testes e esqueleto da conferência: funções de apoio prontas, `afirmacoes_erradas_da_regua()` com roteiro e testes que falham de propósito | M | T03 |
| T05 | (U) AGUARDA USUÁRIO: escrever `afirmacoes_erradas_da_regua()` (ou pedir à sessão, que explica linha a linha) | P | T04 |
| T06 | Integrar a conferência no `analisar.py` e na página "Análise" | M | T05 |

### Fase 3 — Análise real e documentação
| ID | Tarefa | Porte | Depende de |
|---|---|---|---|
| T07 | (U) AGUARDA USUÁRIO: nova análise real `v15-repeticao` × `v15` com o Ollama 0.40.4 e nota | P | T06 |
| T08 | Conferir a análise real contra `comparar_versoes.py` e rodar a suíte sem modelo | P | T07 |
| T09 | Documentar no README e no CLAUDE.md | P | T08 |
| T10 | (U) AGUARDA USUÁRIO: conferir os critérios de conclusão | P | T09 |

Ritmo estimado: com cerca de 2 horas por sessão, a Fase 1 cabe numa sessão, a Fase 2 em uma ou duas (depende da T05) e a Fase 3 em uma. Sem prazo fixo.

## Riscos principais e contingência
| Risco | Contingência |
|---|---|
| A vírgula decimal faz a extração ler "44,45" como um número só | `fatos_em_texto()` mantém ", " com espaço em todas as listas; a T02 testa que o conjunto de `numeros_permitidos()` é o mesmo de antes. Se mudar, a T02 para e registra pendência. |
| A heurística da régua acusa frase correta (falso positivo) nas análises reais | Os testes da T04 exigem 0 acusações nas gerações 1 e 3 de 08/12/2026 e exatamente 1 (a frase das perdas) nas gerações 2 e 4. Se a T05 não conseguir isso, a sessão ajusta a lista de palavras ou os separadores de trecho (funções do executor), nunca os testes. |
| A heurística deixa passar uma frase falsa nova na T07 | A conferência é informativa; a T07 registra o caso e a T09 documenta o limite. Um caso novo pode virar teste num objetivo futuro. |
| O modelo piora com os fatos novos (mais linhas de entrada) | Temperatura 0 torna a geração reprodutível; a T07 compara com a geração 4 de 08/12/2026. Se piorar, o usuário decide se desfaz a linha nova ou testa uma mudança de prompt, uma por geração. |
| Usuário indisponível para T05, T07 ou T10 | As tarefas ficam AGUARDA USUÁRIO; nada é assumido. Na T05, a sessão pode escrever a função a pedido explícito do usuário, explicando linha a linha. |
| Ollama 0.40.4 desligado ou em outra versão na T07 | `ambiente.conferir_ollama()` interrompe com aviso; a T07 espera o usuário ligar (ou pedir à sessão que ligue) o servidor fixado. |
