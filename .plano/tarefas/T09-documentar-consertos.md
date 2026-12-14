# T09 — Documentar os consertos no README e no CLAUDE.md

**Fase:** 3 — Análise real e documentação
**Porte:** P
**Depende de:** T08
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
O README é a vitrine do projeto para o portfólio, e o CLAUDE.md guarda os fatos duradouros para as próximas sessões. A seção "Agente analista do eval" do README ainda diz que a verificação só confere números e que restou uma frase falsa sobre a régua. Depois dos consertos (T01 a T06) e da nova análise real (T07, conferida na T08), os dois documentos precisam refletir o estado atual.

## Arquivos para ler
- `README.md` — seção "## Agente analista do eval" (por volta da linha 108), a seção de testes (por volta da linha 150) e a tabela de arquivos.
- `CLAUDE.md` — seção 4, itens sobre o agente analista (o item longo do "Estado atual" e o item "Agente analista do eval").
- Os Resultados de `.plano/tarefas/T01` a `T08` (números de verificações, nota do usuário, arquivo da análise final, mudanças de prompt se houver).

## O que fazer
1. `README.md`, seção "Agente analista do eval":
   - acrescente que o Python agora envia ao modelo a situação de cada caso (estáveis ✓, estáveis ✗, sensíveis, com a lista dos sensíveis), os decimais com vírgula e rebaixa os títulos do modelo para `###`;
   - descreva a segunda verificação: `afirmacoes_erradas_da_regua()` confere as frases sobre as condições da régua e a decisão (APROVAR/MANTER) e as lista numa seção própria do arquivo e na página; informa, não bloqueia;
   - registre a nova análise real (data, nota do usuário, números citados e sem lastro, afirmações acusadas) e atualize o parágrafo que dizia que restavam frases falsas sobre a régua;
   - registre os limites: a conferência da régua é por palavras (trecho com duas condições ou sinônimos fora da lista podem passar); afirmações fora da régua (como "N casos estáveis") ainda não são conferidas, só passaram a ter o fato correto nos dados enviados.
   - Linguagem formal, didática, em português; datas em DD/MM/AAAA.
2. `CLAUDE.md`, seção 4: atualize o item "Agente analista do eval" (consertos de dezembro, nova verificação, quantidade de verificações de cada teste ao fim da T08, nova análise real e nota, limites) e a contagem de testes citada no item longo do "Estado atual" (`testar_redator.py`, `testar_analisar.py`, `testar_analise.py`). Se o prompt mudou na T07, registre a mudança. Retire das "Sugestões em aberto (T10)" as que foram feitas.
3. Não crie arquivos de documentação novos.

## Arquivos a criar ou alterar
- `README.md`
- `CLAUDE.md`

## Critério de pronto (verificável)
- [ ] `grep -n "afirmacoes_erradas_da_regua" README.md CLAUDE.md` encontra as duas menções.
- [ ] `grep -n "sensíve" README.md` encontra a menção aos casos sensíveis enviados ao modelo.
- [ ] As contagens de verificações citadas no CLAUDE.md são iguais às do Resultado da T08 (conferência manual registrada no Resultado).
- [ ] `git diff --stat` mostra só `README.md` e `CLAUDE.md` (além de `.plano/`).

## Não alterar
- Código e testes (`*.py`), `resultados/*`, `contexto-benchmark-agentes.md`, `especificacao-agente.md`, `docs/historico-versoes.md`.

## Cuidados
- Não citar o conteúdo do conjunto oculto.
- Manter o tom do README (para leitores do portfólio) e do CLAUDE.md (fatos objetivos para a próxima sessão); sem emojis.
- Não mexer em outras seções do CLAUDE.md além das do analista.

## Resultado
(preenchido pelo executor ao terminar: o que foi feito, arquivos alterados, evidência da verificação)

Feito (14/12/2026): README (seção do analista: consertos, segunda análise real, limites; parágrafo das frases falsas atualizado) e CLAUDE.md (item "Agente analista do eval" com consertos, EXCECAO/situacao_das_condicoes, nova análise e limites; contagens 105/43/43 nos dois itens; sugestões da T10 marcadas como feitas).
Conferência manual: contagens do CLAUDE.md (testar_fatos 67, redator 105, analisar 43, analise 43) iguais ao Resultado da T08. grep afirmacoes_erradas_da_regua: 1 linha em cada arquivo; grep "sensíve" no README acha a menção. git diff --stat: só README.md, CLAUDE.md e .plano/.
