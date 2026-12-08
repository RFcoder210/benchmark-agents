# Estado do projeto — 2026-12-05

Diagnóstico feito pelo `analise-projeto` a partir de `.plano/OBJETIVO.md` (objetivo novo: **agente analista do eval**). O plano anterior (app pessoal, T01–T13, concluído em 27/11) está arquivado em `.plano/historico/2026-11-app-pessoal/`; a numeração recomeça em T01.

## O que já existe e funciona
- **Dados do benchmark** (só leitura para o analista):
  - `resultados/resultados.csv`: `;`, vírgula decimal, BOM (`utf-8-sig`). Colunas: `data` (início da execução, `AAAA-MM-DD HH:MM`), `versao_agente` (rótulo), `id_caso`, `categoria` (ação esperada: registrar/perguntar/ignorar), `dificuldade`, `execucao_n`, `ordem`, `acertou` (0/1), `campos_errados`, `tipo_erro` (formato/acao/campos ou vazio), `tempo_s`, `tokens`, `custo`, `n_passos`, `observacao`.
  - Execuções no protocolo de 3 linhas por caso: v1 a v15 (v1–v3 de 14/10 em 3× ordem "original"; v4 tem duas execuções em 16/10), `v15-repeticao` (27/11, 44/45, idêntica à v15), lotes de calibração com hífen (`v2-loteA`, `v3-candidato`...). Fora do protocolo: `v2-t0.7` (150 linhas, 10 por caso) e as ordens `ordemB/C/D`.
  - **Linhas ocultas no CSV**: `v15-oculto` (15 linhas, 28/10). O CSV em si pode ser lido; essas linhas não.
  - `resultados/brutos_<rótulo>_<AAAA-MM-DD_HHMM>.json`: lista de registros `{id_caso, dificuldade, execucao_n, ordem, esperado, resposta}`; `resposta` traz `acao`, `argumentos`, `tempo_s`, `tokens_entrada`, `tokens_saida` e os sinais das travas (`chamada_recuperada`, `valor_travado`, `pagamento_retirado`, `pagamento_travado`, `categoria_travada`, `categoria_divergente`, `dica_categoria`; brutos antigos não têm todos). O carimbo do arquivo é o **fim** da execução, a `data` do CSV é o **início** (v15: CSV 19:16, brutos 19:20; `v15-repeticao`: 18:19 e 18:24). Existe `brutos_v15-oculto_*.json`, que nunca pode ser aberto.
- **`comparar_versoes.py`**: `acertos_por_caso(versao)` (lê o CSV, filtra `ordem in NOMES_ORDENS`, fica com a maior `data`; **chama `sys.exit` se não achar** e **não filtra `-oculto`**), `situacao()`, `contar_mudancas()`, `versao_aprovada(acertos_base, acertos_nova, neutra, alvo)` e as constantes `MINIMO_GANHOS`, `MAXIMO_PERDAS`, `MINIMO_SUBIDA_ALVO`. Saída conferida hoje: `v15 v15-repeticao` → 44/45 e 44/45, 0 ganhos, 0 perdas, "MANTER v15".
- **Peças a imitar**: `execucao.py` (módulo sem tela, testável), `app.py` (`st.navigation` com "Visão geral" e "Executar"), `app_pages/executar.py` (conferência do Ollama por `ambiente.versao_ollama()`, `st.cache_resource`, `st.fragment`), `testar_executar.py` (AppTest com funções trocadas temporariamente: `ambiente.versao_ollama` e `execucao.montar_comando`).
- **Modelo**: `agente.MODELO = "qwen3:4b-instruct"`; `agente.py` chama `ollama.chat(model=..., messages=..., options={"temperature": ...})` e lê `resposta.message.content`. `ambiente.py` precisa ser importado **antes** de `import ollama` (fixa `OLLAMA_HOST=127.0.0.1:11500`).
- **Testes sem modelo** (rodados em 2026-12-05, todos passando): `testar_comparar.py` (14/14 e 6/6), `testar_regua.py` (11/11), `testar_trava_pagamento.py` ("Tudo certo."), `testar_rotulo.py` (25/25), `testar_execucao.py` (15/15), `testar_processo.py` (13/13), `testar_executar.py` (36/36 com o Ollama desligado; 39/39 ligado), `testar_dashboard.py` (43/43). `testar_mutacao.py` não foi rodado hoje (referência: "Sobreviveram aos testes: 1/13" e "Sobreviveram: 0/10").
- **Ambiente**: `.venv` com streamlit 1.66.0, altair 6.3.0, pandas 3.0.6 e o cliente `ollama`; nenhuma biblioteca nova é necessária. Ollama 0.40.4 portátil desligado no momento do diagnóstico.
- **Hooks**: `proteger-oculto.py` bloqueia ferramentas que abram `casos_ocultos*` ou `brutos_*-oculto*.json`; `testar-ao-editar.py` mapeia arquivo editado → testes (ainda não conhece os módulos do analista; um teste inexistente no mapa seria reportado como falha).
- **Git**: `main`, com o arquivamento do plano anterior em stage e `.plano/DIARIO.md` alterado (ainda sem commit).

