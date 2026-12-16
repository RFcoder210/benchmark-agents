# T01 — Casos sensíveis e estáveis em fatos_em_texto()

**Fase:** 1 — Consertos 1 a 3 (Python, sem modelo)
**Porte:** P
**Depende de:** nenhuma
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
O agente analista do eval (`fatos.py` calcula, `redator.py` envia os fatos em texto ao modelo local `qwen3:4b-instruct`) foi testado em 08/12/2026. O texto enviado ao modelo só diz "Casos que não mudaram: 15", e o modelo escreveu "os 15 casos permaneceram estáveis", embora o C08 seja sensível (acerta em algumas ordens dos exemplos e erra em outras). Esta tarefa faz o Python dizer ao modelo quais casos são estáveis e quais são sensíveis, na versão e na base. O `PROMPT_ANALISTA` não muda.

## Arquivos para ler
- `redator.py` — `fatos_em_texto()` e `_linhas_resumo()`.
- `fatos.py` — `comparar_com_base()` (linhas 345 em diante): cada item de `fatos["comparacao"]["casos"]` tem `caso`, `base`, `nova`, `situacao_base`, `situacao_nova`, `mudou`.
- `comparar_versoes.py` — `situacao()`: devolve exatamente `"estável ✓"` (3/3), `"estável ✗"` (0/3) ou `"sensível"` (1 ou 2 de 3).
- `testar_redator.py` — formato dos testes (`conferir`, `bloco`) e o dicionário `pequeno`.

## O que fazer
1. Em `redator.py`, crie a função auxiliar `situacao_dos_casos(casos, chave)` que recebe a lista `fatos["comparacao"]["casos"]` e a chave (`"situacao_nova"` ou `"situacao_base"`) e devolve o texto, nesta forma exata:
   `estável ✓ 14, estável ✗ 0, sensível 1 (C08)`
   - As três contagens aparecem sempre, nesta ordem, mesmo quando zero.
   - Depois de "sensível N", entre parênteses, os casos sensíveis em ordem alfabética, separados por ", " (vírgula e espaço). Sem sensíveis: só `sensível 0`, sem parênteses.
   - Comente o código em português (o usuário está aprendendo Python): explique a contagem com dicionário e a lista ordenada.
2. Em `fatos_em_texto()`, logo depois da linha `Casos que não mudaram: N`, acrescente duas linhas:
   - `Situação dos casos na versão: <texto de situacao_dos_casos(..., "situacao_nova")>`
   - `Situação dos casos na base: <texto de situacao_dos_casos(..., "situacao_base")>`
   Mantenha todas as linhas existentes como estão.
3. Em `testar_redator.py`, acrescente um bloco de verificações (sem modelo), por exemplo `bloco("situação dos casos", ...)`:
   - com os fatos reais de `v15-repeticao` × `v15` (já montados no topo do teste): o texto contém `Situação dos casos na versão: estável ✓ 14, estável ✗ 0, sensível 1 (C08)` e a mesma frase para a base;
   - com o dicionário `pequeno`: a versão tem `estável ✓ 1, estável ✗ 0, sensível 0` e a base `estável ✓ 0, estável ✗ 0, sensível 1 (C01)`;
   - `situacao_dos_casos()` com uma lista sintética de 3 casos (um de cada situação, fora de ordem alfabética) devolve os sensíveis em ordem alfabética;
   - `numeros_sem_lastro("Há 14 casos estáveis ✓ e 1 sensível.", fatos)` devolve `[]` (os números novos passaram a ter lastro).
4. Rode `.venv/Scripts/python testar_redator.py`, `testar_analisar.py` e `testar_analise.py` (com `export PYTHONIOENCODING=utf-8` antes, no Git Bash).

## Arquivos a criar ou alterar
- `redator.py`
- `testar_redator.py`

## Critério de pronto (verificável)
- [ ] `.venv/Scripts/python testar_redator.py` termina com "N/N verificações passaram" (N maior que 34) e código de saída 0.
- [ ] `.venv/Scripts/python testar_analisar.py` -> "32/32 verificações passaram"; `.venv/Scripts/python testar_analise.py` -> "38/38 verificações passaram".
- [ ] `.venv/Scripts/python -c "import fatos, redator; print(redator.fatos_em_texto(fatos.montar_fatos('v15-repeticao','v15')))"` mostra as duas linhas "Situação dos casos ..." com `sensível 1 (C08)`.
- [ ] `git diff --stat` mostra só `redator.py` e `testar_redator.py` (além de `.plano/`).

## Não alterar
- `PROMPT_ANALISTA`, `numeros_do_texto()`, `numeros_sem_lastro()` e `numeros_permitidos()` em `redator.py`.
- `fatos.py`, `comparar_versoes.py`, `resultados/resultados.csv`, `resultados/brutos_*.json`, `resultados/analises/*`.
- As verificações já existentes em `testar_redator.py` (só acrescente).

## Cuidados
- Nunca abra `casos/casos_ocultos.json` nem use rótulos terminados em `-oculto` (o hook `proteger-oculto` bloqueia).
- Não chame o modelo: o teste já troca `redator.ollama.chat` por uma função que falha.
- Use os textos de situação exatamente como `comparar_versoes.situacao()` os devolve (com ✓ e ✗); não traduza nem simplifique.
- Arquivos em UTF-8.

## Resultado
**CONCLUIDA em 14/12/2026 (commit a5503d0).** Preenchido em 16/12/2026, a pedido do usuário, a partir do commit; as verificações foram refeitas nessa data sobre o código exato de a5503d0 (cópia temporária com `git worktree`, usando a pasta `resultados/` atual).

- **O que foi feito:** nova função `situacao_dos_casos(casos, chave)` em `redator.py`. Ela conta quantos casos estão em cada situação ("estável ✓", "estável ✗", "sensível", nos textos de `comparar_versoes.situacao()`) e lista os sensíveis em ordem alfabética. `fatos_em_texto()` passou a acrescentar duas linhas logo depois de "Casos que não mudaram": "Situação dos casos na versão" (`situacao_nova`) e "Situação dos casos na base" (`situacao_base`).
- **Arquivos alterados:** `redator.py` (+21) e `testar_redator.py` (+21, 6 verificações novas, só acrescentadas), além de `.plano/` (AMBIENTE, CRONOGRAMA, ESTADO).
- **Evidências (refeitas em 16/12/2026 sobre a5503d0):**
  - [x] `testar_redator.py` -> "40/40 verificações passaram", rc=0 (eram 34).
  - [x] `testar_analisar.py` -> "32/32"; `testar_analise.py` -> "38/38"; ambos rc=0.
  - [x] `fatos_em_texto(montar_fatos('v15-repeticao','v15'))` mostra "Situação dos casos na versão: estável ✓ 14, estável ✗ 0, sensível 1 (C08)" e a mesma linha para a base.
  - [x] `git show --stat a5503d0`: só `redator.py` e `testar_redator.py` fora de `.plano/`.
- Itens de "Não alterar" respeitados: `PROMPT_ANALISTA` e as funções de números não mudaram; `fatos.py`, `comparar_versoes.py` e `resultados/` não estão no commit.
