# T08 — Suíte sem modelo e conferência da análise nova

**Fase:** 3 — Integração e documentação
**Porte:** P
**Depende de:** T07
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
Um critério do objetivo é que todos os testes sem modelo continuem passando depois da terceira verificação do analista. Esta tarefa roda a suíte inteira e registra as contagens, que a T09 cita na documentação. Se a T07 gerou uma análise nova, confere também os fatos dela contra a régua oficial e recalcula as três verificações.

## Arquivos para ler
- `.plano/tarefas/T07-usuario-analise-real-opcional.md` — Resultado (dispensada ou caminho do arquivo novo).
- `.plano/tarefas/T05-consertar-alarmes-e-fixar-reais.md` e `T06-integrar-conferencia-casos.md` — Resultados (contagens esperadas de `testar_redator`, `testar_analisar` e `testar_analise`).

## O que fazer
1. Rode cada teste sem modelo (Git Bash, raiz do projeto, `export PYTHONIOENCODING=utf-8`) e anote a última linha e o código de saída: `testar_fatos.py`, `testar_redator.py`, `testar_analisar.py`, `testar_analise.py`, `testar_comparar.py`, `testar_regua.py`, `testar_trava_pagamento.py`, `testar_rotulo.py`, `testar_execucao.py`, `testar_processo.py`, `testar_executar.py`, `testar_dashboard.py` e, por último, `testar_mutacao.py` (demorado). **Não** rode `testar_classificador.py` (chama o modelo).
2. Se a T07 gerou análise nova: rode `.venv/Scripts/python comparar_versoes.py v15 v15-repeticao` e confira contra a seção "Fatos" do arquivo (totais, ganhos, perdas, decisão); recalcule `numeros_sem_lastro`, `afirmacoes_erradas_da_regua` e `afirmacoes_erradas_sobre_casos` sobre o texto do modelo do arquivo e compare com o que o arquivo registra. Diferença explicada por um conserto posterior não é pendência; diferença sem explicação vai para `.plano/PENDENCIAS.md`. Se a T07 foi dispensada, registre "sem análise nova".
3. Confira que nada em `resultados/` mudou além do arquivo da T07 (se houver).

## Arquivos a criar ou alterar
- Nenhum arquivo de código; só esta tarefa (Resultado) e, se preciso, `.plano/PENDENCIAS.md`.

## Critério de pronto (verificável)
- [ ] O Resultado traz uma linha por teste com a contagem e o código de saída; todos com código 0 (valores de referência de 16/12/2026: fatos 67/67; comparar "Total: 44/45 execuções corretas"; regua 11/11; trava_pagamento "Tudo certo."; rotulo 25/25; execucao 15/15; processo 13/13; executar 36/36 sem Ollama ou 39/39 com; dashboard 43/43; redator, analisar e analise com as contagens do fim da T06).
- [ ] `git diff --stat resultados/resultados.csv` vazio.
- [ ] Se houve análise nova: o Resultado traz a conferência contra `comparar_versoes.py` e as três verificações recalculadas.

## Não alterar
- Todo o código e os testes (`*.py`), `resultados/` inteiro.

## Cuidados
- Um teste que falhe é pendência (registre em `.plano/PENDENCIAS.md` e declare PENDENTE); não conserte nesta tarefa.
- Não abrir o conjunto oculto; não chamar o modelo.

## Resultado
CONCLUIDA em 23/12/2026. Modelo não chamado; sem commit.

Acréscimo pedido pelo orquestrador (exceção ao "Não alterar"): em `testar_redator.py`, 3 linhas novas depois dos imports (comentário, `sys.stdout.reconfigure(encoding="utf-8")` e linha em branco); `sys` já era importado. Nenhuma outra linha de código mudou.

Suítes rodadas em paralelo (`PYTHONIOENCODING=utf-8`, menos o redator), saída redirecionada:

| Teste | Contagem | Código |
|---|---|---|
| testar_fatos | 67/67 | 0 |
| testar_redator | 163/163 (sem `PYTHONIOENCODING`, após o acréscimo) | 0 |
| testar_analisar | 51/51 | 0 |
| testar_analise | 46/46 | 0 |
| testar_comparar | Total: 44/45 execuções corretas | 0 |
| testar_regua | 11/11 | 0 |
| testar_trava_pagamento | Tudo certo. | 0 |
| testar_rotulo | 25/25 | 0 |
| testar_execucao | 15/15 | 0 |
| testar_processo | 13/13 | 0 |
| testar_executar | 36/36 (sem Ollama) | 0 |
| testar_dashboard | 43/43 | 0 |
| testar_mutacao (Partes A e B) | B1: 1/13 sobrevive (o mutante equivalente, conhecido desde 30/10); B2: 0/10 | 0 |

Tentativa 1 — inserção por `sed` com padrão `\r$` — o `sed` do Git Bash descarta o CR: nada foi inserido (só os finais de linha mudaram) e `testar_redator` saiu com código 1 (`UnicodeEncodeError`). Refeito em Python, mantendo CRLF: código 0.

Análise da T07 (`analise_v15-repeticao_vs_v15_2026-12-23_134211.md`):
- `comparar_versoes.py v15 v15-repeticao`: 44/45 nas duas, ganhos 0, perdas 0, MANTER v15, C08 sensível (2/3). Igual à seção "Fatos".
- Recalculado sobre o texto do modelo: 12 números citados, 0 sem lastro; régua 0 acusações; casos 0 acusações. Igual ao que o arquivo registra.

`git diff --stat resultados/resultados.csv` vazio; `git status --short --untracked-files=all resultados/` vazio. Sem pendências.
