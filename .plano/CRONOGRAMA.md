# Cronograma — 2026-12-14 (segunda-feira)
Prazo final: sem prazo fixo | Dias úteis restantes: não se aplica | Situação: sem prazo fixo (sem risco de prazo; ritmo por sessão de 2 h)
Progresso: 0 de 10 tarefas concluídas (0%)
Orçamento de hoje: 6 unidades (limitado por: janelas) | Semana: 8% usada, renova 17/12 (quinta) às 14:00

## Hoje (em ordem)
| # | Tarefa | Agente | Porte | Depende de | Observação |
|---|---|---|---|---|---|
| 1 | T01 Casos sensíveis e estáveis em fatos_em_texto() | executor-tarefa | P | nenhuma | Início da cadeia; testar sem modelo. |
| 2 | T02 Decimais com vírgula nos fatos enviados ao modelo | executor-tarefa | P | T01 | Conferir que numeros_sem_lastro() ainda aceita a vírgula. |
| 3 | T03 Rebaixar os títulos do modelo para ### | executor-tarefa | M | T02 | Aplicar em analisar.py e na página Análise. |

Total de hoje: 5 unidades (1 de folga no orçamento de 6).

## Se sobrar cota hoje
Nenhuma tarefa pequena independente disponível. T04 é M (3 unidades) e só cabe depois de T03. As tarefas T05, T07 e T10 são do usuário.

## Lembretes antecipados
- Nenhuma entrega com data nos próximos 7 dias: o objetivo não tem datas, só a ordem das entregas (1. consertos 1 a 3; 2. conserto 4; 3. análise real avaliada e documentação).
- Renovação da cota semanal em 17/12 (quinta), às 14:00: em 3 dias. Antes disso, a semana está com 8% usada.
- Pendência do usuário: T05 (escrever afirmacoes_erradas_da_regua()) é o gargalo da entrega 2; sem ela, T06, T07, T08, T09 e T10 ficam parados.

## Próximos 3 dias úteis (previsão)
- Ter 15/12: T04 (M, 3 unidades) em executor-tarefa. Se o usuário fizer T05 hoje ou amanhã, T06 pode entrar no dia seguinte.
- Qua 16/12: T06 (M, 3 unidades), somente após T05 (usuário). Sem T05, esse dia fica para T05 e a documentação de rascunho.
- Qui 17/12: T07 (usuário, análise real com o Ollama 0.40.4 ligado e sem benchmark em andamento), depois T08 (P) e T09 (P). Dia com renovação semanal às 14:00, então a cota do dia é maior.
- Após isso: T10 (usuário, conferir os critérios de conclusão).

Observação: a janela de 5 h estava com 43% usada no registro de 11:47 (renova às 11:50). A previsão usa só o teto por janelas, conforme o método.
