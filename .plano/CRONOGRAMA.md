# Cronograma — 2026-12-17 (quinta-feira)
Prazo final: sem prazo fixo (OBJETIVO.md) | Dias úteis restantes: não se aplica | Situação: sem prazo fixo, sem classificação NO PRAZO / ATENÇÃO / PRAZO EM RISCO
Progresso: 0 de 10 tarefas concluídas (0%)
Orçamento de hoje: 6 unidades (limitado por: janelas, empatado com a semana) | Semana: 1% usada, renova 24/12 (14:00)

Cálculo: carga restante 16 unidades (M = 3: T01, T05, T06; P = 1: T02, T03, T04, T07, T08, T09, T10). Teto pela semana: (100 − 1) ÷ 8 dias (17/12 a 23/12 e 24/12 até 14:00) = 12,4% por dia; ÷ 2 = 6,2 → 6 unidades. Teto pelas janelas: 6 × 1 janela (sessão de 2 h ÷ 5 h, arredondado para cima) = 6. Com a carga de 16 unidades, o trabalho do executor cabe em 3 sessões; o gargalo são as entregas do usuário, não a cota.

## Hoje (em ordem)
| # | Tarefa | Agente | Porte | Depende de | Observação |
|---|---|---|---|---|---|
| 1 | T01 Partes prontas da conferência dos casos (palavras, pares, contagens) | executor-tarefa | M (3 un.) | nenhuma | Início da cadeia; consome 3 unidades |
| 2 | T02 Esqueleto e testes de afirmacoes_erradas_sobre_casos() | executor-tarefa | P (1 un.) | T01 | Total do executor hoje: 4 unidades de 6 |
| 3 | T03 AGUARDA USUÁRIO: escrever afirmacoes_erradas_sobre_casos() | usuário | P | T02 | Não consome cota; fazer no fim da sessão, se o tempo der |

## Se sobrar cota hoje
Nenhuma tarefa de executor adiantável: T04 depende da conferência do usuário, e as demais dependem de T04 ou de T06. Sobram cerca de 2 unidades, que não devem ser gastas sem tarefa pronta.

## Lembretes antecipados
- Nenhum prazo com data nos próximos 7 dias (o objetivo não tem prazo final e as entregas intermediárias não têm datas).
- Próxima ação do usuário: T04 (conferir as acusações nas 6 análises gravadas), que destrava T05.
- T07 (opcional) exige o Ollama 0.40.4 ligado (`.\iniciar_ollama.bat`) e nenhuma execução do benchmark em andamento.

## Próximos 3 dias úteis (previsão, sessões soltas)
- 18/12 (sexta): T04 (usuário); depois T05 e T06 (executor, 6 unidades, o orçamento cheio).
- 19/12 (sábado): T07 (opcional, usuário); T08 e T09 (executor, 2 unidades); T10 (usuário) após T09.
- 20/12 (domingo): reserva para T07 ou T10, se ficarem para trás.
