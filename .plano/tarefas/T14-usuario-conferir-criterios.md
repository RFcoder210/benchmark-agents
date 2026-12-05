# T14 — AGUARDA USUÁRIO: conferir os critérios de conclusão

**Fase:** 5 — Análise real e documentação (entrega 5)
**Porte:** P
**Depende de:** T13
**Executor:** AGUARDA USUÁRIO (só o usuário dá o objetivo por concluído; o orquestrador mostra as evidências e executa commits já cobertos pela aprovação permanente)
**Revisão:** nenhuma

## Contexto mínimo
Fecha o objetivo "agente analista do eval". Os commits seguem a aprovação permanente de 20/11 (commit + `git push` a cada conjunto coerente, nunca `push --force`). Falta o usuário conferir, um a um, os 8 critérios de conclusão de `.plano/OBJETIVO.md` com as evidências das tarefas.

## Arquivos para ler
- `.plano/OBJETIVO.md`, "Critérios de conclusão"
- Seções Resultado de T04, T07, T09, T10, T11 e T13
- `git status --short` e `git log origin/main --oneline -10`

## O que fazer (o usuário confere; o orquestrador apresenta)
1. O orquestrador lista cada critério com a evidência (tarefa e comando).
2. O usuário marca cada um como cumprido ou aponta o que falta (o que faltar vira tarefa nova).
3. Commit final (se houver arquivos pendentes) e `git push`, pela aprovação permanente.
4. Decidir o que fazer com a ideia na memória ("agente analista do eval") e com o item em `TASKS.md` (marcar como feito).

## Arquivos a criar ou alterar
- `TASKS.md` (marcar o item do analista como feito, se o usuário concordar)

## Critério de pronto (verificável)
- [ ] Os 8 critérios do `OBJETIVO.md` conferidos e marcados pelo usuário (registro no Resultado).
- [ ] `git status --short` sem arquivos do projeto pendentes e `git log origin/main --oneline -5` com os commits do objetivo.

## Não alterar
- nenhum

## Cuidados
- Nunca `push --force`; não mudar `user.email` do repositório.

## Resultado
(preenchido ao terminar: critérios conferidos e commits)
