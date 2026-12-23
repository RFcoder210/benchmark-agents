# T09 — Documentar a nova verificação no README e no CLAUDE.md

**Fase:** 3 — Integração e documentação
**Porte:** P
**Depende de:** T08
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
O README é a vitrine do projeto para o portfólio, e o CLAUDE.md guarda os fatos duradouros para as próximas sessões. Os dois dizem hoje que "afirmações fora da régua (como 'N casos estáveis') ainda não são conferidas". Com a terceira verificação (T01–T06), conferida nas análises gravadas (T04–T05) e na suíte (T08), os dois documentos precisam refletir o estado atual e os limites novos.

## Arquivos para ler
- `README.md` — seção "## Agente analista do eval" (por volta da linha 108), em especial o parágrafo "**Limites que permanecem.**".
- `CLAUDE.md` — seção 4: o item longo do "Estado atual" (menciona o objetivo de `.plano/` e as contagens de testes) e o item "**Agente analista do eval**".
- Os Resultados de `.plano/tarefas/T01` a `T08` (quem escreveu a função, vereditos e consertos da T04/T05, análise da T07, contagens da T08).

## O que fazer
1. `README.md`, seção "Agente analista do eval":
   - acrescente um parágrafo sobre a terceira verificação, `afirmacoes_erradas_sobre_casos()`: confere as contagens ligadas a uma situação (estáveis ✓, estáveis ✗, sensíveis, casos que mudaram, ganhos, perdas) e a situação de um caso citado pelo código; liga cada número à palavra mais próxima; aceita o valor da versão ou da base; lista as erradas numa seção própria do arquivo e na página; informa, não bloqueia;
   - registre a conferência nas 6 análises gravadas (quantas acusações, quantas verdadeiras, quantos alarmes falsos consertados) e, se houve, a análise real da T07 (data, nota);
   - atualize "Limites que permanecem": retire a frase de que "N casos estáveis" não é conferido e registre os limites da nova verificação (números por extenso além de "nenhum", "não houve" e "todos os casos" não são lidos; frase negada sobre um caso não é julgada; a palavra mais próxima pode não ser a certa; um valor que bate com a base passa mesmo se a frase falar da versão; ganho ou perda de um caso citado não é conferido).
   - Linguagem formal, didática, em português; datas em DD/MM/AAAA; sem emojis.
2. `CLAUDE.md`, seção 4: no item "Agente analista do eval", acrescente a terceira verificação (nome da função, quem a escreveu, partes prontas, seção "Verificação das afirmações sobre os casos", vereditos da T04, consertos da T05, contagens de testes ao fim da T08, limites) e troque a frase sobre "afirmações fora da régua". No item longo do "Estado atual", atualize as contagens de `testar_redator.py`, `testar_analisar.py` e `testar_analise.py` e a menção ao objetivo de `.plano/` (objetivo de 16/12/2026, "conferência das afirmações sobre os casos", com o estado ao fim da T09).
3. Não crie arquivos de documentação novos.

## Arquivos a criar ou alterar
- `README.md`
- `CLAUDE.md`

## Critério de pronto (verificável)
- [ ] `grep -n "afirmacoes_erradas_sobre_casos" README.md CLAUDE.md` encontra as duas menções.
- [ ] `grep -n "ainda não são conferidas" README.md` não encontra a frase antiga sobre "N casos estáveis".
- [ ] As contagens de verificações citadas no CLAUDE.md são iguais às do Resultado da T08 (conferência registrada no Resultado).
- [ ] `git status --short` mostra só `README.md` e `CLAUDE.md` (além de `.plano/`).

## Não alterar
- Código e testes (`*.py`), `resultados/*`, `contexto-benchmark-agentes.md`, `especificacao-agente.md`, `docs/historico-versoes.md`.

## Cuidados
- Não citar o conteúdo do conjunto oculto.
- Manter o tom do README (leitores do portfólio) e do CLAUDE.md (fatos objetivos para a próxima sessão).
- Não mexer em outras seções do CLAUDE.md além das do analista e da menção ao objetivo de `.plano/`.

## Resultado
CONCLUIDA em 23/12/2026. Modelo não chamado; sem commit; `.claude/` não mexido por esta tarefa.

- `README.md`: na seção do analista, parágrafos sobre a terceira verificação, a conferência nas 6 análises (2 acusações, 2 verdadeiras, 0 alarmes falsos) e a análise da T07 (nota 5; texto idêntico ao de 14/12, não testa texto inédito); "Limites que permanecem" reescrito.
- `CLAUDE.md` (seção 4): item do analista com a terceira verificação; contagens atualizadas e objetivo de `.plano/` (falta só a T10). A linha histórica "Contagens ao fim da T08" do plano anterior (105/43/43) foi retirada para não se confundir com a T08 atual. O 39 do `testar_executar.py` não foi alterado.

Evidência:
- `grep -n afirmacoes_erradas_sobre_casos README.md CLAUDE.md`: README.md linha 120 e CLAUDE.md linha 39.
- `grep -c "ainda não são conferidas" README.md CLAUDE.md`: 0 e 0.
- Contagens no CLAUDE.md: fatos 67, redator 163, analisar 51, analise 46, iguais às do Resultado da T08.
- `git status --short`: desta tarefa, só `README.md` e `CLAUDE.md`; os 6 arquivos de `.claude/` já estavam modificados antes.
