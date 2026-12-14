# T03 — Rebaixar os títulos do modelo para ###

**Fase:** 1 — Consertos 1 a 3 (Python, sem modelo)
**Porte:** M
**Depende de:** T02
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
O prompt do analista pede ao modelo cinco seções com títulos `## Resumo`, `## O que mudou` etc. No arquivo gravado por `analisar.py`, esses títulos ficam no mesmo nível de `## Análise (redigida pelo modelo)`, e a página "Análise" mostra o texto cru com `st.markdown`, onde eles competem com o `st.subheader`. O conserto é em Python, sem mudar o prompt: uma função `rebaixar_titulos()` em `redator.py`, aplicada dentro de `redator.redigir()`. Como `analisar.py` e `app_pages/analise.py` recebem o texto de `redigir()`, os dois ficam corretos sem serem alterados.

## Arquivos para ler
- `redator.py` — `redigir()` (o texto sai com `.strip()`).
- `analisar.py` — `montar_markdown()` (onde o texto do modelo entra) e `main()`.
- `app_pages/analise.py` — trecho do botão "Gerar análise" (usa `redator.redigir`).
- `testar_redator.py`, `testar_analisar.py` (bloco `t_modelo_falso`), `testar_analise.py` (função `texto_falso` e os testes do botão com redator falso).

## O que fazer
1. Em `redator.py`, crie `rebaixar_titulos(texto)`:
   - percorre o texto linha a linha; uma linha é título se começa com 1 a 6 `#` seguidos de espaço (`re.match(r"^(#{1,6})\s", linha)`);
   - título de nível 1 ou 2 vira nível 3; nível 3, 4 ou 5 desce um nível; nível 6 fica 6;
   - o resto da linha (o texto do título) é mantido; linhas que não são título ficam iguais;
   - linhas dentro de um bloco de código (entre linhas que começam com ```) não são tocadas;
   - comentários em português, com uma analogia (o usuário está aprendendo Python).
2. Em `redigir()`, aplique `rebaixar_titulos()` ao texto depois do `.strip()`.
3. Em `testar_redator.py`, acrescente verificações:
   - `rebaixar_titulos("## Resumo\nTexto.\n# Geral\n### Sub\n###### Fundo")` == `"### Resumo\nTexto.\n### Geral\n#### Sub\n###### Fundo"`;
   - `"#hashtag"` (sem espaço) e `"Texto com ## no meio"` não mudam;
   - dentro de um bloco de código, `## x` não muda;
   - `redigir()` com um `chamar` falso que devolve `"## Resumo\nOk."` devolve texto que começa com `"### Resumo"`.
4. Em `testar_analisar.py`, no bloco do modelo falso (ou num bloco novo no mesmo estilo), faça o redator falso devolver um texto com `## Resumo` e confira que o arquivo gravado contém `### Resumo` e que nenhuma linha do trecho entre `## Análise (redigida pelo modelo)` e `## Verificação dos números` começa com `## ` ou `# `.
5. Em `testar_analise.py`, faça um redator falso devolver `## Resumo` e confira que o markdown exibido na página contém `### Resumo` e não contém uma linha `## Resumo`. Sem enfraquecer as verificações existentes (o texto falso atual, com "987", continua sendo usado onde já é).
6. Rode `testar_redator.py`, `testar_analisar.py` e `testar_analise.py`.

## Arquivos a criar ou alterar
- `redator.py`
- `testar_redator.py`
- `testar_analisar.py`
- `testar_analise.py`

## Critério de pronto (verificável)
- [ ] `.venv/Scripts/python testar_redator.py`, `testar_analisar.py` e `testar_analise.py` terminam com "N/N verificações passaram" e código de saída 0, cada um com mais verificações que antes da tarefa (registre os números no Resultado).
- [ ] `git diff --stat` mostra só os quatro arquivos acima (além de `.plano/`); `analisar.py` e `app_pages/analise.py` sem mudança.
- [ ] Nenhum arquivo novo em `resultados/analises/` depois dos testes (`git status --short resultados/` vazio).

## Não alterar
- `PROMPT_ANALISTA` (os títulos `##` continuam sendo pedidos ao modelo; o Python os rebaixa).
- `analisar.py`, `app_pages/analise.py`, `fatos.py`, `resultados/*`.
- `numeros_do_texto()`, `numeros_sem_lastro()`, `numeros_permitidos()`.
- Verificações existentes dos três testes (só acrescente).

## Cuidados
- Nos testes, o modelo é sempre falso (`redator.chamar_modelo` trocado; `redator.ollama.chat` trocado por função que falha). Nunca clique em "Gerar análise" com o modelo real.
- Os testes de `testar_analisar.py` gravam numa pasta temporária; não deixe arquivo em `resultados/analises/`.
- Não abra o conjunto oculto.

## Resultado
(preenchido pelo executor ao terminar: o que foi feito, arquivos alterados, evidência da verificação)

Feito: `rebaixar_titulos()` em redator.py, aplicada em `redigir()` após o `.strip()`. Testes acrescentados nos três arquivos.
Evidência: testar_redator 52 -> 58/58; testar_analisar 32 -> 35/35; testar_analise 38 -> 40/40; todos com código 0. `git status --short resultados/` vazio; analisar.py e app_pages/analise.py intactos.
Observação: 1 correção durante o trabalho (teste usava `redigir({})`, que exige fatos reais; passou a usar `fatos`).
