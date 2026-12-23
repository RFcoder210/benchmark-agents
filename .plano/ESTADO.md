# Estado — Conferência das afirmações sobre os casos (agente analista do eval)

Diagnóstico feito em 16/12/2026, a partir de `.plano/OBJETIVO.md` (aprovado pelo usuário em 16/12/2026), do código atual e do plano anterior (arquivado em `.plano/historico/2026-12-consertos-analista/`; referência de formato e de lições).

**Plano aprovado pelo usuário em 17/12/2026**, com as decisões de desenho propostas (ligação por proximidade de até 5 palavras; "nenhum"/"não houve" = 0 e "todos os casos" = total; contagem aceita se bater com a versão ou com a base, registrada como limite; executor escreve as partes de apoio e o usuário o centro da função na T03).

## O que já existe e funciona
- **Analista completo e consertado** (08/12 e 14–16/12/2026): `fatos.py` (fatos sem modelo; cada caso de `fatos["comparacao"]["casos"]` tem `caso`, `base`, `nova`, `situacao_base`, `situacao_nova` e `mudou`; listas `ganhos` e `perdas`), `redator.py` (`fatos_em_texto()`, `PROMPT_ANALISTA`, `numeros_sem_lastro()`, e a conferência da régua: `VERBOS_JULGAMENTO`, `PALAVRAS_CONDICAO`, `EXCECAO`, `frases_do_texto()`, `condicao_citada()`, `situacao_das_condicoes()`, `tem_negacao()`, `afirmacoes_erradas_da_regua()`), `analisar.py` (`montar_markdown(fatos, redacao, sem_lastro, versao_ollama, regua_errada)`, seção "## Verificação das afirmações sobre a régua") e a página `app_pages/analise.py` (`st.warning`/`st.success` para números e régua).
- **Testes sem modelo passando hoje (16/12/2026, conferido nesta análise):** `testar_fatos.py` 67/67, `testar_redator.py` 105/105, `testar_analisar.py` 43/43, `testar_analise.py` 43/43. O hook `testar-ao-editar.py` já liga `redator.py` -> `testar_redator/analisar/analise` e `analisar.py` -> `testar_analisar/analise`; nenhum arquivo de teste novo será criado, então o hook não muda.
- **Seis análises gravadas** em `resultados/analises/` (registro histórico, só leitura): `..._2026-12-06_193459` (gerada com `--sem-modelo`, sem texto do modelo), `..._2026-12-08_174959`, `..._180114`, `..._182005`, `..._183716` e `..._2026-12-14_124034`. O texto do modelo fica entre `## Análise (redigida pelo modelo)` e `## Verificação dos números` (ou `## Como foi gerada`, no arquivo de 06/12).
- **Fatos reais `v15-repeticao` × `v15`** (iguais nos dois lados): 14 estáveis ✓ (todos menos o C08), 0 estáveis ✗, 1 sensível (C08), 0 casos que mudaram, 15 que não mudaram, 0 ganhos, 0 perdas.
- Ambiente pronto (Python 3.14, `.venv`, Ollama 0.40.4 portátil com `qwen3:4b-instruct`). Nada a instalar.

## O que falta
1. **Terceira verificação** em `redator.py`: `afirmacoes_erradas_sobre_casos(texto, fatos)`, no estilo da conferência da régua (por palavras, só informa). Confere (a) contagens ligadas a uma situação (estáveis ✓, estáveis ✗, estáveis sem qualificador, sensíveis, casos que mudaram / não mudaram, ganhos, perdas) e (b) a situação de um caso citado pelo código (`C01`…`C15`).
2. **Conferência nas 6 análises gravadas**, sem modelo, com o veredito do usuário (verdadeira ou alarme falso) e o conserto dos alarmes falsos.
3. **Integração** no arquivo do `analisar.py` (seção própria) e na página "Análise", sem bloquear a gravação.
4. Suíte sem modelo inteira passando; README e CLAUDE.md atualizados. Opcional: nova análise real.

