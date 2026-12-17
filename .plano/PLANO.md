# Plano — Conferência das afirmações sobre os casos

Planejado em 16/12/2026 (objetivo aprovado pelo usuário em 16/12/2026).

## Resumo do objetivo
Ampliar a verificação do **agente analista do eval** para as afirmações sobre os **casos**, mantendo o princípio **"Python calcula, o modelo redige"** e sem mexer no `PROMPT_ANALISTA`. Hoje `numeros_sem_lastro()` só confere se o número existe nos fatos e `afirmacoes_erradas_da_regua()` só confere a régua; uma frase como "15 casos estáveis" (eram 14 estáveis ✓ e 1 sensível) passa. A terceira verificação, por palavras e só informativa, confere (1) contagens ligadas a uma situação e (2) a situação de um caso citado pelo código, e aparece no arquivo do `analisar.py` e na página "Análise".

### Critérios de conclusão (de `.plano/OBJETIVO.md`)
- Função nova em `redator.py`; "15 casos estáveis" (com 14 estáveis ✓) e "o C08 é estável" (com o C08 sensível) detectados; frases corretas equivalentes não acusadas; testado sem modelo. -> T01, T02, T03
- Aplicada às 6 análises gravadas, sem modelo; cada acusação conferida pelo usuário; alarmes falsos consertados. -> T04, T05
- Seção própria no arquivo do `analisar.py` e na página "Análise", sem bloquear; testado com redator falso. -> T06
- Todos os testes sem modelo passando. -> T08 (e cada tarefa)
- README e CLAUDE.md atualizados com a verificação e os limites. -> T09
- Opcional: nova análise real com o Ollama 0.40.4. -> T07 (dispensável pelo usuário)

## Desenho da solução (referência para todas as tarefas)

Tudo novo fica em `redator.py`, numa seção "VERIFICAÇÃO DAS AFIRMAÇÕES SOBRE OS CASOS", logo depois da seção da régua, reaproveitando `frases_do_texto()` e `tem_negacao()`.

| Parte | Quem escreve | O que é |
|---|---|---|
| `PALAVRAS_SITUACAO` | executor (T01) | Lista **ordenada** de pares `(categoria, regex)`; as compostas antes das simples: `ganhos` (`ganhos?` seguido, opcionalmente, de `de casos estáveis` e `✓`), `perdas` (idem), `não mudaram` (`não mudaram`, `não mudou`, `inalterad…`), `mudaram` (`mudaram`, `mudou`), `estável ✓` (`estável/estáveis ✓`, `… corretos`, `… certos`), `estável ✗` (`estável/estáveis ✗`, `… errados`), `sensível` (`sensível/sensíveis`), `estáveis` (`estável/estáveis` sem qualificador). Cada trecho casado é "apagado" antes de procurar a próxima categoria, para "estáveis" não casar de novo dentro de "ganho de casos estáveis". |
| `QUANTIFICADORES` | executor (T01) | `nenhum/nenhuma` = 0; `não houve` = 0; `todos os casos` / `todos os N casos` = total de casos. |
| `DISTANCIA_MAXIMA = 5` | executor (T01) | Máximo de palavras entre o item e a palavra de situação. |
| `pares_no_trecho(trecho, total)` | executor (T01) | Lista, sem repetição e na ordem do item no texto, de `(item, categoria)`: `item` é um inteiro (número ou quantificador) ou um código `"Cxx"`. Ignora números de frações (`44/45`), decimais (`7,08`, `7.08`) e dentro de palavras (`v15`, `C08` como número). Liga cada item à categoria mais próxima (empate: a que vem depois), se houver no máximo `DISTANCIA_MAXIMA` palavras entre eles. |
| `contagens_por_situacao(fatos)` | executor (T01) | Dicionário `categoria -> conjunto de valores aceitos` (versão e base): estável ✓, estável ✗, sensível; `estáveis` aceita estáveis ✓ e estáveis ✓ + ✗; `mudaram`, `não mudaram`, `ganhos`, `perdas`. |
| `SITUACOES_DE_CASO` | executor (T01) | `categoria -> situações aceitas para um caso`: `estável ✓`, `estável ✗`, `sensível`, e `estáveis` -> {estável ✓, estável ✗}. Outras categorias não se aplicam a um caso. |
| `fato_da_contagem(categoria, fatos)`, `fato_do_caso(codigo, fatos)` | executor (T01) | Textos curtos para o campo "fato" (ex.: `"estável ✓: 14 na versão, 14 na base"`, `"C08: sensível na versão, sensível na base"`). |
| `afirmacoes_erradas_sobre_casos(texto, fatos)` | **usuário** (T03), esqueleto e testes na T02 | Para cada trecho e cada par: número fora do conjunto aceito -> erro; código de caso existente, trecho sem negação, categoria em `SITUACOES_DE_CASO` e nenhuma situação real (versão ou base) aceita -> erro. Devolve `[{"trecho", "fato"}]`, um trecho no máximo uma vez, `[]` sem `comparacao`. |

