# T09 — Página Análise: gerar com o modelo, verificar e gravar

**Fase:** 4 — Página "Análise" (entrega 4)
**Porte:** M
**Depende de:** T08
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
A página "Análise" (T08) já mostra os fatos de uma execução contra a base. Falta a etapa 2: um botão "Gerar análise" que confere o Ollama 0.40.4, chama o redator (modelo local), verifica os números citados, grava o Markdown em `resultados/analises/` (mesmo formato de `analisar.py`) e mostra o texto e a verificação. Nos testes, o modelo **nunca** é chamado: o redator é trocado por um falso, como `testar_executar.py` faz com o comando do benchmark.

## Arquivos para ler
- `app_pages/analise.py` e `testar_analise.py` (da T08)
- `app_pages/executar.py`, bloco "1. Ollama fixado" (como conferir e mostrar a versão do servidor)
- `analisar.py` (`montar_markdown`, `gravar_analise`, `PASTA_ANALISES`) e `redator.py` (`redigir`, `numeros_do_texto`, `numeros_sem_lastro`, `chamar_modelo`)
- `ambiente.py` (`versao_ollama`, `VERSAO_OLLAMA`)

## O que fazer
1. Em `app_pages/analise.py`, abaixo dos fatos, uma seção "Análise redigida pelo modelo":
   - `versao = ambiente.versao_ollama()`; desligado ou em outra versão → `st.warning` com o motivo (mesmo texto-base da página Executar) e `st.button("Gerar análise", disabled=True)`.
   - Aviso fixo (`st.caption`): a geração leva de 30 s a alguns minutos (a 1ª carrega o modelo) e não deve ser feita com uma execução do benchmark em andamento, porque o tempo medido pelo benchmark seria afetado.
   - Ollama certo → `st.button("Gerar análise", type="primary")`. Ao clicar: `with st.spinner(...)`: `redator.redigir(fatos)`, `redator.numeros_sem_lastro(...)`, `analisar.montar_markdown(...)`, `analisar.gravar_analise(...)`. Guarda o resultado em `st.session_state` com a chave da combinação (execução, base, régua, alvo), para o texto não sumir quando a página recarrega e não aparecer para outra combinação.
   - Exibe: `st.markdown` do texto; verificação (`st.success("Todos os N números citados existem nos fatos.")` ou `st.warning` com a lista dos números sem lastro); caminho do arquivo gravado; tokens e tempo.
   - Erro do redator (exceção) → `st.error` com a mensagem; nada é gravado.
2. Em `testar_analise.py`, acrescente cenários (restaurando tudo no `finally`):
   - Ollama desligado (`OLLAMA_HOST` numa porta sem servidor, como em `testar_executar.py`): botão "Gerar análise" existe e está desligado; aviso de "não está ligado".
   - Ollama simulado (`ambiente.versao_ollama` trocado para devolver `ambiente.VERSAO_OLLAMA`), `redator.chamar_modelo` trocado por um falso com texto contendo "44/45" e um número inventado ausente dos fatos, e `analisar.PASTA_ANALISES` trocado por uma pasta temporária: clicar em "Gerar análise" mostra o texto falso, lista o número inventado na verificação e grava **1** arquivo na pasta temporária; `redator.ollama.chat` continua trocado por função que falha (prova de que o modelo real não foi chamado).
   - Redator falso que levanta exceção: `st.error` aparece e nenhum arquivo é gravado.
   - CSV com a mesma data de modificação; nada novo em `resultados/analises/` real.

## Arquivos a criar ou alterar
- `app_pages/analise.py`
- `testar_analise.py`

## Critério de pronto (verificável)
- [ ] `export PYTHONIOENCODING=utf-8; .venv/Scripts/python testar_analise.py; echo "saida=$?"` → `N/N verificações passaram` e `saida=0`, sem nenhuma chamada ao modelo real.
- [ ] Continuam passando: `testar_dashboard.py`, `testar_executar.py`, `testar_analisar.py`, `testar_redator.py`, `testar_fatos.py`.
- [ ] `git status --short` não mostra `resultados/resultados.csv` nem arquivos novos em `resultados/analises/` (além do exemplo da T07).

## Não alterar
- `fatos.py`
- `redator.py`
- `analisar.py`
- `app_pages/executar.py`
- `dashboard.py`
- `testar_executar.py`
- `testar_dashboard.py`
- `resultados/resultados.csv`

## Cuidados
- **Nunca clique em "Gerar análise" com o modelo real** (nem com o Ollama ligado sem o redator falso). A primeira análise real é da T10, pelo usuário.
- `analisar.gravar_analise` precisa resolver a pasta dentro da função (já é assim desde a T07); se não for, pare e registre pendência, sem alterar `analisar.py`.
- Sem CSS próprio. Não cite nomes de arquivos ocultos em comandos do Bash.

## Resultado
Concluída em 06/12/2026. `app_pages/analise.py`: seção "Análise redigida pelo modelo" (aviso fixo, confere Ollama 0.40.4, botão desligado com aviso se desligado/outra versão, geração com redator + verificação + gravação, resultado guardado em `st.session_state` por chave (execução, base, régua, alvo), `st.error` sem gravar em caso de exceção). `testar_analise.py`: +13 verificações (desligado, simulado com redator falso e número inventado 987, 1 arquivo em pasta temporária, troca de régua, redator que falha), tudo restaurado no `finally`; `ollama.chat` permaneceu proibido.
Evidência: testar_analise 38/38 (saida=0); testar_dashboard 43/43; testar_executar 36/36; testar_analisar 32/32; testar_redator 34/34; testar_fatos 67/67. `git status` sem `resultados.csv` nem arquivos novos em `resultados/analises/`.
