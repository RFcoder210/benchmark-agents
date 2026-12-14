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
**CONCLUIDA em 08/12/2026.** Ollama 0.40.4 ligado pela sessão (a pedido do usuário); `analisar.py --versao v15-repeticao --base v15`; nenhum benchmark rodando, CSV intacto. Modelo com temperatura 0: o mesmo prompt dá o mesmo texto (confirmado: a 4ª geração saiu idêntica à 2ª).

**Números conferem com `comparar_versoes.py v15 v15-repeticao`: sim** (44/45 e 44/45, 0 ganhos, 0 perdas, régua normal, MANTER v15; C08 sensível, os outros 14 estáveis).

| Geração | Arquivo (`resultados/analises/`) | Prompt | Números | Avaliação |
|---|---|---|---|---|
| 1 | `..._2026-12-08_174959.md` | original | 11 citados, 0 sem lastro | Erro de fato: "os 15 casos permaneceram estáveis" (C08 é sensível; os fatos só dizem "casos que não mudaram: 15"); julgou "não houve mudança significativa" no tempo (6,52 s × 4,8 s sem a 1ª resposta); frase vazia "condições cumpridas ou não conforme definido"; títulos `##` dentro de seção `##`. Sem nota do usuário. |
| 2 | `..._2026-12-08_180114.md` | + regra contra classificações e julgamentos fora dos fatos (**mudança 1, mantida**) | 12 citados, 0 sem lastro | Os dois defeitos-alvo sumiram. Restaram "condição ... não foi atingida (valor 0)" (estava cumprida) e "ruído observado é consistente com a estabilidade". **Nota do usuário: 5.** |
| 3 | `..._2026-12-08_182005.md` | mudança 1 + troca de "as condições cumpridas ou não" por "para cada condição, diga se foi cumprida ou não cumprida" (**mudança 2, pedida pelo usuário, medida à parte**) | 11 citados, 0 sem lastro | Sumiu a frase ambígua, mas voltaram "todos os casos permaneceram estáveis" e "variação significativa"; não relatou as condições uma a uma. **Reprovada e desfeita** (decisão do usuário). |
| 4 | `..._2026-12-08_183716.md` | igual à 2 (mudança 2 desfeita) | 12 citados, 0 sem lastro | Idêntica à geração 2. Prompt final = o da geração 2. |

**Lições:** (1) a verificação em Python confere se cada número existe, não o que se afirma com ele ("15 estáveis" passou porque o 15 existe); (2) num modelo de 4B, mexer numa regra do prompt desfaz outra (gangorra, como no agente de gastos); o conserto robusto é no Python; (3) o tempo da v15-repeticao continua mais alto sem a 1ª resposta (6,52 s × 4,8 s), então a carga a frio não explica toda a diferença registrada em 27/11 (assunto para a T11).

**Sugestões para tarefa nova (fora da T10):** `fatos_em_texto()` listar os casos sensíveis/instáveis, para o modelo não deduzir "estável"; trocar no prompt "as condições cumpridas ou não" depois disso, medindo de novo; `analisar.py` rebaixar os títulos do modelo para `###`; o Python já enviar decimais com vírgula (tirar a regra da vírgula do prompt).