**Prévia nas 6 análises gravadas** (a confirmar pelo usuário na T04): 06/12 -> 0 (sem texto do modelo); 08/12 174959 -> 1 ("Todos os 15 casos que foram testados permaneceram estáveis"); 180114 -> 0; 182005 -> 1 ("Todos os casos permaneceram estáveis"); 183716 -> 0; 14/12 124034 -> 0.

Regras comuns:
- Os testes nunca chamam o modelo (`ollama.chat` trocado por função que falha; redator falso) e provam que `resultados/resultados.csv` não muda.
- Nenhum arquivo de teste novo: as verificações entram em `testar_redator.py`, `testar_analisar.py` e `testar_analise.py`, já ligados ao hook.
- Nenhuma verificação existente é apagada ou enfraquecida.
- `PROMPT_ANALISTA`, `agente.py` e `fatos.py` não mudam; as análises gravadas são só lidas; o conjunto oculto não é lido.

## Pré-requisitos do ambiente
O ambiente dos objetivos anteriores já está pronto; o `preparacao-terreno` só **verifica e registra** em `.plano/AMBIENTE.md`. Nada a instalar. Custo: zero (modelo local).

| Item | Esperado | Comando de verificação (Git Bash, na raiz do projeto) |
|---|---|---|
| Python | 3.14.x | `py --version` |
| Ambiente virtual | streamlit, altair, pandas e o cliente `ollama` importáveis | `.venv/Scripts/python -c "import streamlit, altair, pandas, ollama; print(streamlit.__version__)"` |
| Testes do analista (linha de base) | 67/67, 105/105, 43/43, 43/43 | `export PYTHONIOENCODING=utf-8; for t in testar_fatos testar_redator testar_analisar testar_analise; do .venv/Scripts/python $t.py \| tail -1; done` |
| Demais testes sem modelo | todos passando | `testar_comparar.py` ("Total: 44/45 execuções corretas"), `testar_regua.py` (11/11), `testar_trava_pagamento.py` ("Tudo certo."), `testar_rotulo.py` (25/25), `testar_execucao.py` (15/15), `testar_processo.py` (13/13), `testar_executar.py` (36/36 sem Ollama; 39/39 com), `testar_dashboard.py` (43/43). `testar_mutacao.py` (demorado) só na T08. |
| Análises gravadas (dados da T04 e T05) | 6 arquivos | `ls resultados/analises/analise_v15-repeticao_vs_v15_*.md \| wc -l` -> 6 |
| Ollama 0.40.4 portátil | arquivo presente | `ls "$LOCALAPPDATA/Programs/Ollama-0.40.4/ollama.exe"` |
| Servidor 0.40.4 com `qwen3:4b-instruct` | só na T07 (opcional) | **AGUARDA USUÁRIO** (atalho "Benchmark de agentes" ou `.\iniciar_ollama.bat`). Quando ligado: `curl -s http://127.0.0.1:11500/api/version` |
| Git | só `.plano/` pendente antes da T01 | `git status --short` |

