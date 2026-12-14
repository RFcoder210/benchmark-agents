# T12 — Ligar os testes do analista ao hook testar-ao-editar

**Fase:** 5 — Análise real e documentação (entrega 5)
**Porte:** P
**Depende de:** T11
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
O hook `.claude/hooks/testar-ao-editar.py` roda, logo após cada edição, os testes sem modelo ligados ao arquivo editado. Ele ainda não conhece os módulos do analista (`fatos.py`, `redator.py`, `analisar.py`, `app_pages/analise.py`) e trata qualquer arquivo de `app_pages/` como da página Executar. Além disso, um teste listado no mapa que não exista seria reportado como falha. Esta tarefa liga os testes novos e torna o hook tolerante a teste ausente.

## Arquivos para ler
- `.claude/hooks/testar-ao-editar.py` (cabeçalho, `MAPA`, `testes_para`, `rodar`)

## O que fazer
1. No `MAPA`, acrescente: `fatos.py` → `testar_fatos.py`, `testar_redator.py`, `testar_analisar.py`, `testar_analise.py`; `redator.py` → `testar_redator.py`, `testar_analisar.py`, `testar_analise.py`; `analisar.py` → `testar_analisar.py`, `testar_analise.py`. Em `comparar_versoes.py`, acrescente `testar_fatos.py`; em `app.py`, `testar_analise.py`.
2. Em `testes_para`, para `app_pages/`: `executar.py` → `testar_executar.py`; `analise.py` → `testar_analise.py`; outro arquivo `.py` da pasta → `testar_executar.py` (comportamento antigo).
3. Antes de rodar, pule (sem acusar falha) testes que não existam na raiz.
4. Atualize a tabela do cabeçalho do hook com as novas ligações.

## Arquivos a criar ou alterar
- `.claude/hooks/testar-ao-editar.py`

## Critério de pronto (verificável)
- [ ] Simulação para `fatos.py` (ajuste a raiz se preciso): `R="$(pwd -W)"; echo "{\"tool_input\":{\"file_path\":\"$R/fatos.py\"},\"cwd\":\"$R\"}" | py -3 .claude/hooks/testar-ao-editar.py; echo "saida=$?"` → texto citando `testar_fatos.py`, `testar_redator.py`, `testar_analisar.py`, `testar_analise.py` e `saida=0`.
- [ ] A mesma simulação para `app_pages/analise.py` cita só `testar_analise.py`; para `app_pages/executar.py`, só `testar_executar.py`.
- [ ] Simulação com um mapa apontando para um teste inexistente (teste rápido feito à parte, sem deixar a alteração no arquivo) não acusa falha.

## Não alterar
- todos os `testar_*.py`
- `.claude/settings.json`
- `.claude/hooks/proteger-oculto.py`

## Cuidados
- O hook nunca pode rodar teste que chame o modelo (`COM_MODELO`); não acrescente `testar_classificador.py` a lugar nenhum.
- Cada simulação roda testes de verdade (até ~1 min); rode só as do critério.

## Resultado
(preenchido pelo executor ao terminar)
Hook atualizado: MAPA com fatos/redator/analisar (+ testar_fatos em comparar_versoes, testar_analise em app), MAPA_PAGINAS para app_pages/, teste ausente é pulado, tabela do cabeçalho atualizada. Simulações: fatos.py -> 4 testes, saída 0; app_pages/analise.py -> só testar_analise; app_pages/executar.py -> só testar_executar; mapa com teste inexistente (cópia no scratchpad) -> sem falha, saída 0.
