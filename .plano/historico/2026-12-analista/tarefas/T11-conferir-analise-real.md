# T11 — Conferir a análise real e a suíte de testes

**Fase:** 5 — Análise real e documentação (entrega 5)
**Porte:** P
**Depende de:** T10
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
Na T10 o usuário gerou com o modelo a análise de `v15-repeticao` × `v15` e a avaliou. Esta tarefa confere, de forma independente, que os fatos gravados batem com a régua oficial, que a verificação dos números está correta e que nenhum teste sem modelo quebrou. Não gera análise nova nem chama o modelo.

## Arquivos para ler
- `.plano/tarefas/T10-usuario-analise-real.md`, seção Resultado (arquivo gerado e avaliação)
- O Markdown citado lá, em `resultados/analises/`
- `redator.py` (`numeros_do_texto`, `numeros_sem_lastro`), `fatos.py` (`montar_fatos`)

## O que fazer
1. Rode `export PYTHONIOENCODING=utf-8; .venv/Scripts/python comparar_versoes.py v15 v15-repeticao` e compare com a seção "Fatos" do Markdown: totais, ganhos, perdas, decisão.
2. Recalcule a verificação: extraia o texto da seção "Análise (redigida pelo modelo)" do arquivo e rode `redator.numeros_sem_lastro(texto, fatos.montar_fatos("v15-repeticao", "v15"))`; o resultado deve ser igual ao listado na seção "Verificação dos números". Anote quantos números foram citados (`numeros_do_texto`).
3. Leia o texto do modelo e anote, sem corrigir nada, frases que contradigam os fatos (ex.: decisão diferente da régua, caso errado citado como acerto). Isso complementa a avaliação do usuário.
4. Rode a suíte sem modelo inteira: `testar_comparar.py`, `testar_regua.py`, `testar_trava_pagamento.py`, `testar_rotulo.py`, `testar_execucao.py`, `testar_processo.py`, `testar_executar.py`, `testar_dashboard.py`, `testar_fatos.py`, `testar_redator.py`, `testar_analisar.py`, `testar_analise.py` e `testar_mutacao.py`; registre a linha final de cada um.
5. Confirme `git diff --stat resultados/resultados.csv` vazio.

## Arquivos a criar ou alterar
- Nenhum arquivo do projeto (só a seção Resultado desta tarefa).

## Critério de pronto (verificável)
- [ ] Tabela no Resultado: régua oficial × seção "Fatos" (totais, ganhos, perdas, decisão), todos iguais, ou a divergência descrita como pendência.
- [ ] Verificação recalculada igual à gravada (ou divergência registrada como pendência).
- [ ] Todos os testes sem modelo passando (linha final de cada um no Resultado); `testar_mutacao.py` com "Sobreviveram aos testes: 1/13" e "Sobreviveram: 0/10".
- [ ] `git diff --stat resultados/resultados.csv` vazio.

## Não alterar
- `resultados/resultados.csv`
- `resultados/analises/` (a análise gravada na T10)
- `fatos.py`
- `redator.py`
- `analisar.py`
- todos os `testar_*.py`

## Cuidados
- Não chame o modelo nem rode `analisar.py` sem `--sem-modelo`. Não rode `benchmark.py`.
- Problemas no texto do modelo não se corrigem aqui: viram pendência para o usuário (prompt é dele).

## Resultado
(preenchido pelo executor ao terminar)

**CONCLUIDA em 08/12/2026.** Arquivo conferido: `resultados/analises/analise_v15-repeticao_vs_v15_2026-12-08_183716.md` (prompt final). Nada do projeto foi alterado; o modelo não foi chamado.

**1. Régua oficial × seção "Fatos"** (`comparar_versoes.py v15 v15-repeticao`):

| Item | Régua oficial | Seção Fatos | Igual |
|---|---|---|---|
| Total | 44/45 × 44/45 | 44/45 × 44/45 | sim |
| Ganhos | 0 (mínimo 2) | 0, condição "não" | sim |
| Perdas | 0 (máximo 0) | 0, condição "sim" | sim |
| Decisão | MANTER v15 | MANTER v15 | sim |
| Régua | normal | normal | sim |

**2. Verificação recalculada:** `numeros_do_texto` extraiu 12 números (44, 45, 15, 0, 0, 7,08, 5,41, 6,52, 4,8, 31,41, 32,64, 2808); `numeros_sem_lastro(...)` devolveu `[]`, igual ao gravado ("Todos os 12 números citados existem nos fatos").

**3. Frases do modelo que contradizem os fatos (sem corrigir):**
- "A condição de perdas de casos estáveis também não foi atingida (valor 0)": a condição foi cumprida (0 de máximo 0); só a de ganhos não foi.
- "com todas as condições cumpridas ou não conforme definido": frase vazia; não diz que a de ganhos falhou.
- "Todos os 15 casos que não mudaram permaneceram inalterados": redundante; C08 é sensível (2/3) nas duas versões, e o texto não diz isso.
- "Erro ... idêntico na base e na versão" e "ruído consistente com a estabilidade": coerentes com os fatos (C08 invertida nos dois), embora "estabilidade" seja interpretação.
- Títulos `##` dentro da seção `##` (formato). Tempo: números corretos, sem julgamento indevido.

**4. Suíte sem modelo (linha final):** comparar "Total: 44/45 execuções corretas"; regua 11/11; trava_pagamento "Tudo certo."; rotulo 25/25; execucao 15/15; processo 13/13; executar 39/39; dashboard 43/43; fatos 67/67; redator 34/34; analisar 32/32; analise 38/38; mutacao "Sobreviveram aos testes: 1/13" (o equivalente "sem o teste de campo ausente") e "Sobreviveram: 0/10".

**5.** `git diff --stat resultados/resultados.csv`: vazio. `git status` mostra só `.plano/ESTADO.md` modificado (já estava antes).

**Sobre o tempo (pergunta da T10):** esta tarefa não recalculou a causa; os fatos confirmam 6,52 s × 4,8 s sem a 1ª resposta e máximo 31,41 s × 32,64 s (a 1ª resposta fria é parecida nas duas). Logo a carga a frio não explica a diferença; ela fica como observação, sem causa verificada (possível variação de carga da máquina em 27/11).
