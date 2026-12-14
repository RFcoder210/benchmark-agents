# T10 — (U) AGUARDA USUÁRIO: conferir os critérios de conclusão

**Fase:** 3 — Análise real e documentação
**Porte:** P
**Depende de:** T09
**Executor:** usuário (a sessão apresenta as evidências)
**Revisão:** nenhuma

## Contexto mínimo
O objetivo "consertos do analista" só termina quando o usuário confere os critérios de `.plano/OBJETIVO.md` com as evidências reunidas nas tarefas T01 a T09. A sessão monta a lista; a decisão de dar por concluído é do usuário.

## Arquivos para ler
- `.plano/OBJETIVO.md` — seção "Critérios de conclusão" (7 critérios).
- `.plano/tarefas/T01` a `T09` — seções Resultado.
- `.plano/PENDENCIAS.md`.

## O que fazer
1. A sessão apresenta ao usuário, para cada um dos 7 critérios, a evidência (tarefa, comando e resultado):
   - casos sensíveis em `fatos_em_texto()` -> T01;
   - títulos rebaixados no `analisar.py` e na página -> T03;
   - decimais com vírgula e `numeros_sem_lastro()` -> T02;
   - afirmações sobre a régua conferidas em Python, com a frase falsa das perdas detectada -> T04, T05, T06;
   - nova análise real avaliada, números conferidos contra `comparar_versoes.py` -> T07, T08;
   - todos os testes sem modelo passando -> T08;
   - README e CLAUDE.md atualizados -> T09.
   Mais as pendências abertas, se houver.
2. **AGUARDA USUÁRIO:** o usuário responde, critério a critério, se está cumprido.
3. Registrar a resposta no Resultado. Se algum critério não estiver cumprido, registrar o motivo em `.plano/PENDENCIAS.md` para o orquestrador decidir (nova tarefa ou replanejamento).
4. Se o usuário der o objetivo por concluído: marcar no `TASKS.md` do projeto o item correspondente, se existir.

## Arquivos a criar ou alterar
- `.plano/PENDENCIAS.md` (só se houver critério não cumprido)
- `TASKS.md` (só se houver item deste objetivo)

## Critério de pronto (verificável)
- [ ] Resultado com a resposta do usuário para cada um dos 7 critérios, com a data (DD/MM/AAAA).
- [ ] Critérios não cumpridos, se houver, registrados em `.plano/PENDENCIAS.md`.

## Não alterar
- `.plano/OBJETIVO.md`, código, testes e `resultados/*`.

## Cuidados
- Não assumir a resposta do usuário: sem ele, a tarefa fica AGUARDA USUÁRIO.
- Commit e push seguem a aprovação permanente de 20/11/2026 (commit coerente seguido de `git push`; nunca `push --force`).

## Resultado
(preenchido ao terminar: resposta do usuário por critério e data)