## Decisões de desenho (detalhes no PLANO.md)
- **Pares item → situação por proximidade.** Um trecho pode ter várias afirmações ("14 estáveis, 1 sensível (C08)"), então cada número ou código de caso é ligado à palavra de situação mais próxima (no máximo 5 palavras entre eles). Expressões compostas vêm antes das simples ("ganho de casos estáveis" é ganho, não "estáveis").
- **Quantificadores** contam como número: "nenhum/nenhuma" e "não houve" = 0; "todos os casos" / "todos os N casos" = total de casos. Números de frações (44/45), decimais (7,08) e rótulos (v15) são ignorados.
- **Versão ou base:** uma contagem ou situação é aceita se bater com a versão **ou** com a base (simplificação para não acusar frases que falam da base; limite documentado).
- **Divisão de papéis:** o executor escreve as partes prontas (listas de palavras, `pares_no_trecho()`, contagens e textos do "fato"); o **usuário** escreve o coração, `afirmacoes_erradas_sobre_casos()` (ou pede à sessão, que explica linha a linha), como na T05 do plano anterior.
- **Prévia nas análises reais** (validação provisória do roteiro, a confirmar pelo usuário na T04): 06/12 -> 0; 174959 -> 1 ("Todos os 15 casos que foram testados permaneceram estáveis"); 180114 -> 0; 182005 -> 1 ("Todos os casos permaneceram estáveis"); 183716 -> 0; 14/12 -> 0.

## Riscos
- **Falso positivo por proximidade** (número ligado à palavra errada): os testes da T01 fixam os casos difíceis vistos nas análises reais ("Não houve ganho de casos estáveis (valor 0)", "condições cumpridas exceto a de ganhos", "44/45 casos e 987 foram perdidos"); a T04 traz o veredito do usuário e a T05 conserta.
- **Testes do painel existentes** usam textos falsos com números ("44/45 casos e 987 foram perdidos"; "43/45, contra 44/45"): a lista de palavras não pode incluir "perdid", e a seção nova não pode trazer "44"/"45" nesses textos; está nos Cuidados da T01 e da T06.
- **Testes que falham de propósito** entre a T02 e a T03 (esqueleto antes da parte do usuário): o hook mostrará FALHA nessas verificações; é esperado.
- **Modelo de 4B e prompt**: nenhuma tarefa altera o `PROMPT_ANALISTA` nem o `agente.py`.
- **Conjunto oculto**: nenhuma tarefa lê `casos/casos_ocultos.json` nem rótulos `-oculto`; o lacre de `fatos.py` não muda.
- **Git no OneDrive**: commits e push com `git -c windows.appendAtomically=false ...` (decisão de 14/12/2026).

## Tarefas

| ID | Título | Porte | Executor | Revisão | Status | Depende de |
|---|---|---|---|---|---|---|
| T01 | Partes prontas da conferência dos casos (palavras, pares, contagens) | M | executor-tarefa | nenhuma | CONCLUIDA | nenhuma |
| T02 | Esqueleto e testes de afirmacoes_erradas_sobre_casos() | P | executor-tarefa | nenhuma | CONCLUIDA | T01 |
| T03 | (U) AGUARDA USUÁRIO: escrever afirmacoes_erradas_sobre_casos() | P | sessão (a pedido do usuário) | nenhuma | CONCLUIDA | T02 |
| T04 | (U) AGUARDA USUÁRIO: conferir as acusações nas 6 análises gravadas | P | usuário | nenhuma | CONCLUIDA | T03 |
| T05 | Consertar alarmes falsos e fixar as análises reais nos testes | M | executor-tarefa | nenhuma | CONCLUIDA | T04 |
| T06 | Conferência dos casos no analisar.py e na página Análise | M | executor-tarefa | nenhuma | CONCLUIDA | T05 |
| T07 | (U) AGUARDA USUÁRIO, opcional: nova análise real com o Ollama 0.40.4 | P | usuário | nenhuma | CONCLUIDA | T06 |
| T08 | Suíte sem modelo e conferência da análise nova | P | executor-tarefa | nenhuma | CONCLUIDA | T07 |
| T09 | Documentar a nova verificação no README e no CLAUDE.md | P | executor-tarefa | nenhuma | CONCLUIDA | T08 |
| T10 | (U) AGUARDA USUÁRIO: conferir os critérios de conclusão | P | usuário | nenhuma | AGUARDA USUÁRIO | T09 |
