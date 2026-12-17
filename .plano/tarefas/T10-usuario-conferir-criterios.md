# T10 — (U) AGUARDA USUÁRIO: conferir os critérios de conclusão

**Fase:** 3 — Integração e documentação
**Porte:** P
**Depende de:** T09
**Executor:** usuário (a sessão apresenta a evidência de cada critério; o usuário confere e decide)
**Revisão:** nenhuma

## Contexto mínimo
O objetivo "conferência das afirmações sobre os casos" (`.plano/OBJETIVO.md`, aprovado em 16/12/2026) só termina quando o usuário confere os critérios de conclusão. A sessão reúne a evidência de cada um a partir dos Resultados das tarefas; o usuário diz se cada critério está cumprido.

## Arquivos para ler
- `.plano/OBJETIVO.md` — seção "Critérios de conclusão".
- `.plano/tarefas/T01` a `T09` — seções Resultado.
- `.plano/PENDENCIAS.md` (se existir).

## O que fazer
1. A sessão monta uma tabela: critério | onde está a evidência (tarefa, comando, arquivo) | situação. Para o critério dos testes, roda de novo `testar_redator.py`, `testar_analisar.py` e `testar_analise.py` (sem modelo) e mostra a última linha de cada.
2. Apresenta ao usuário. **AGUARDA USUÁRIO.** Ele marca cada critério como cumprido ou não. O critério opcional (análise real) vale como cumprido também quando ele a dispensou na T07.
3. Critério não cumprido vira pendência em `.plano/PENDENCIAS.md` (status ABERTA) e o orquestrador decide a próxima tarefa com o usuário.
4. Com todos cumpridos, registrar no Resultado a data e a frase de aprovação do usuário. O arquivamento do plano em `.plano/historico/` é feito pelo orquestrador depois.

## Arquivos a criar ou alterar
- Esta tarefa (Resultado); `.plano/PENDENCIAS.md` se algum critério não for cumprido.

## Critério de pronto (verificável)
- [ ] O Resultado tem uma linha por critério do objetivo (6), com a evidência e a marcação do usuário, e a data.
- [ ] Nenhuma pendência ABERTA em `.plano/PENDENCIAS.md` ligada a este objetivo, ou a tarefa fica AGUARDA USUÁRIO / PENDENTE com o motivo.

## Não alterar
- Código, testes, `resultados/`, `.plano/OBJETIVO.md`.

## Cuidados
- Não marcar critério pelo usuário.
- Não abrir o conjunto oculto; não chamar o modelo.

## Resultado
(preenchido ao terminar)
