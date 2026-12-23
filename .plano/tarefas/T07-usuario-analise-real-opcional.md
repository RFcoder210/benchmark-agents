# T07 — (U) AGUARDA USUÁRIO, opcional: nova análise real com o Ollama 0.40.4

**Fase:** 3 — Integração e documentação
**Porte:** P
**Depende de:** T06
**Executor:** usuário (a sessão conduz; o usuário liga o Ollama, ou pede à sessão que ligue, e avalia o texto)
**Revisão:** nenhuma

## Contexto mínimo
Com a terceira verificação integrada (T06), uma nova análise real mostra as três verificações juntas num texto novo do modelo. O objetivo a deixa **opcional, a critério do usuário**: se ele dispensar, a tarefa termina com esse registro. O custo é zero (modelo local `qwen3:4b-instruct` no Ollama 0.40.4), mas leva alguns minutos e exige o servidor fixado ligado e nenhuma execução do benchmark em andamento.

## Arquivos para ler
- `CLAUDE.md`, seção 3 (Ollama 0.40.4 fixado, porta 11500, `.\iniciar_ollama.bat`).
- `.plano/tarefas/T06-integrar-conferencia-casos.md` — Resultado.

## O que fazer
1. Perguntar ao usuário se quer fazer a análise real agora. **AGUARDA USUÁRIO.** Se ele dispensar, registrar no Resultado "Dispensada pelo usuário em DD/MM/AAAA" e encerrar a tarefa.
2. Se quiser: confirmar que nenhuma execução do benchmark está em andamento (página Executar ou processos `benchmark.py`) e que o Ollama 0.40.4 está no ar: `curl -s http://127.0.0.1:11500/api/version` -> `0.40.4`. Se estiver desligado, o usuário liga (atalho "Benchmark de agentes" ou `.\iniciar_ollama.bat`) ou pede à sessão que ligue.
3. Gerar: `export PYTHONIOENCODING=utf-8; .venv/Scripts/python analisar.py --versao v15-repeticao --base v15` (ou pelo botão "Gerar análise" da página Análise, à escolha do usuário).
4. A sessão mostra ao usuário o arquivo gerado (texto do modelo e as três seções de verificação). O usuário dá uma nota de 1 a 5 e, para cada acusação da verificação dos casos, o veredito (verdadeira ou alarme falso). **AGUARDA USUÁRIO.**
5. Registrar no Resultado: data, caminho do arquivo, nota, números citados / sem lastro, acusações da régua e dos casos com o veredito. Um alarme falso novo vai para `.plano/PENDENCIAS.md` (status ABERTA) e só é consertado se o usuário pedir.

## Arquivos a criar ou alterar
- Um arquivo novo em `resultados/analises/` (gerado pelo `analisar.py`; versionado), só se o usuário quiser a análise.
- Esta tarefa (Resultado); `.plano/PENDENCIAS.md` se houver alarme falso.

## Critério de pronto (verificável)
- [ ] O Resultado registra "Dispensada pelo usuário em DD/MM/AAAA" **ou** a análise feita: caminho do arquivo, nota do usuário e veredito de cada acusação.
- [ ] Se feita: `grep -c "## Verificação das afirmações sobre os casos" <arquivo>` -> 1.
- [ ] `git diff --stat resultados/resultados.csv` vazio.

## Não alterar
- Código e testes (`*.py`), `resultados/resultados.csv`, brutos, as análises já gravadas.
- `PROMPT_ANALISTA` (não muda neste objetivo).

## Cuidados
- Nunca gerar análise com uma execução do benchmark em andamento.
- Nunca no conjunto oculto (rótulos `-oculto` são recusados pelo analista).
- Não assumir a nota nem os vereditos: são do usuário.

## Resultado
Análise feita em 23/12/2026; AGUARDA a nota do usuário.
- Arquivo: `resultados/analises/analise_v15-repeticao_vs_v15_2026-12-23_134211.md` (Ollama 0.40.4, ligado e desligado pela sessão; nenhum benchmark em andamento; CSV intacto).
- Números: 12 citados, 0 sem lastro. Régua: 0 acusações. Casos: 0 acusações.
- O texto do modelo é idêntico ao de 14/12/2026 (mesmos fatos, mesmo prompt, temperatura 0): confirma a integração de ponta a ponta, mas não é um texto inédito.
- Nota do usuário: (pendente)
