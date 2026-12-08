# Retomada — 2026-12-06
## Feito hoje
- T05 (bec01d7): `redator.py` (fatos em texto, chamada ao modelo) e `testar_redator.py`, sem modelo.
- T06 (99eb6d3): a pedido do usuário ("Você escreve e explica"), a sessão escreveu `PROMPT_ANALISTA`, `numeros_do_texto()` e `numeros_sem_lastro()` e explicou linha a linha; testar_redator 34/34.
- T07 (9451cdd): `analisar.py` grava a análise em Markdown (`--sem-modelo` para testar); testar_analisar 32/32.
- T08–T09 (fdd9261, 87de219): página "Análise" com fatos, botão "Gerar análise" (só com o Ollama fixado), verificação e gravação; testar_analise 38/38; conferida no navegador.
- Relatório semanal da semana de 30/11 atualizado (v1.1).
## Onde paramos
- Entrega 2 (redator, script e página) pronta e testada **sem o modelo**. Tudo commitado. 9 de 14 tarefas.
## Próxima ação (a primeira coisa de amanhã)
1. `/orquestrar` → cronograma → T10 (U): ligar o Ollama 0.40.4 (`.\iniciar_ollama.bat` ou o atalho), abrir a página "Análise", gerar `v15-repeticao` × `v15` e o usuário avaliar o texto. Custo zero (modelo local). Nada de benchmark rodando ao mesmo tempo.
## Decisões tomadas que não estão em outro arquivo
- 06/12: o prompt do analista não tem algarismos, para o modelo não repetir números que a verificação marcaria como sem lastro.
- 06/12: na página Análise, em ~800 px o destaque "MANTER v15" aparece cortado; só estético, ajuste opcional.
- 05/12: nas tarefas (U), oferecer as duas opções (o usuário escreve com guia, ou a sessão escreve e explica).
## Aguardando o usuário
- Apagar o backup `..\benchmark-agents-backup-antes-da-publicacao.bundle` quando quiser.
## Ler se necessário
- `.plano/ESTADO.md`, `.plano/tarefas/T10-*.md`.
