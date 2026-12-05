# T06 — AGUARDA USUÁRIO: escrever o PROMPT_ANALISTA e a verificação de números

**Fase:** 2 — Redator (entrega 2)
**Porte:** P
**Depende de:** T05
**Executor:** AGUARDA USUÁRIO (o usuário escreve; a sessão principal orienta, explica e revisa, sem escrever por ele, salvo pedido explícito)
**Revisão:** nenhuma

## Contexto mínimo
Duas partes centrais do analista, reservadas ao usuário: o **prompt** que diz ao modelo como redigir a análise e a **verificação em Python** de que todo número citado no texto existe nos fatos. A T05 deixou em `redator.py` o roteiro de cada uma e, em `testar_redator.py`, as verificações que hoje falham. O teste não avalia a qualidade do prompt (isso é a T10, com o modelo); avalia só a verificação de números.

## Arquivos para ler
- `redator.py`: roteiros de `PROMPT_ANALISTA`, `numeros_do_texto()` e `numeros_sem_lastro()`; `fatos_em_texto()` (o que o modelo vai receber)
- `testar_redator.py`
- Saída de `.venv\Scripts\python -c "import fatos, redator; print(redator.fatos_em_texto(fatos.montar_fatos('v15-repeticao', 'v15')))"` (para escrever o prompt vendo os fatos reais)
- `CLAUDE.md`, seção 4, "Lições que valem para qualquer versão" (ruído, limiar de 2 a 4 casos)

## O que fazer (o usuário, com orientação)
1. Escrever `PROMPT_ANALISTA` (texto entre aspas triplas), seguindo o roteiro. Sessão principal: explicar o que é um prompt de sistema e por que "use só os números dos fatos" é uma instrução e não uma garantia (daí a verificação).
2. Escrever `numeros_do_texto(texto)`; rodar `.venv\Scripts\python testar_redator.py`. Conceitos: expressão regular (`re.sub`, `re.findall`), lista.
3. Escrever `numeros_sem_lastro(texto, fatos)`; rodar o teste de novo. Conceitos: `float()`, contar casas decimais, `round()`, `any()`, evitar repetição mantendo a ordem.
4. Se o usuário pedir "escreva para mim", a sessão escreve e explica linha a linha, e isso fica registrado no Resultado.

## Arquivos a criar ou alterar
- `redator.py` (o prompt e as duas funções)

## Critério de pronto (verificável)
- [ ] `.venv\Scripts\python testar_redator.py` mostra `N/N verificações passaram` (todas) e termina com código 0.
- [ ] `grep -c "NotImplementedError" redator.py` = 0 e `PROMPT_ANALISTA` não é `None`.

## Não alterar
- `testar_redator.py`
- `fatos.py`
- `resultados/resultados.csv`
- `casos/casos_ocultos.json`

## Cuidados
- Ainda **não** rodar o modelo: a primeira análise real é a T10, depois do script e da página. Se quiser experimentar antes, avisar a sessão, ligar o Ollama 0.40.4 e não haver execução do benchmark em andamento (custo zero, mas ocupa a GPU).
- Não mudar `fatos_em_texto()` para "facilitar" o prompt sem combinar: ela define os números permitidos.

## Resultado
(preenchido ao terminar: quem escreveu, conceitos explicados, saída do teste)
