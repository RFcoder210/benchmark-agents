# Plano — Agente analista do eval

## Resumo do objetivo
Criar um analista que lê `resultados/resultados.csv` e os `resultados/brutos_*.json` e escreve, em português, a análise crítica de uma execução comparada a uma base (ex.: `v15-repeticao` × `v15`). Arquitetura decidida pelo usuário em 05/12/2026: **Python calcula, o modelo redige**. Os números saem de código determinístico e testado, que reaproveita `comparar_versoes.py`; o `qwen3:4b-instruct` no Ollama 0.40.4 local só transforma os fatos em texto, e uma verificação em Python confere que todo número citado existe nos fatos. Saídas: `analisar.py` (Markdown em `resultados/analises/`) e a página "Análise" no painel. O conjunto oculto nunca é lido; o CSV nunca é gravado.

### Critérios de conclusão (de `.plano/OBJETIVO.md`)
- Módulo de fatos sem modelo: resumo da execução, comparação pela régua de `comparar_versoes.py` (ganhos, perdas, estáveis), erros por tipo, tempo e tokens; com testes.
- O analista nunca lê o oculto (rótulos `-oculto`, seus brutos, `casos/casos_ocultos.json`); testado.
- Redator com prompt próprio; verificação em Python de que todo número citado existe nos fatos.
- `analisar.py --versao X [--base Y]` grava fatos + texto em Markdown; sem `--base`, usa a v15.
- Página "Análise" que escolhe execução e base, gera e mostra; testada com AppTest sem o modelo.
- Análise real `v15-repeticao` × `v15` gerada com o modelo e avaliada pelo usuário.
- Testes sem modelo existentes continuam passando; README e CLAUDE.md atualizados.

## Desenho da solução (referência para todas as tarefas)
Três módulos sem tela e uma página, como `execucao.py` + `app_pages/executar.py`:

| Peça | Papel | Quem escreve |
|---|---|---|
| `fatos.py` | Lê o CSV e os brutos **filtrando o oculto na leitura**; calcula resumo, comparação e travas; `montar_fatos()` devolve um dicionário serializável em JSON | Executor (leitura, lacre, brutos, `montar_fatos`); **usuário** (`resumo_execucao`, `comparar_com_base`) |
| `redator.py` | Converte os fatos em texto compacto, chama o modelo (`temperature=0`), devolve texto + tokens + tempo; verifica os números | Executor (`fatos_em_texto`, `numeros_permitidos`, `chamar_modelo`, `redigir`); **usuário** (`PROMPT_ANALISTA`, `numeros_do_texto`, `numeros_sem_lastro`) |
| `analisar.py` | Linha de comando (`--versao`, `--base`, `--neutra` / `--alvo`, `--sem-modelo`); monta o Markdown (fatos em tabelas + texto + verificação + como foi gerada) e grava em `resultados/analises/` | Executor |
| `app_pages/analise.py` | Escolhe execução, base e régua; mostra os fatos; botão "Gerar análise" (com Ollama conferido) chama o redator, verifica e grava | Executor |

Regras comuns:
- Base oficial: constante `BASE_OFICIAL = "v15"` em `fatos.py` (atualizar junto do `HISTORICO` do `dashboard.py` ao aprovar uma versão).
- Execução analisável = a mais recente do rótulo, com exatamente 3 linhas por caso e `ordem` em `comparar_versoes.NOMES_ORDENS` (mesma regra de `comparar_versoes.py`).
- Brutos de uma execução = o arquivo `brutos_<rótulo>_<carimbo>.json` com o menor carimbo ≥ `data` do CSV (o carimbo é o fim da execução); se não houver ou o tamanho não bater, travas = `None` ("indisponível").
- Os testes nunca chamam o modelo: `ollama.chat` é trocado por uma função que falha, e o redator por um falso. Os testes provam que o CSV não muda (data de modificação antes e depois).

## Pré-requisitos do ambiente
O ambiente já funciona; o `preparacao-terreno` só **verifica e registra** em `.plano/AMBIENTE.md`. Nada a instalar.

