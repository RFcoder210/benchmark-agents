# Cronograma — 2026-12-06 (domingo)
Prazo final: sem prazo fixo | Dias úteis restantes: não se aplica | Situação: NO PRAZO (sem prazo fixo, a régua de dias úteis não se aplica)
Progresso: 4 de 14 tarefas concluídas (29%) | Carga restante: 18 unidades (4 M = 12, 6 P = 6; inclui T06, T10 e T14, que são do usuário)
Orçamento de hoje: 6 unidades (limitado por: janelas; teto pela semana = 9) | Semana: 10% usada, renova 10/12 (quinta) às 14h
Janela de 5 h: 11% usada, renova hoje às 22:00 | Horas disponíveis hoje: 2 (teto pelas janelas = 6 × ceil(2/5) = 6)

Premissas do cálculo: sem dias de trabalho fixos (OBJETIVO), a semana foi contada em dias corridos até a renovação (06, 07, 08, 09 e 10/12 = 5 dias): (100 − 10) ÷ 5 = 18 p.p./dia ÷ 2 = 9 unidades. Mesmo com menos dias, o teto pela semana não cai abaixo de 6 enquanto houver até 7 dias até a renovação, então o limite de hoje continua sendo a janela.

## Hoje (em ordem)
| # | Tarefa | Agente | Porte | Depende de | Observação |
|---|---|---|---|---|---|
| 1 | T05 Redator: chamada ao modelo, fatos em texto, teste e esqueletos | executor-tarefa | M | T04 (concluída) | Testes com redator falso, sem chamar o modelo. Não abrir `casos/casos_ocultos.json`. Ollama fixado só será necessário em T09 e T10. |

Ambiente: pronto (AMBIENTE.md, 2026-12-05), então não há `preparacao-terreno` hoje.

## Se sobrar cota hoje
- T06 (AGUARDA USUÁRIO, P, 1 unidade): só pode entrar depois de T05 e se o usuário quiser escrever o PROMPT_ANALISTA hoje. Não é tarefa independente; é a única que cabe na cota sobrando, e fica depois de T05 na ordem.

## Lembretes antecipados
- Nenhum vencimento nos próximos 7 dias: o OBJETIVO não tem datas de entrega nem prazo final; as 5 entregas intermediárias não têm data.
- Marco próximo (sem data): entrega 2, redator com a verificação de números, fecha com T06 (prompt do usuário) e T07 em diante.
- Renovação semanal em 10/12 às 14h (em 4 dias): a cota semanal volta a 0%. Não muda o orçamento de hoje.

## Próximos 3 dias úteis (previsão, sem dias fixos)
- Sessão 2: T06 (AGUARDA USUÁRIO, P) + T07 (analisar.py que grava a análise em Markdown, M), 4 unidades.
- Sessão 3: T08 (página Análise, fatos na tela, M) + T09 (página Análise, gerar, verificar e gravar, M), 6 unidades; no limite do orçamento. Se a sessão encurtar, T09 passa para a sessão 4. Ligar o Ollama 0.40.4 (`iniciar_ollama.bat`) antes de T09.
- Sessão 4: T10 (AGUARDA USUÁRIO, análise real v15-repeticao × v15) + T11 (conferir) + T12 (testes no hook) + T13 (documentação) + T14 (AGUARDA USUÁRIO, critérios), 5 unidades.