Outros itens:
- **Skills, bibliotecas, contas, pastas**: nenhuma nova.
- **Git**: `.plano/OBJETIVO.md` está sem commit. Antes da T01, o orquestrador commita o objetivo e este planejamento (aprovação permanente de 20/11/2026) e faz `git push`, para o fiscal não confundir arquivos pendentes com alterações das tarefas. No OneDrive, usar `git -c windows.appendAtomically=false commit/push` (decisão de 14/12/2026) e conferir com `git ls-remote origin refs/heads/main`.

## Fases e tarefas

### Fase 1 — Função e testes (entrega 1)
| ID | Tarefa | Porte | Depende de |
|---|---|---|---|
| T01 | Partes prontas: `PALAVRAS_SITUACAO`, `QUANTIFICADORES`, `pares_no_trecho()`, `contagens_por_situacao()`, `SITUACOES_DE_CASO`, textos do fato; testes passando | M | nenhuma |
| T02 | Esqueleto de `afirmacoes_erradas_sobre_casos()` com roteiro, testes que falham de propósito e validação provisória (prévia nas 6 análises) | P | T01 |
| T03 | (U) AGUARDA USUÁRIO: escrever `afirmacoes_erradas_sobre_casos()` (ou pedir à sessão, que explica linha a linha) | P | T02 |

### Fase 2 — Conferência nas análises gravadas (entrega 2)
| ID | Tarefa | Porte | Depende de |
|---|---|---|---|
| T04 | (U) AGUARDA USUÁRIO: veredito de cada acusação nas 6 análises (verdadeira ou alarme falso) | P | T03 |
| T05 | Consertar os alarmes falsos apontados e fixar as 6 análises como testes de regressão | M | T04 |

### Fase 3 — Integração e documentação (entrega 3)
| ID | Tarefa | Porte | Depende de |
|---|---|---|---|
| T06 | Seção "## Verificação das afirmações sobre os casos" no `analisar.py` e aviso na página "Análise" | M | T05 |
| T07 | (U) AGUARDA USUÁRIO, opcional: nova análise real `v15-repeticao` × `v15` com o Ollama 0.40.4 | P | T06 |
| T08 | Suíte sem modelo inteira e conferência da análise nova (se houver) | P | T07 |
| T09 | Documentar no README e no CLAUDE.md | P | T08 |
| T10 | (U) AGUARDA USUÁRIO: conferir os critérios de conclusão | P | T09 |

Todas mexem em `redator.py` ou dependem dele; por isso vêm em fila, não em paralelo.

Ritmo estimado (2 h por sessão): Fase 1 em uma ou duas sessões (depende da T03), Fase 2 em uma, Fase 3 em uma. Sem prazo fixo.

## Riscos principais e contingência
| Risco | Contingência |
|---|---|
| Número ligado à palavra errada (proximidade) gera alarme falso | Testes da T01 fixam os casos difíceis das análises reais; a T04 traz o veredito do usuário; a T05 ajusta as partes prontas (listas, distância), nunca os testes nem as análises. |
| Frase falsa que a heurística não vê (número por extenso, "a maioria", sinônimo fora da lista, frase negada sobre um caso) | É informativa; a T04 registra os casos vistos e a T09 documenta os limites. |
| Testes do painel existentes quebram com a seção nova (textos falsos com "44/45" e "987 foram perdidos") | "perdid" fica fora das palavras (T01 testa); a T06 confere que as verificações antigas seguem passando e que a seção nova não traz algarismos nesses textos. |
| Usuário indisponível para T03, T04, T07 ou T10 | Ficam AGUARDA USUÁRIO; nada é assumido. Na T03, a sessão só escreve a função a pedido explícito. A T07 pode ser dispensada pelo usuário. |
| A correção de um alarme falso exige mudar a lógica da função do usuário | A T04 registra a decisão do usuário (ele conserta ou pede à sessão); a T05 segue essa decisão ou registra pendência. |
| Ollama desligado ou em outra versão na T07 | `ambiente.conferir_ollama()` interrompe com aviso; a T07 espera o usuário. |
