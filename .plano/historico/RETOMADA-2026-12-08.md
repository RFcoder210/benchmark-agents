# Retomada — 2026-12-08 (checkpoint antes de compactar, 18:45)
## Feito hoje
- T10 (18b84e0): 1ª análise real `v15-repeticao` × `v15` com o qwen3:4b-instruct (Ollama 0.40.4 ligado pela sessão). Números conferem; 0 sem lastro. Mudança 1 no `PROMPT_ANALISTA` (regra contra classificações/julgamentos fora dos fatos) mantida, **nota 5 do usuário**; mudança 2 (condições "cumprida/não cumprida") testada e desfeita. Detalhes no Resultado de `.plano/tarefas/T10-*.md`.
- T11 (9ccbc6c): análise conferida contra `comparar_versoes.py`; suíte sem modelo toda passando (mutação 1/13 = equivalente conhecido).
## Onde paramos
- 11 de 14 tarefas. Próximas: T12 (hook testar-ao-editar) e T13 (documentação), pelo executor; depois T14 (usuário).
## Próxima ação
1. Após o `/compact`: `/orquestrar` → Etapa 4 → T12.
## Decisões tomadas que não estão em outro arquivo
- 08/12: temperatura 0 no redator torna o texto reprodutível (a 4ª geração repetiu a 2ª); mudanças no prompt são medidas uma por geração.
- 08/12: sugestões para tarefa nova (fora do plano atual): `fatos_em_texto()` listar casos sensíveis; títulos do modelo como `###` no `analisar.py`; decimais com vírgula feitos pelo Python. Ver Resultado da T10.
- 08/12: o tempo maior da v15-repeticao (6,52 s × 4,8 s sem a 1ª resposta) não se explica pela carga a frio; causa não verificada.
## Aguardando o usuário
- Apagar o backup `..\benchmark-agents-backup-antes-da-publicacao.bundle` quando quiser.
## Ler se necessário
- `.plano/ESTADO.md`, `.plano/tarefas/T12-*.md`.
