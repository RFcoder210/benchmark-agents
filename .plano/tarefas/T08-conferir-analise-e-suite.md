# T08 — Conferir a análise real e a suíte de testes sem modelo

**Fase:** 3 — Análise real e documentação
**Porte:** P
**Depende de:** T07
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
Na T07 o usuário gerou e avaliou uma nova análise real de `v15-repeticao` × `v15`. Esta tarefa confere, sem chamar o modelo, que o arquivo gravado está coerente com a régua oficial e com as verificações em Python, e que toda a suíte de testes sem modelo continua passando depois dos consertos. É a evidência para os critérios de conclusão.

## Arquivos para ler
- `.plano/tarefas/T07-usuario-analise-real.md` — seção Resultado (qual arquivo é a análise final avaliada).
- O arquivo de análise final em `resultados/analises/`.
- `comparar_versoes.py`, `redator.py` (`numeros_sem_lastro`, `afirmacoes_erradas_da_regua`), `analisar.py`.

## O que fazer
1. Rode `.venv/Scripts/python comparar_versoes.py v15 v15-repeticao` e monte, no Resultado, a tabela régua oficial × seção "Fatos" do arquivo (totais, ganhos, perdas, condições, decisão). Todos iguais, ou a divergência registrada em `.plano/PENDENCIAS.md`.
2. Recalcule as duas verificações sobre o texto do modelo gravado no arquivo (trecho entre `## Análise (redigida pelo modelo)` e `## Verificação dos números`), com `fatos.montar_fatos("v15-repeticao", "v15")`: `redator.numeros_sem_lastro(...)` e `redator.afirmacoes_erradas_da_regua(...)`. Compare com o que o arquivo registra. Diferença vira pendência.
3. Confira no arquivo: nenhuma linha de título `#` ou `##` dentro do trecho do modelo; nenhum decimal com ponto no trecho do modelo (`\d\.\d`) — se houver, anote (o modelo pode escrever com ponto; não é falha do Python, mas é informação para a T09).
4. Rode a suíte sem modelo (Git Bash, `export PYTHONIOENCODING=utf-8` antes) e registre a linha final e o código de saída de cada um: `testar_fatos.py`, `testar_redator.py`, `testar_analisar.py`, `testar_analise.py`, `testar_comparar.py`, `testar_regua.py`, `testar_trava_pagamento.py`, `testar_rotulo.py`, `testar_execucao.py`, `testar_processo.py`, `testar_executar.py`, `testar_dashboard.py` e, por último, `testar_mutacao.py` (demorado; esperado "Sobreviveram aos testes: 1/13" e "Sobreviveram: 0/10").
5. Confira que `resultados/resultados.csv` não mudou e que nenhum arquivo novo apareceu em `resultados/analises/` por causa dos testes.

## Arquivos a criar ou alterar
- `.plano/PENDENCIAS.md` (só se houver divergência)

## Critério de pronto (verificável)
- [ ] Tabela régua oficial × fatos no Resultado, sem divergência (ou divergência registrada em `.plano/PENDENCIAS.md`).
- [ ] Verificações recalculadas iguais às gravadas (ou divergência registrada).
- [ ] Linha final e código de saída de cada teste da lista no Resultado; todos com código 0 e "N/N" completos; `testar_mutacao.py` com 1/13 e 0/10.
- [ ] `git diff --stat resultados/resultados.csv` vazio e `git status --short resultados/` sem arquivos novos além dos da T07.

## Não alterar
- Todo o código e todos os testes (`*.py`), `resultados/*`. Esta tarefa só confere e registra.

## Cuidados
- Não chame o modelo; se algum teste exigir o Ollama ligado, registre e pule, sem ligar. `testar_classificador.py` usa o modelo e fica fora desta suíte.
- Não abra o conjunto oculto; não use rótulos `-oculto`.
- `testar_mutacao.py` altera arquivos temporariamente e os restaura; confira `git status` depois dele.

## Resultado
(preenchido pelo executor ao terminar: o que foi feito, arquivos alterados, evidência da verificação)