| Item | Versão esperada | Comando de verificação (Git Bash, na raiz do projeto) |
|---|---|---|
| Python | 3.14.x | `py --version` |
| Ambiente virtual e bibliotecas | streamlit 1.66.0, altair 6.3.0, pandas 3.0.6, cliente `ollama` (o já instalado) | `.venv/Scripts/python -c "import streamlit, altair, pandas, ollama; print(streamlit.__version__, altair.__version__, pandas.__version__)"` e `.venv/Scripts/python -m pip show ollama` |
| Recursos do Streamlit usados | `st.navigation`, `st.Page`, `st.spinner`, `st.session_state`, AppTest | `.venv/Scripts/python -c "import streamlit as st; from streamlit.testing.v1 import AppTest; print(all(hasattr(st, n) for n in ['navigation', 'Page', 'spinner', 'session_state']))"` → `True` |
| Ollama 0.40.4 portátil (arquivo) | 0.40.4 | `ls "$LOCALAPPDATA/Programs/Ollama-0.40.4/ollama.exe"` |
| Servidor Ollama 0.40.4 ligado, com `qwen3:4b-instruct` | 0.40.4 na porta 11500 | Só necessário na T10. **AGUARDA USUÁRIO** (atalho "Benchmark de agentes" ou `.\iniciar_ollama.bat`). Quando ligado: `curl -s http://127.0.0.1:11500/api/version` e `curl -s http://127.0.0.1:11500/api/tags` (deve listar `qwen3:4b-instruct`) |
| Git | qualquer 2.x | `git --version` |
| Dados de referência presentes | CSV e brutos da v15 e da v15-repeticao | `ls resultados/resultados.csv resultados/brutos_v15_2026-10-27_1920.json resultados/brutos_v15-repeticao_2026-11-27_1824.json` |
| Linha de base dos testes sem modelo | todos passando | ver lista abaixo |

Linha de base dos testes (antes, `export PYTHONIOENCODING=utf-8`); conferir pelo texto **e** pelo código de saída:
- `.venv/Scripts/python testar_comparar.py` → "14/14 exemplos passaram" e "6/6 exemplos passaram"
- `.venv/Scripts/python testar_regua.py` → "11/11 exemplos passaram"
- `.venv/Scripts/python testar_trava_pagamento.py` → "Tudo certo."
- `.venv/Scripts/python testar_rotulo.py` → "25/25 verificações passaram"
- `.venv/Scripts/python testar_execucao.py` → "15/15 verificações passaram"
- `.venv/Scripts/python testar_processo.py` → "13/13 verificações passaram"
- `.venv/Scripts/python testar_executar.py` → "36/36 verificações passaram" (39/39 com o Ollama ligado)
- `.venv/Scripts/python testar_dashboard.py` → "43/43 verificações passaram"
- `.venv/Scripts/python testar_mutacao.py` → "Sobreviveram aos testes: 1/13" e "Sobreviveram: 0/10" (demora; rodar uma vez)

Outros itens:
- **Skills**: nenhuma nova.
- **Documentação**: nenhuma reorganização de `docs/`.
- **Pastas**: `resultados/analises/` será criada pela T07 (versionada no git); não criar antes.
- **Git**: trabalho direto na `main` (OBJETIVO.md). Antes da T01, o orquestrador deve commitar o arquivamento do plano anterior e este planejamento (aprovação permanente de 20/11), para o fiscal não confundir arquivos pendentes com alterações das tarefas.
- **Nunca**: abrir `casos/casos_ocultos.json` ou qualquer `brutos_*-oculto*.json` (nem citar esses nomes de arquivo em comandos), rodar `benchmark.py`, gravar em `resultados/resultados.csv`.

## Fases e tarefas

### Fase 1 — Módulo de fatos (entrega 1)
- T01 Leitura dos dados e lacre do oculto (`fatos.py` parte 1, `testar_fatos.py`) — M
- T02 Teste e esqueleto de `resumo_execucao()` e `comparar_com_base()`; `montar_fatos()` — P
- T03 (U) AGUARDA USUÁRIO: escrever `resumo_execucao()` e `comparar_com_base()` — P
- T04 Conferir os fatos contra `comparar_versoes.py` (4 pares de versões) — P

### Fase 2 — Redator (entrega 2)
- T05 Redator: chamada ao modelo, fatos em texto, teste e esqueletos (`redator.py`, `testar_redator.py`) — M
- T06 (U) AGUARDA USUÁRIO: escrever `PROMPT_ANALISTA`, `numeros_do_texto()` e `numeros_sem_lastro()` — P

### Fase 3 — Script (entrega 3)
- T07 `analisar.py` + `testar_analisar.py`: Markdown com fatos, texto, verificação; `--sem-modelo` — M

### Fase 4 — Página "Análise" (entrega 4)
- T08 Página Análise: escolha da execução, base e régua; fatos na tela (`app_pages/analise.py`, `app.py`, `testar_analise.py`) — M
- T09 Página Análise: botão "Gerar análise", verificação e gravação (redator falso nos testes) — M

