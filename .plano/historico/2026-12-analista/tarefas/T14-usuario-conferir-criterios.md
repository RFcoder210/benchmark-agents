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
- [x] Os 8 critérios do `OBJETIVO.md` conferidos e marcados pelo usuário (registro no Resultado).
- [x] `git status --short` sem arquivos do projeto pendentes e `git log origin/main --oneline -5` com os commits do objetivo.

## Não alterar
- nenhum

## Cuidados
- Nunca `push --force`; não mudar `user.email` do repositório.

## Resultado
08/12/2026: o usuário conferiu os 8 critérios de `.plano/OBJETIVO.md` com as evidências (fatos: T03/T04, 67 testes; lacre do oculto: testar_fatos.py; redator e `numeros_sem_lastro()`: 34 testes; `analisar.py`: 32; página "Análise": 38, com redator falso; análise real: T10, nota 5, números iguais aos de `comparar_versoes.py`; suíte sem modelo: T11; documentação: T13) e respondeu **"Todos cumpridos"**. Objetivo "agente analista do eval" concluído.
- Commits do objetivo no dia 21: 18b84e0 (T10), 9ccbc6c (T11), cb00496 (checkpoint), 35629d7 (T12), e497497 (T13) e o commit desta tarefa.
- `TASKS.md` não tinha item do analista: nada a marcar. A ideia guardada na memória da sessão foi retirada, porque agora está registrada no CLAUDE.md.
- Fora deste plano, para um objetivo novo: as sugestões da T10 (casos sensíveis em `fatos_em_texto()`, títulos `###`, decimais com vírgula feitos pelo Python) e o limite da verificação (confere o número, não a afirmação).
