Ambiente pronto: SIM — 2026-12-14

| item | versão | comando de verificação | status |
|---|---|---|---|
| Python | 3.14.6 | `py --version` | OK |
| Ambiente virtual | streamlit 1.66.0 (altair, pandas, ollama importáveis) | `.venv/Scripts/python -c "import streamlit, altair, pandas, ollama; print(streamlit.__version__)"` | OK |
| Testes do analista | 67/67, 34/34, 32/32, 38/38 | `testar_fatos`, `testar_redator`, `testar_analisar`, `testar_analise` | OK |
| Demais testes sem modelo | comparar 44/45 e 6/6 (saída esperada), regua 11/11, trava_pagamento "Tudo certo.", rotulo 25/25, execucao 15/15, processo 13/13, executar 36/36, dashboard 43/43 | `.venv/Scripts/python testar_X.py` | OK |
| Análises reais de 08/12/2026 | 4 arquivos | `ls resultados/analises/analise_v15-repeticao_vs_v15_2026-12-08_*.md` | OK |
| Ollama 0.40.4 portátil | ollama.exe presente | `ls "$LOCALAPPDATA/Programs/Ollama-0.40.4/ollama.exe"` | OK |
| Servidor 0.40.4 com qwen3:4b-instruct | desligado (só necessário na T07) | `curl -s http://127.0.0.1:11500/api/version` | AGUARDA USUÁRIO (T07: atalho "Benchmark de agentes" ou `.\iniciar_ollama.bat`) |
| Git | árvore limpa | `git status --short` | OK |
| `testar_mutacao.py` | não executado (demorado, só na T08) | - | adiado para T08 |
