# T08 — Página Análise: escolha da execução e fatos na tela

**Fase:** 4 — Página "Análise" (entrega 4)
**Porte:** M
**Depende de:** T07
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
O painel (`app.py`, tema Grafite) tem as páginas "Visão geral" e "Executar". O analista já funciona pela linha de comando (`analisar.py`). Esta tarefa cria a terceira página, "Análise", na primeira etapa: o usuário escolhe a execução, a base e a régua e vê os **fatos** (sem modelo). O botão que chama o modelo é a T09. A página só lê dados; não grava nada nesta etapa.

## Arquivos para ler
- `app.py` (menu `st.navigation`)
- `app_pages/executar.py` (estilo: cabeçalho com analogia, funções sem tela primeiro, tela depois; `st.set_page_config` no topo)
- `testar_executar.py` (AppTest, troca temporária de funções, `conferir`, contagem final)
- `fatos.py` (`ler_linhas`, `execucoes_disponiveis`, `linhas_da_execucao`, `acertos_por_caso`, `montar_fatos`, `BASE_OFICIAL`) e `analisar.py` (`fatos_em_markdown`)
- `.streamlit/config.toml` (tema; a página não usa CSS próprio)

## O que fazer
1. Crie `app_pages/analise.py` com cabeçalho comentado (etapa 1 = fatos; etapa 2 = T09; analogia) e:
   - `st.set_page_config(page_title="Análise de uma execução", layout="wide")`, título "Análise de uma execução" e legenda curta ("Python calcula, o modelo redige").
   - Lê `fatos.ler_linhas()` uma vez. Sem CSV ou sem execuções disponíveis → `st.info(...)` e `st.stop()`.
   - `st.selectbox("Execução", ...)` com `execucoes_disponiveis` da mais recente para a mais antiga (padrão: a mais recente); `st.selectbox("Base", ...)` com as mesmas opções, padrão `fatos.BASE_OFICIAL`; `st.radio("Régua", ["normal", "neutra", "dirigida"], horizontal=True)` com uma linha de ajuda sobre cada régua; com "dirigida", `st.selectbox("Caso-alvo", ...)` com os casos da base.
   - Aviso (`st.caption`) quando execução == base ("comparação consigo mesma") e quando a execução tem hífen ("calibração: a pergunta é se ela repete a base, não se é aprovada").
   - Chama `fatos.montar_fatos(...)`; `ValueError` → `st.error` com a mensagem. Mostra 3 `st.metric` (acertos da execução, acertos da base, decisão da régua) e, abaixo, `st.markdown(analisar.fatos_em_markdown(fatos))`.
2. Em `app.py`, acrescente `st.Page("app_pages/analise.py", title="Análise", icon=":material/analytics:")` depois de "Executar" e atualize o comentário do topo.
3. Crie `testar_analise.py` (AppTest, sem modelo; `redator.ollama.chat` trocado por função que falha durante todo o teste):
   - Página abre sem exceção; nenhuma opção dos seletores contém "oculto"; padrão da execução = a mais recente de `execucoes_disponiveis`, da base = `BASE_OFICIAL`.
   - Escolhendo `v15-repeticao` × `v15` (régua normal): aparecem "44/45" e "MANTER v15"; os números conferem com `fatos.montar_fatos` chamado pelo teste.
   - Régua dirigida com caso-alvo C08 em `v15` × `v14`: decisão "APROVAR v15".
   - CSV com a mesma data de modificação antes e depois; nenhum arquivo novo em `resultados/analises/`.
   - Final `N/M verificações passaram` e `sys.exit(0 ou 1)`.
4. (Opcional, se houver navegador embutido disponível) suba o painel com `.venv/Scripts/streamlit run app.py --server.headless true --server.port 8503` em segundo plano, confira que o menu mostra as 3 páginas e que a página Análise exibe os fatos, e encerre o servidor ao terminar. Sem navegador, registre no Resultado que a conferência visual fica para a T10.

## Arquivos a criar ou alterar
- `app_pages/analise.py` (novo)
- `app.py` (uma entrada no menu e o comentário)
- `testar_analise.py` (novo)

## Critério de pronto (verificável)
- [ ] `export PYTHONIOENCODING=utf-8; .venv/Scripts/python testar_analise.py; echo "saida=$?"` → `N/N verificações passaram` e `saida=0`.
- [ ] Continuam passando: `testar_dashboard.py` (43/43) e `testar_executar.py` (36/36 com o Ollama desligado; 39/39 ligado).
- [ ] `git status --short` não mostra `resultados/resultados.csv` nem arquivos novos em `resultados/analises/`.

## Não alterar
- `dashboard.py`
- `app_pages/executar.py`
- `fatos.py`
- `analisar.py`
- `testar_dashboard.py`
- `testar_executar.py`
- `resultados/resultados.csv`
- `.streamlit/config.toml`

## Cuidados
- Sem CSS próprio nem `unsafe_allow_html`: só componentes e o tema.
- Nada de chamada ao modelo nesta etapa (nem botão ligado).
- Se o AppTest não achar um seletor pelo rótulo, procure pelo índice e registre isso no Resultado.
- Não cite nomes de arquivos ocultos em comandos do Bash.

## Resultado
Concluída em 06/12/2026.
- Criados `app_pages/analise.py` (seletores Execução/Base/Régua/Caso-alvo, avisos, 3 métricas e `fatos_em_markdown`; sem modelo, sem gravação) e `testar_analise.py` (25 verificações). `app.py`: entrada "Análise" no menu e comentário.
- Verificação: `testar_analise.py` 25/25, saida=0; `testar_dashboard.py` 43/43; `testar_executar.py` 36/36 (Ollama desligado). `git status` sem `resultados.csv` nem `resultados/analises/`.
- Seletores achados pelo rótulo (sem precisar de índice); `radio[0]` usado para a régua.
- Conferência visual no navegador não feita: fica para a T10.
- 06/12/2026 (sessão principal, depois do executor): página conferida no navegador; em 1280 px tudo certo e sem erros no console; em ~800 px o destaque "MANTER v15" aparece cortado (estético).