## O que falta (o objetivo)
1. Módulo de **fatos** (`fatos.py`), sem modelo, com testes, que nunca lê dados ocultos.
2. **Redator** (`redator.py`) com prompt próprio e verificação de números em Python.
3. Script `analisar.py` que grava a análise em Markdown (`resultados/analises/`).
4. Página "Análise" no painel, testada com AppTest e redator falso.
5. Análise real `v15-repeticao` × `v15` avaliada pelo usuário; README, CLAUDE.md e hook atualizados.

## Riscos identificados
- **Vazamento do oculto**: o CSV contém linhas `v15-oculto` e há um brutos oculto. O filtro tem de agir **na leitura** (linhas `-oculto` descartadas antes de qualquer cálculo) e na busca de brutos; testes com arquivos falsos e com um "espião" de `open()` provam isso. Nenhum teste ou comando pode citar um nome de arquivo oculto real (o hook bloqueia).
- **`comparar_versoes.acertos_por_caso()` não serve dentro do painel** (`sys.exit`) nem filtra o oculto: o módulo de fatos recalcula os acertos a partir das linhas já filtradas e o teste confere que o resultado é igual ao de `comparar_versoes` nas versões comuns. As regras (`contar_mudancas`, `versao_aprovada`, `situacao`) são reaproveitadas, nunca reescritas.
- **Modelo de 4B inventando números ou escrevendo mal**: mitigado pela verificação em Python (informa, não bloqueia) e pela avaliação do usuário (T10). Ajustes no prompt seguem "uma mudança por vez".
- **Contexto do modelo**: os fatos enviados precisam ser compactos (texto, não o JSON inteiro); os tokens de entrada ficam registrados em cada análise para detectar corte.
- **Testes chamando o modelo por engano**: todo teste troca `ollama.chat` por uma função que falha e usa redator falso.
- **Gerar análise durante uma execução do benchmark** distorce o `tempo_s` medido (o mesmo modelo e a mesma GPU): a página avisa; o usuário não gera análises com uma execução em andamento.
- **Valores-padrão de parâmetros fixados na definição** (`pasta=PASTA_ANALISES`) impedem os testes de trocar a pasta: usar `pasta=None` e resolver dentro da função.
- **Ritmo de aprendizado**: as partes centrais (resumo e comparação nos fatos; prompt e verificação de números no redator) ficam para o usuário, com testes prontos antes.

## Tarefas

| ID | Título | Porte | Executor | Revisão | Status | Depende de |
|---|---|---|---|---|---|---|
| T01 | Leitura dos dados e lacre do oculto (fatos.py, parte 1) | M | executor-tarefa | nenhuma | CONCLUIDA | nenhuma |
| T02 | Teste e esqueleto do resumo e da comparação; montar_fatos() | P | executor-tarefa | nenhuma | CONCLUIDA | T01 |
| T03 | (U) AGUARDA USUÁRIO: escrever resumo_execucao() e comparar_com_base() | P | usuário | nenhuma | CONCLUIDA | T02 |
| T04 | Conferir os fatos contra comparar_versoes.py | P | executor-tarefa | nenhuma | CONCLUIDA | T03 |
| T05 | Redator: chamada ao modelo, fatos em texto, teste e esqueletos | M | executor-tarefa | nenhuma | CONCLUIDA | T04 |
| T06 | (U) AGUARDA USUÁRIO: escrever o PROMPT_ANALISTA e a verificação de números | P | usuário | nenhuma | CONCLUIDA | T05 |
| T07 | Script analisar.py que grava a análise em Markdown | M | executor-tarefa | nenhuma | CONCLUIDA | T06 |
| T08 | Página Análise: escolha da execução e fatos na tela | M | executor-tarefa | nenhuma | CONCLUIDA | T07 |
| T09 | Página Análise: gerar com o modelo, verificar e gravar | M | executor-tarefa | nenhuma | CONCLUIDA | T08 |
| T10 | (U) AGUARDA USUÁRIO: análise real v15-repeticao × v15 e avaliação | P | usuário | nenhuma | CONCLUIDA | T09 |
| T11 | Conferir a análise real e a suíte de testes | P | executor-tarefa | nenhuma | CONCLUIDA | T10 |
| T12 | Ligar os testes do analista ao hook testar-ao-editar | P | executor-tarefa | nenhuma | CONCLUIDA | T11 |
| T13 | Documentar o analista no README e no CLAUDE.md | P | executor-tarefa | nenhuma | CONCLUIDA | T12 |
| T14 | (U) AGUARDA USUÁRIO: conferir os critérios de conclusão | P | usuário | nenhuma | CONCLUIDA | T13 |
