# Diário de sessões

Uma linha por dia de trabalho. O hook `iniciar-sessao.ps1` lê a última linha para sugerir o nome da sessão (`Dia N · DD/MM · foco`); a skill `/encerrar-dia` fecha a linha do dia.

| Dia | Data | Sessão | Resumo |
|---|---|---|---|
| 1 | 2026-10-13 | Dia 1 · 11–13/10 · Casos e ambiente | Estrutura inicial, especificação do agente, 20 casos de teste, venv e Ollama. |
| 2 | 2026-10-14 | Dia 2 · 14/10 · Agente, benchmark e v2 | Agente mínimo, benchmark completo, linha de base v1 (56%) e v2 (67%); rotina diária. |
| 3 | 2026-10-17 | Dia 3 · 17/10 · v6, régua neutra e v7 | v6 reprovada (perdeu C10), régua neutra criada e v7 (trava do valor 0) aprovada como nova base; ideia do laboratório de agentes registrada. |
| 4 | 2026-10-18 | Dia 4 · 18/10 · v8 noturna | Lote noturno: v8 (v7 + regra de categoria) deu 40/45, mas foi reprovada por perder o C10; oficial seguiu a v7. |
| 5 | 2026-10-22 | Dia 5 · 22/10 · v9 a v12 e classificador | v9, v10 e v12 aprovadas (34 → 41/45), v11 reprovada; classificador de categoria, regra de repetição da base e dashboard ajustado. |
| 6 | 2026-10-23 | Dia 6 · 23/10 · v13 e régua dirigida | Régua dirigida criada; v13 (dica do classificador) reprovada com 40/45 por inventar o pagamento; trava do pagamento simulada (v13 → 44/45) para a v14. |
| 7 | 2026-10-27 | Dia 7 · 27/10 · v14 e v15: 44/45 | v14 (trava do pagamento inventado) aprovada pela régua neutra com 41/45 e v15 (dica religada) aprovada pela régua dirigida com 44/45, nova base. |
| 8 | 2026-10-28 | Dia 8 · 28/10 · C08 ou validação final | Ajustes encerrados e validação final da v15 no conjunto oculto: 15/15. |
| 9 | 2026-10-30 | Dia 9 · 30/10 · Mutação e Ollama fixado | Teste de mutação do benchmark (5 de 8 falhas do agente detectadas); a atualização do Ollama mudou os resultados, e o benchmark foi fixado na 0.40.4, com trava de versão. |
| 10 | 2026-10-31 | Dia 10 · 31/10 · README de portfólio | Rascunho do README de portfólio e regra no CLAUDE.md para mantê-lo atualizado; dia sem encerramento. |
| 11 | 2026-11-03 | Dia 11 · 03/11 · README e publicação | README revisado contra o CSV, com 4 correções, e commitado (ba832ed); seções pessoais e publicação ficam para o próximo dia. |
| 12 | 2026-11-09 | Dia 12 · 09/11 · Panorama do benchmark | Dashboard aberto para ver o estado do benchmark; sem execuções novas desde a validação oculta (28/10). |
| 13 | 2026-11-10 | Dia 13 · 10/11 · Seções pessoais do README | Sessão sem encerramento; as seções pessoais do README não foram escritas. |
| 14 | 2026-11-17 | Dia 14 · 17/11 · App, tema e publicação | README completo; lançador, página Executar (etapa 1) e tema Grafite; revisão de todos os arquivos e projeto publicado no GitHub. |
| 15 | 2026-11-19 | Dia 15 · 19/11 · Permissões de leitura | Sessão sem encerramento; só permissões de leitura em `.claude/settings.json` (ramo config/permissoes-leitura, não commitadas); a opção --rotulo não foi feita. |
| 16 | 2026-11-20 | Dia 16 · 20/11 · Opção --rotulo no benchmark | Orquestração do app pessoal ligada (13 tarefas) e opção --rotulo pronta no benchmark.py (T02–T03, testar_rotulo 25/25); T04 em diante fica para o próximo dia. |
| 17 | 2026-11-26 | Dia 17 · 26/11 · Botão Executar e progresso | Página Executar ligada: regras e processo em execucao.py, botão com confirmação e barra de progresso (T04–T09); a execução real (T10) fica para o próximo dia. |
| 18 | 2026-11-27 | Dia 18 · 27/11 · Execução real pelo botão | Plano do app pessoal concluído (T10–T13): execução real v15-repeticao pelo botão (44/45, idêntica à v15), documentação, 2 correções na página Executar, relatório semanal em PDF e painel de tarefas com o plano. |
| 19 | 2026-12-05 | Dia 19 · 05/12 · Funções de fatos (T03) | Novo objetivo (agente analista do eval) aprovado e entrega 1 pronta: `fatos.py` com resumo e comparação, testar_fatos 67/67 e conferência contra comparar_versoes.py (T01–T04). |
| 20 | 2026-12-06 | Dia 20 · 06/12 · Redator e página Análise | Entrega 2 pronta sem o modelo: redator com prompt e verificação de números, script analisar.py e página Análise (T05–T09); a análise real com o Ollama (T10) fica para o próximo dia. |
| 21 | 2026-12-08 | Dia 21 · 08/12 · Análise real com o modelo; (2) Hook e documentação do analista | Objetivo "agente analista do eval" concluído (T10–T14): 1ª análise real com o modelo (nota 5), conferência, hook dos testes, documentação e os 8 critérios conferidos pelo usuário. |
| 22 | 2026-12-14 | Dia 22 · 14/12 · Escolha do próximo objetivo; (2) Consertos do analista | Objetivo "consertos do analista" definido e executado (T01–T09): situação dos casos, vírgula, títulos, conferência da régua com conserto do "exceto", 2ª análise real com nota 5 e documentação; T10 fica para 15/12. |
| 23 | 2026-12-16 | Dia 23 · 16/12 · Critérios (T10); (2) Plano da conferência dos casos | Objetivo "consertos do analista" concluído (T10, 7 critérios conferidos pelo usuário) e arquivado; novo objetivo "conferência das afirmações sobre os casos" aprovado e plano T01–T10 gerado, a aprovar. |
| 24 | 2026-12-17 | Dia 24 · 17/12 · Conferência dos casos (T01–T02) | Plano da conferência dos casos aprovado; partes prontas, esqueleto e testes da função (T01–T02); sessão sem encerramento (pausa de assinatura até 23/12). |
| 25 | 2026-12-23 | Dia 25 · 23/12 · Conferência dos casos (T03–T10) | Objetivo "conferência das afirmações sobre os casos" concluído (T03–T10): função, integração no analisar.py e na página Análise, análise real com nota 5, documentação e 6 critérios conferidos pelo usuário. |
