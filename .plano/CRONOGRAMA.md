# Cronograma — 2026-12-05 (sábado)
Prazo final: sem prazo fixo | Dias úteis restantes: não se aplica | Situação: NO PRAZO
Progresso: 0 de 14 tarefas concluídas (0%) | Carga restante: 24 unidades (5 M = 15, 9 P = 9)
Orçamento de hoje: 6 unidades (limitado por: janelas; teto pela semana = 7) | Semana: 6% usada, renova 10/12 (quinta) às 14h
Janela de 5 h: 28% usada, renova hoje às 22:00

## Hoje (em ordem)
| # | Tarefa | Agente | Porte | Depende de | Observação |
|---|---|---|---|---|---|
| 1 | T01 Leitura dos dados e lacre do oculto (fatos.py, parte 1) | executor-tarefa | M | nenhuma | Maior bloco do dia. Confirmar que o módulo ignora rótulos `-oculto` e não abre `casos/casos_ocultos.json`. |
| 2 | T02 Teste e esqueleto do resumo e da comparação; montar_fatos() | executor-tarefa | P | T01 | Deixar `resumo_execucao()` e `comparar_com_base()` como esqueleto para o usuário. |
| 3 | T03 AGUARDA USUÁRIO: escrever resumo_execucao() e comparar_com_base() | usuário | P | T02 | Só o usuário escreve estas funções (orientação, não código pronto). Se o tempo acabar, parar em T02. |
| 4 | T04 Conferir os fatos contra comparar_versoes.py | executor-tarefa | P | T03 | Número por número, contra a régua existente. |

## Se sobrar cota hoje
Nenhuma. A cadeia é linear (cada tarefa depende da anterior) e não há tarefa pequena independente das demais.

## Lembretes antecipados
- Nenhum vencimento nos próximos 7 dias: o OBJETIVO não tem datas de entrega, só a ordem das entregas intermediárias (1 a 5).
- Marco próximo (sem data): entrega 1, módulo de fatos com testes, fecha em T04.
- Renovação semanal em 10/12 às 14h (em 5 dias): a sessão 4 pode cair depois dela, e a cota volta a 0%.

## Próximas sessões (previsão, sem dias fixos)
- Sessão 2: T05 (Redator, M) + T06 (AGUARDA USUÁRIO: PROMPT_ANALISTA), 4 unidades. Ligar o Ollama fixado (`iniciar_ollama.bat`) antes de testar com o modelo; testes sem modelo com redator falso.
- Sessão 3: T07 (analisar.py, M) + T08 (página Análise, fatos na tela, M), 6 unidades.
- Sessão 4: T09 (página Análise, gerar, verificar e gravar, M) + T10 (AGUARDA USUÁRIO: análise real) + T11 (conferir), 5 unidades. Pode cair depois da renovação semanal.
- Sessão 5 (depois da previsão): T12, T13 e T14, 3 unidades.
