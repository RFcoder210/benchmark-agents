# Cronograma — 2026-12-08 (terça-feira)
Prazo final: sem prazo fixo | Dias úteis restantes: não se aplica | Situação: SEM PRAZO FIXO (nada vence; a régua de folga não se aplica)
Progresso: 9 de 14 tarefas concluídas (64%) | Carga restante: 5 unidades (5 P = 5; T10 a T14, todas do fluxo T10 → T14)
Orçamento de hoje: 6 unidades (limitado por: janelas; teto pela semana = 14) | Semana: 16% usada, renova 10/12 (quinta) às 13h59
Janela de 5 h: 11% usada, renova hoje às 21h59 | Horas disponíveis hoje: 2 (teto pelas janelas = 6 × ceil(2/5) = 6)

## Hoje (em ordem)
| # | Tarefa | Agente | Porte | Depende de | Observação |
|---|---|---|---|---|---|
| 1 | T10 — análise real v15-repeticao × v15 e avaliação | usuário | P | T09 (concluída) | Ligar o Ollama 0.40.4 (`abrir_benchmark.bat`), abrir a página "Análise" e gerar. Avaliar se os números conferem com `comparar_versoes.py`. Sem custo: modelo local. |
| 2 | T11 — conferir a análise real e a suíte de testes | executor-tarefa | P | T10 | Só começa depois que o usuário concluir T10. |
| 3 | T12 — ligar os testes do analista ao hook testar-ao-editar | executor-tarefa | P | T11 | Mesmo dia, se T11 fechar. |
| 4 | T13 — documentar o analista no README e no CLAUDE.md | executor-tarefa | P | T12 | Lembrar: README é vitrine; ao mudar a tabela, conferir os números. |
| 5 | T14 — conferir os critérios de conclusão | usuário | P | T13 | Fecha o objetivo do analista. |

Ordem de dependência: a cadeia inteira depende de T10. Sem T10, nenhuma tarefa de executor pode começar hoje.

## Se sobrar cota hoje
Nenhuma tarefa pequena adiantável: T11 a T14 dependem de T10 e não há outras pendências no plano.

## Lembretes antecipados
- Nenhum vencimento nos próximos 7 dias: `OBJETIVO.md` não tem datas de entrega ("sem datas") nem prazo final.
- Cota: a janela de 5 h renova hoje às 21h59 e a semana em 10/12 às 13h59. Só informativo: a fórmula do orçamento usa apenas a janela, pois hoje a folga é grande (16% da semana).

## Próximos 3 dias úteis (previsão)
- 08/12 (hoje): T10 pelo usuário; se ela fechar, T11 a T13 no mesmo dia (carga de 4 unidades, dentro do orçamento de 6).
- 09/12: T14 (usuário), se ainda não tiver saído hoje. Depois disso, nada pendente no plano.
- 10/12: sem tarefas previstas. Ao aprovar os commits, lembrar do `git push` (rotina do CLAUDE.md).
