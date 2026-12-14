# T13 — Documentar o analista no README e no CLAUDE.md

**Fase:** 5 — Análise real e documentação (entrega 5)
**Porte:** P
**Depende de:** T12
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
O analista do eval está pronto: `fatos.py` (Python calcula), `redator.py` (o modelo redige, com verificação de números), `analisar.py` (Markdown em `resultados/analises/`) e a página "Análise" no painel; a primeira análise real (`v15-repeticao` × `v15`) foi avaliada pelo usuário (T10) e conferida (T11). O `README.md` é a vitrine do projeto para o portfólio; o `CLAUDE.md` guarda os fatos duradouros para as próximas sessões.

## Arquivos para ler
- `README.md`: seções "Como rodar" (linha ~118) e "Estrutura" (linha ~176); estilo e tom
- `CLAUDE.md`: seção 4, parágrafo do "App pessoal" e parágrafo "Benchmark"
- Seções Resultado da T10 e da T11 (números e avaliação reais)

## O que fazer
1. `README.md`:
   - Nova seção curta "Agente analista do eval" (antes de "Limites" ou de "Como rodar"): arquitetura "Python calcula, o modelo redige", por que (números testáveis; o modelo só escreve), a verificação de números ("o analista também é avaliado") e o resultado da primeira análise real (da T10/T11, com os números e a avaliação do usuário), sem exagero.
   - "Como rodar": `.venv\Scripts\python analisar.py --versao v15-repeticao --base v15` (com o Ollama ligado) e `--sem-modelo`; os testes novos (`testar_fatos.py`, `testar_redator.py`, `testar_analisar.py`, `testar_analise.py`) na lista sem modelo.
   - "Estrutura": linhas para `fatos.py`, `redator.py`, `analisar.py`, `app_pages/analise.py`, `resultados/analises/`.
   - Aviso: não gerar análises com uma execução do benchmark em andamento.
2. `CLAUDE.md`, seção 4: um item "**Agente analista do eval** (concluído em DD/MM/AAAA)" com: módulos e quem escreveu as partes centrais (T03, T06), contrato de `montar_fatos`, lacre do oculto (filtro na leitura + testes), `BASE_OFICIAL` em `fatos.py` (atualizar junto do `HISTORICO` ao aprovar versão), pasta `resultados/analises/` versionada, testes sem modelo e contagens, regra "nos testes do painel, redator sempre falso", resultado da análise real. Acrescente a página "Análise" no parágrafo do app pessoal e os novos mapeamentos no parágrafo das automações (hook `testar-ao-editar`). Use a data do sistema em DD/MM/AAAA.
3. Releia os números citados contra o CSV, `comparar_versoes.py` e os Resultados da T10/T11.

## Arquivos a criar ou alterar
- `README.md`
- `CLAUDE.md`

## Critério de pronto (verificável)
- [ ] `grep -n "analisar.py" README.md CLAUDE.md` encontra o uso nos dois arquivos; `grep -n "testar_fatos.py" README.md` encontra a linha em "Como rodar".
- [ ] `grep -n "resultados/analises" README.md CLAUDE.md` encontra os dois.
- [ ] Todo número novo no texto tem origem citada no Resultado (CSV, régua ou T10/T11).

## Não alterar
- `resultados/resultados.csv`
- `resultados/analises/`
- `fatos.py`
- `redator.py`
- `analisar.py`

## Cuidados
- Não mexer nas seções pessoais do README ("O que aprendi", "Como este projeto foi construído") além de, no máximo, uma frase factual; o texto pessoal é do usuário.
- Não reescrever o resto do CLAUDE.md; só acrescentar.
- Nunca citar o conteúdo do conjunto oculto.

## Resultado
**CONCLUIDA em 08/12/2026.** README.md: nova seção "Agente analista do eval" (antes de "Limites"), "Como rodar" (4 testes novos e `analisar.py ... --sem-modelo`; painel com 3 páginas) e "Estrutura" (fatos, redator, analisar, página Análise, testes, `resultados/analises/`). CLAUDE.md: item "Agente analista do eval", página "Análise" no parágrafo do app e mapeamentos do hook `testar-ao-editar` (T12). Números citados (44/45 x 44/45, 0 ganhos, 0 perdas, 12 números, 0 sem lastro, nota 5, 67/34/32/38 verificações) conferidos nos Resultados da T10/T11. Greps do critério de pronto encontram `analisar.py`, `testar_fatos.py` e `resultados/analises` nos arquivos pedidos. Nenhum arquivo de "Não alterar" tocado.
