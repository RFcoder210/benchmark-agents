# Estado — Consertos do agente analista do eval

Diagnóstico feito em 14/12/2026, a partir de `.plano/OBJETIVO.md`, do código atual e do plano anterior (arquivado em `.plano/historico/2026-12-analista/`; os Resultados da T10 e da T14 de lá descrevem os quatro pontos fracos).

## O que já existe e funciona
- **Analista completo desde 08/12/2026**: `fatos.py` (fatos sem modelo, lacre do oculto), `redator.py` (`fatos_em_texto()`, `PROMPT_ANALISTA`, `numeros_do_texto()`, `numeros_sem_lastro()`, `numeros_permitidos()`, `chamar_modelo()`, `redigir()`), `analisar.py` (linha de comando; `montar_markdown()` e `gravar_analise()`) e a página `app_pages/analise.py` (gera com o modelo, verifica os números, grava).
- **Testes sem modelo passando hoje (14/12/2026, conferido)**: `testar_fatos.py` 67/67, `testar_redator.py` 34/34, `testar_analisar.py` 32/32, `testar_analise.py` 38/38. O hook `testar-ao-editar.py` já liga `redator.py` -> `testar_redator/analisar/analise` e `analisar.py` -> `testar_analisar/analise`; como nenhum arquivo de teste novo será criado, o hook não precisa mudar.
- **Quatro análises reais de 08/12/2026** em `resultados/analises/` (`..._174959`, `..._180114`, `..._182005`, `..._183716`), com o texto do modelo. Servem de dados de teste reais para a conferência da régua: a 2ª e a 4ª (idênticas) contêm a frase falsa "A condição de perdas de casos estáveis também não foi atingida (valor 0)".
- Ambiente pronto (Python 3.14, `.venv`, Ollama 0.40.4 portátil com `qwen3:4b-instruct`). Nada a instalar.

## O que falta (os quatro pontos do objetivo)
1. **Casos sensíveis**: `fatos_em_texto()` só diz "Casos que não mudaram: 15"; não diz quais casos são estáveis ✓, estáveis ✗ ou sensíveis. Os dados já estão em `fatos["comparacao"]["casos"]` (`situacao_base`, `situacao_nova`); a mudança é só em `redator.py`.
2. **Títulos**: o modelo devolve `## Resumo` etc., que ficam no mesmo nível de `## Análise (redigida pelo modelo)` no arquivo, e a página mostra o texto cru com `st.markdown`. Decisão de desenho: rebaixar dentro de `redator.redigir()`, que é usado tanto por `analisar.py` quanto pela página; assim as duas saídas ficam corretas com uma só mudança.
3. **Decimais**: `_linhas_resumo()` em `redator.py` escreve `tempo_medio_s` etc. com ponto (e `None` vira "None"). `numeros_permitidos()` já aceita vírgula (troca por ponto), então a verificação continua valendo; falta formatar e provar por teste.
4. **Afirmações sobre a régua**: `numeros_sem_lastro()` só confere números. Decisão de desenho (justificada no PLANO.md): **conferência em Python**, sem mexer no prompt — uma função nova em `redator.py` divide o texto em trechos, reconhece os que julgam uma condição ("cumprida", "atingida"...) ou a decisão ("APROVAR", "MANTER", "aprovada") e compara com `fatos["comparacao"]`. O resultado aparece numa seção nova do arquivo e na página, informando (não bloqueando), como a verificação dos números.
5. Nova análise real com o modelo, avaliada pelo usuário; documentação.

## Riscos
- **Gangorra no prompt** (lição de 08/12/2026): nenhuma tarefa de código altera o `PROMPT_ANALISTA`. Mudanças no prompt só na T07, uma por geração, medidas e decididas pelo usuário.
- **Vírgula decimal confundindo a extração de números**: um número seguido de vírgula sem espaço ("44,45") seria lido como decimal. `fatos_em_texto()` sempre separa listas com ", " (vírgula e espaço); a T02 testa que o conjunto de números permitidos não muda.
- **Conferência da régua por palavras é heurística**: pode deixar passar frases ambíguas (duas condições no mesmo trecho, ironias, sinônimos fora da lista). O critério pede só que a frase falsa conhecida seja detectada e que as frases corretas das análises reais não sejam acusadas; os limites ficam documentados (T09).
- **Testes que falham de propósito** entre a T04 e a T05 (esqueleto antes da parte do usuário): o hook mostrará FALHA nessas verificações; é esperado e está escrito nas tarefas.
- **Testes do painel contando avisos**: a T06 acrescenta `st.success`/`st.warning` na página; verificações existentes não podem ser enfraquecidas.
- **Análise real com o benchmark rodando** distorce o tempo medido: a T07 confere que nenhuma execução está em andamento.
- **Conjunto oculto**: nenhuma tarefa lê `casos/casos_ocultos.json` nem rótulos `-oculto`; o lacre de `fatos.py` não muda.

## Tarefas

| ID | Título | Porte | Executor | Revisão | Status | Depende de |
|---|---|---|---|---|---|---|
| T01 | Casos sensíveis e estáveis em fatos_em_texto() | P | executor-tarefa | nenhuma | CONCLUIDA | nenhuma |
| T02 | Decimais com vírgula nos fatos enviados ao modelo | P | executor-tarefa | nenhuma | CONCLUIDA | T01 |
| T03 | Rebaixar os títulos do modelo para ### | M | executor-tarefa | nenhuma | CONCLUIDA | T02 |
| T04 | Teste e esqueleto da conferência das afirmações sobre a régua | M | executor-tarefa | nenhuma | CONCLUIDA | T03 |
| T05 | (U) AGUARDA USUÁRIO: escrever afirmacoes_erradas_da_regua() | P | usuário | nenhuma | CONCLUIDA | T04 |
| T06 | Conferência da régua no analisar.py e na página Análise | M | executor-tarefa | nenhuma | CONCLUIDA | T05 |
| T07 | (U) AGUARDA USUÁRIO: nova análise real v15-repeticao × v15 e avaliação | P | usuário | nenhuma | CONCLUIDA | T06 |
| T08 | Conferir a análise real e a suíte de testes sem modelo | P | executor-tarefa | nenhuma | CONCLUIDA | T07 |
| T09 | Documentar os consertos no README e no CLAUDE.md | P | executor-tarefa | nenhuma | CONCLUIDA | T08 |
| T10 | (U) AGUARDA USUÁRIO: conferir os critérios de conclusão | P | usuário | nenhuma | CONCLUIDA | T09 |
