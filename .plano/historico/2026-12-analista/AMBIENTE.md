Ambiente pronto: SIM — 2026-12-05

| item | versão | comando de verificação | status |
|---|---|---|---|
| Python | 3.14.6 | `py --version` | OK |
| Bibliotecas do .venv | streamlit 1.66.0, altair 6.3.0, pandas 3.0.6, ollama (cliente) 0.6.3 | `.venv/Scripts/python -c "import streamlit, altair, pandas, ollama; ..."` e `pip show ollama` | OK |
| Recursos do Streamlit (navigation, Page, spinner, session_state, AppTest) | 1.66.0 | verificação `hasattr` do PLANO.md | OK (True) |
| Ollama 0.40.4 portátil (arquivo) | 0.40.4 | `ls "$LOCALAPPDATA/Programs/Ollama-0.40.4/ollama.exe"` | OK |
| Servidor Ollama 0.40.4 ligado com qwen3:4b-instruct | porta 11500 | `curl -s http://127.0.0.1:11500/api/version` e `/api/tags` | AGUARDA USUÁRIO (só necessário na T10; ligar pelo atalho "Benchmark de agentes" ou `.\iniciar_ollama.bat`) |
| Git | 2.55.0.windows.3 | `git --version` | OK |
| Dados de referência (CSV, brutos v15 e v15-repeticao) | presentes | `ls resultados/resultados.csv resultados/brutos_v15_2026-10-27_1920.json resultados/brutos_v15-repeticao_2026-11-27_1824.json` | OK |
| Linha de base dos testes sem modelo | todos passam (exit 0) | ver PLANO.md | OK |

Linha de base dos testes (2026-12-05): testar_comparar 14/14 e 6/6; testar_regua 11/11; testar_trava_pagamento "Tudo certo."; testar_rotulo 25/25; testar_execucao 15/15; testar_processo 13/13; testar_executar 36/36 (Ollama desligado); testar_dashboard 43/43; testar_mutacao sobreviveram 1/13 e 0/10.
