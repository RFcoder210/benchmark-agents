# Cronograma — 2026-12-23 (quarta-feira)
Prazo final: sem prazo fixo (OBJETIVO.md) | Dias úteis restantes: não se aplica | Situação: sem prazo fixo, sem classificação NO PRAZO / ATENÇÃO / PRAZO EM RISCO
Progresso: 2 de 10 tarefas concluídas (20%)
Orçamento de hoje: 6 unidades (limitado por: janelas; semana não considerada) | Semana: desconhecida (último registro 2%, em 17/12; renova 24/12 14:00)

Cálculo: carga restante 12 unidades (M = 3: T05, T06; P = 1: T03, T04, T07, T08, T09, T10). Destas, 4 são do usuário (T03, T04, T07, T10) e 8 unidades são do executor (T05, T06, T08, T09). Teto pelas janelas: 6 × 1 janela (2 h ÷ 5 h, arredondado para cima) = 6. Teto pela semana: não calculado, porque o uso.json é de 17/12 e está desatualizado (a sessão ficou sem assinatura desde então). Ritmo necessário: não se aplica, pois não há prazo final. Ambiente pronto: SIM (registro de 17/12; por isso não há preparacao-terreno).

## Hoje (em ordem)
| # | Tarefa | Agente | Porte | Depende de | Observação |
|---|---|---|---|---|---|
| 1 | T03 AGUARDA USUÁRIO: escrever afirmacoes_erradas_sobre_casos() | usuário | P | T02 (concluída) | Única tarefa liberada. Não consome cota do executor. Quando o usuário terminar, avisar a sessão para seguir com T04 |

Nenhuma tarefa de executor entra hoje: T04 depende da T03; T05 depende da T04; T06, T07, T08, T09 e T10 dependem em cadeia da T05. Toda a cadeia restante está BLOQUEADA até a T03.

## Se sobrar cota hoje
Nenhuma tarefa de executor adiantável: a cadeia inteira depende da T03 (usuário). Não gastar cota sem tarefa pronta.

## Lembretes antecipados
- Nenhum prazo com data nos próximos 7 dias (o objetivo não tem prazo final e as entregas intermediárias não têm datas).
- Cota semanal renova 24/12 (quinta-feira), às 14:00. Data do uso.json de 17/12; confirmar no medidor.
- Próxima ação do usuário: T03 (escrever a função afirmacoes_erradas_sobre_casos()). Depois, T04 (conferir as acusações nas 6 análises gravadas).
- T07 (opcional) exige o Ollama 0.40.4 ligado (`.\iniciar_ollama.bat`) e nenhuma execução do benchmark em andamento.

## Próximos 3 dias úteis (previsão, sessões soltas, sem data fixa)
Supõe a T03 concluída pelo usuário e uma sessão de 2 h por dia.
- Sessão 1: T04 (usuário); depois T05 (executor, 3 unidades).
- Sessão 2: T06 (executor, 3 unidades); T07 opcional (usuário).
- Sessão 3: T08 e T09 (executor, 2 unidades); T10 (usuário) depois de T09.
