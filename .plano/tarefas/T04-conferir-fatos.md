# T04 — Conferir os fatos contra comparar_versoes.py

**Fase:** 1 — Módulo de fatos (entrega 1)
**Porte:** P
**Depende de:** T03
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
O usuário escreveu `resumo_execucao()` e `comparar_com_base()` (T03). Antes de construir o redator sobre esses números, esta tarefa confere, pela linha de comando, que `fatos.montar_fatos()` dá exatamente o que a régua oficial (`comparar_versoes.py`) e o resumo do benchmark dão, em 4 pares de versões com réguas diferentes. Nenhum arquivo do projeto é alterado; o resultado fica registrado nesta tarefa.

## Arquivos para ler
- `fatos.py`, `testar_fatos.py`
- `comparar_versoes.py` (bloco `__main__`: como o terminal mostra ganhos, perdas e decisão)
- `docs/historico-versoes.md`, itens v8, v14 e v15 (decisões esperadas)

## O que fazer
1. Rode `testar_fatos.py` e confirme que tudo passa.
2. Para cada par abaixo, rode a régua oficial e um trecho Python com `montar_fatos`, e compare total base, total nova, ganhos, perdas, régua e decisão:
   - `v15 v15-repeticao` (normal; esperado: 44/45 e 44/45, 0 ganhos, 0 perdas, MANTER)
   - `v7 v8` (normal; histórico: v8 reprovada por perder o C10)
   - `v12 v14 --neutra` (histórico: APROVAR)
   - `v14 v15 --alvo C08` (histórico: C08 0/3 → 2/3, APROVAR)
   Comandos: `export PYTHONIOENCODING=utf-8; .venv/Scripts/python comparar_versoes.py v14 v15 --alvo C08` e `.venv/Scripts/python -c "import fatos, json; f = fatos.montar_fatos('v15', 'v14', alvo='C08'); c = f['comparacao']; print(c['total_base'], c['total_nova'], c['ganhos'], c['perdas'], c['regua'], c['aprovada'])"` (ajuste para cada par).
3. Para `v15-repeticao`, compare `fatos["versao"]` (acertos por ação, por ordem, erros por tipo, tempo médio, tokens médios) com o resumo registrado em `CLAUDE.md` (44/45; tempo médio 7,08 s; único erro C08 invertida) e confira que `tempo_medio_sem_primeira_s` é menor que `tempo_medio_s` (carga a frio de 31,41 s na 1ª resposta).
4. Registre no Resultado uma tabela par a par (régua oficial × fatos) e qualquer divergência. **Divergência não se corrige aqui**: vira pendência para o usuário.

## Arquivos a criar ou alterar
- Nenhum arquivo do projeto (só a seção Resultado desta tarefa).

## Critério de pronto (verificável)
- [ ] `testar_fatos.py` → `N/N verificações passaram` e código de saída 0.
- [ ] Os 4 pares têm totais, ganhos, perdas e decisão idênticos entre `comparar_versoes.py` e `montar_fatos` (tabela no Resultado).
- [ ] `git status --short` não mostra alteração em arquivos do projeto feita por esta tarefa.

## Não alterar
- `fatos.py`
- `testar_fatos.py`
- `comparar_versoes.py`
- `resultados/resultados.csv`

## Cuidados
- Nunca rode `montar_fatos` ou `comparar_versoes.py` com um rótulo `-oculto`.
- Não rode `benchmark.py`.

## Resultado
(preenchido pelo executor ao terminar)

**Executada em 05/12/2026. Nenhuma divergência.**

- `testar_fatos.py`: 67/67 verificações passaram, saída 0.

| Par | Régua oficial (total, ganhos, perdas, decisão) | montar_fatos (total, ganhos, perdas, régua, aprovada) | Igual |
|---|---|---|---|
| v15 v15-repeticao | 44 -> 44, [], [], normal, MANTER v15 | 44 -> 44, [], [], normal, False | sim |
| v7 v8 | 34 -> 40, [C02 C07 C14], [C10], normal, MANTER v7 | 34 -> 40, [C02 C07 C14], [C10], normal, False | sim |
| v12 v14 --neutra | 41 -> 41, [], [], neutra, APROVAR v14 | 41 -> 41, [], [], neutra, True | sim |
| v14 v15 --alvo C08 | 41 -> 44, [C09], [], dirigida (C08 0/3 -> 2/3), APROVAR v15 | 41 -> 44, [C09], [], dirigida, True | sim |

v15-repeticao (fatos["versao"]): 44/45; registrar 23/24, perguntar 15/15, ignorar 6/6; ordens 15/14/15 (invertida com 1 erro); erros: 1 de tipo acao (C08 invertida); tempo médio 7,08 s, máximo 31,41 s, `tempo_medio_sem_primeira_s` 6,52 s (< 7,08); tokens médios 2808. Tudo igual ao CLAUDE.md.

`git status --short`: só `.plano/ESTADO.md` (já modificado antes) e este arquivo; nenhum arquivo do projeto alterado.
