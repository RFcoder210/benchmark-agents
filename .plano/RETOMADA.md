# Retomada — 2026-12-06 (checkpoint "antes de compactar", T09 concluída)
## Feito hoje
- T05 (bec01d7): `redator.py` (fatos em texto, chamada ao modelo) e `testar_redator.py`, sem modelo.
- T06 (99eb6d3, 6f4b91c): a pedido do usuário ("Você escreve e explica"), a sessão escreveu `PROMPT_ANALISTA` (sem algarismos), `numeros_do_texto()` e `numeros_sem_lastro()` e explicou linha a linha; testar_redator 34/34.
- T07 (9451cdd): `analisar.py` grava a análise em Markdown em `resultados/analises/` (opção `--sem-modelo`); testar_analisar 32/32; exemplo gerado sem modelo.
- T08 (fdd9261): página "Análise" (`app_pages/analise.py`), fatos na tela sem modelo; testar_analise 25/25; conferida no navegador.
## Onde paramos
- T09 concluída (página gera, verifica e grava; testar_analise 38/38). Entrega 2 pronta sem o modelo; falta o uso real.
## Próxima ação
1. T10 é a próxima (as tarefas T05–T09 estão concluídas).
2. Depois: T10 (U) — análise real v15-repeticao × v15 com o Ollama 0.40.4 ligado (`.\iniciar_ollama.bat`), avaliada pelo usuário.
## Decisões tomadas que não estão em outro arquivo
- 06/12: o prompt do analista não tem algarismos, para o modelo não repetir números que a verificação marcaria como sem lastro.
- 06/12: na página Análise, em janela estreita (~800 px) o destaque "MANTER v15" aparece cortado; só estético, ajuste opcional.
- 05/12: nas tarefas (U), oferecer as duas opções (o usuário escreve com guia, ou a sessão escreve e explica).
## Aguardando o usuário
- Apagar o backup `..\benchmark-agents-backup-antes-da-publicacao.bundle` quando quiser.