### Fase 5 — Análise real e documentação (entrega 5)
- T10 (U) AGUARDA USUÁRIO: gerar a análise real `v15-repeticao` × `v15` com o modelo e avaliá-la — P
- T11 Conferir a análise real e a suíte de testes — P
- T12 Ligar os testes do analista ao hook `testar-ao-editar.py` — P
- T13 Documentar o analista no README e no CLAUDE.md — P
- T14 (U) AGUARDA USUÁRIO: conferir os critérios de conclusão — P

**Commits**: aprovação permanente (20/11): commit + `git push` ao fim de cada tarefa ou fase coerente, inclusive `.plano/`. Motivo extra: o fiscal confere "Não alterar" pelo `git status`, e arquivo novo não commitado de tarefa anterior aparece como alterado. Nunca `push --force`.

Carga do executor: 10 tarefas (5 P + 5 M). Tarefas do usuário: 4 (T03, T06, T10, T14). Sem prazo fixo; com 2 h por sessão, estimativa de 6 a 8 sessões.

## Decisões tomadas neste plano (o usuário pode trocar antes da execução)
1. **Pasta das análises**: `resultados/analises/`, versionada no git (as análises são parte do portfólio). Nome: `analise_<versao>_vs_<base>_<AAAA-MM-DD_HHMMSS>.md`; título com data DD/MM/AAAA.
2. **Base oficial** em constante (`fatos.BASE_OFICIAL = "v15"`), não lida do `dashboard.py` (importá-lo rodaria a página).
3. **A verificação de números informa, não bloqueia**: a análise é gravada mesmo com números sem lastro, e a seção "Verificação dos números" os lista. Assim o usuário avalia o analista com os erros à vista.
4. **Números permitidos** = todos os números que o modelo recebeu (fatos em JSON + o texto enviado), com tolerância de arredondamento pelo número de casas citado (7,08 → "7,1" vale).
5. **`--sem-modelo`** no script: grava só os fatos (útil sem o Ollama e nos testes).
6. **A página grava a análise ao gerar** (mesmo formato e pasta do script).
7. **Rótulo com hífen** (ex.: `v15-repeticao`) é tratado como **calibração** nos fatos (`versao_eh_calibracao`), para o texto falar em consistência e ruído, não em aprovação.
8. **Temperatura 0** no redator, como no agente.
9. **Partes do usuário**: T03 (duas funções de fatos) e T06 (prompt + verificação de números). Se ele pedir, a sessão escreve e explica linha a linha (memória "delegar código, analisar resultado").

## Riscos principais e contingência
| Risco | Contingência |
|---|---|
| Dados ocultos entrarem nos fatos ou no texto | Filtro na leitura (`ler_linhas`) e na busca de brutos; `montar_fatos` recusa rótulo `-oculto` antes de ler; testes com CSV e brutos falsos contendo uma marca "SEGREDO" e espião de `open()`; o hook `proteger-oculto.py` continua como segunda camada. |
| Executor escrever as funções do usuário | T02 e T05 exigem corpo `raise NotImplementedError(...)` e conferem isso no critério de pronto. |
| Números dos fatos divergirem de `comparar_versoes.py` | Teste cruza `acertos_por_caso`, ganhos, perdas e decisão com o módulo original; a T04 confere 4 pares pela linha de comando. |
| Modelo inventa números, mistura idiomas ou contradiz a régua | Verificação em Python (T06), decisão da régua vem pronta nos fatos, avaliação do usuário (T10); ajuste do prompt uma mudança por vez, registrado na T10. |
| Contexto do modelo curto para os fatos | `fatos_em_texto` compacto (só casos que mudaram, erros e totais); `tokens_entrada` registrado na análise; se a análise mostrar texto cortado ou ignorar fatos, reduzir o texto enviado (nova tarefa). |
| Teste chamar o modelo de verdade | `ollama.chat` trocado por função que falha em todos os testes do analista; redator falso no AppTest. |
| Página lenta ao gerar (carga a frio ~30 s + geração) | Chamada síncrona com `st.spinner` e aviso do tempo; se ficar inviável, mover para segundo plano como na página Executar (tarefa nova). |
| Gerar análise durante uma execução do benchmark | Aviso fixo na página e no README; o usuário não gera análises com execução em andamento. |
| `testar_dashboard.py` ou `testar_executar.py` quebrarem com a página nova no `app.py` | Rodar os dois em toda tarefa que mexe em `app.py` ou `app_pages/`; não alterar `dashboard.py` nem `app_pages/executar.py`. |
| Sessão do usuário mais lenta que o previsto | Sem prazo fixo; tarefas do usuário com testes prontos e roteiro comentado, para caber em 2 h. |
