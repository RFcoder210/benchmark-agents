Ambiente pronto: SIM — 2026-12-17

| item | versão | comando de verificação | status |
|---|---|---|---|
| Python | 3.14.6 | `py --version` | OK |
| Ambiente virtual | streamlit 1.66.0 (altair, pandas, ollama importáveis) | `.venv/Scripts/python -c "import streamlit, altair, pandas, ollama; print(streamlit.__version__)"` | OK |
| Testes do analista | 67/67, 105/105, 43/43, 43/43 | `testar_fatos`, `testar_redator`, `testar_analisar`, `testar_analise` | OK |
| Demais testes sem modelo | comparar 44/45; regua 11/11; trava_pagamento "Tudo certo."; rotulo 25/25; execucao 15/15; processo 13/13; executar 36/36 (sem Ollama); dashboard 43/43 | `.venv/Scripts/python testar_X.py \| tail -1` | OK (testar_mutacao fica para a T08) |
| Análises gravadas | 6 arquivos | `ls resultados/analises/analise_v15-repeticao_vs_v15_*.md \| wc -l` | OK |
| Ollama 0.40.4 portátil | ollama.exe presente | `ls "$LOCALAPPDATA/Programs/Ollama-0.40.4/ollama.exe"` | OK |
| Servidor 0.40.4 com qwen3:4b-instruct | desligado em 2026-12-17 | `curl -s http://127.0.0.1:11500/api/version` | AGUARDA USUÁRIO (só T07, opcional: atalho "Benchmark de agentes" ou `.\iniciar_ollama.bat`) |
| Git | árvore limpa | `git status --short` | OK |
