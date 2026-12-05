# T10 — AGUARDA USUÁRIO: análise real v15-repeticao × v15 e avaliação

**Fase:** 5 — Análise real e documentação (entrega 5)
**Porte:** P
**Depende de:** T09
**Executor:** AGUARDA USUÁRIO (o usuário liga o Ollama, gera e avalia; a sessão principal orienta e anota a avaliação)
**Revisão:** nenhuma

## Contexto mínimo
O analista está pronto e testado sem o modelo. Agora ele roda de verdade, uma vez, com o `qwen3:4b-instruct` no Ollama 0.40.4 local (custo zero), sobre a primeira execução feita pelo botão: `v15-repeticao` contra `v15`. O próprio analista é avaliado: os números conferem com `comparar_versoes.py`? O texto é fiel, claro e coerente com a régua? A verificação em Python achou números inventados?

## Arquivos para ler
- `README.md`/`analisar.py` (uso do script) e a página "Análise" no painel
- Saída de `.venv\Scripts\python comparar_versoes.py v15 v15-repeticao` (referência: 44/45 e 44/45, 0 ganhos, 0 perdas, MANTER v15)

## O que fazer (o usuário, com orientação)
1. Confirmar que **não há execução do benchmark em andamento** e ligar o Ollama 0.40.4 (atalho "Benchmark de agentes" ou `.\iniciar_ollama.bat`).
2. Gerar a análise pelo script: `.venv\Scripts\python analisar.py --versao v15-repeticao --base v15`. A 1ª chamada carrega o modelo (cerca de 30 s).
3. Abrir o Markdown gravado em `resultados/analises/` e avaliar, anotando no Resultado:
   - Os números da seção "Fatos" batem com `comparar_versoes.py v15 v15-repeticao`? (sim/não)
   - A verificação dos números: quantos citados, quantos sem lastro (quais).
   - O texto: fiel aos fatos? Relata a decisão da régua sem inventar outra? Trata a repetição como calibração (consistência, ruído)? Português claro? Nota de 1 a 5 e observações.
4. (Opcional) Gerar também pela página "Análise" do painel e conferir que o resultado aparece e é gravado.
5. Se o texto não for aceitável, o usuário pode fazer **uma** mudança no `PROMPT_ANALISTA` e gerar de novo (regra "uma mudança por vez"), registrando no Resultado a mudança e a nova avaliação. Mudanças maiores viram tarefa nova.

## Arquivos a criar ou alterar
- `resultados/analises/analise_v15-repeticao_vs_v15_<carimbo>.md` (gerado pelo script)
- `redator.py` (só se o usuário ajustar o prompt, conforme o passo 5)

## Critério de pronto (verificável)
- [ ] Existe em `resultados/analises/` uma análise de `v15-repeticao` × `v15` com a seção "Análise (redigida pelo modelo)" preenchida e a seção "Verificação dos números".
- [ ] A avaliação do usuário (números conferem: sim/não; nota; observações) está registrada no Resultado.

## Não alterar
- `resultados/resultados.csv`
- `fatos.py`
- `casos/casos_ocultos.json`

## Cuidados
- Não rodar `benchmark.py` nesta tarefa. Não gerar análises de rótulos `-oculto` (o script recusa).
- Se o Ollama cair (ex.: "CUDA error", já visto em 27/10), rodar de novo; nada é gravado no CSV.

## Resultado
(preenchido ao terminar: arquivo gerado, verificação, avaliação do usuário)
