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
