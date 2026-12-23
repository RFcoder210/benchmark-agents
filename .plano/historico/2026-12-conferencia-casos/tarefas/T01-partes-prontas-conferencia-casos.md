# T01 — Partes prontas da conferência dos casos (palavras, pares, contagens)

**Fase:** 1 — Função e testes
**Porte:** M
**Depende de:** nenhuma
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
O agente analista (`redator.py`) confere hoje os números do texto do modelo (`numeros_sem_lastro()`) e as frases sobre a régua (`afirmacoes_erradas_da_regua()`), mas não **a quem o número se refere**: "Todos os 15 casos permaneceram estáveis" passou, embora fossem 14 estáveis ✓ e 1 sensível (o C08). O objetivo é uma terceira verificação, por palavras e só informativa, para contagens por situação e para a situação de um caso citado (`C01`…`C15`). Esta tarefa escreve as **partes prontas** (as que o usuário não vai escrever): listas de palavras, a extração dos pares item → situação e as contagens dos fatos. A função central fica para T02 (esqueleto) e T03 (usuário).

## Arquivos para ler
- `redator.py` — seção "VERIFICAÇÃO DAS AFIRMAÇÕES SOBRE A RÉGUA" (por volta das linhas 138–325): estilo dos comentários, `frases_do_texto()`, `tem_negacao()`.
- `fatos.py` — docstring de `comparar_com_base()` (por volta da linha 345): `comparacao["casos"]` é uma lista de `{"caso", "base", "nova", "situacao_base", "situacao_nova", "mudou"}`; as situações são exatamente `"estável ✓"`, `"estável ✗"` e `"sensível"`; `comparacao["ganhos"]` e `["perdas"]` são listas de códigos.
- `testar_redator.py` — `conferir()`, `bloco()`, os fatos reais `fatos = modulo_fatos.montar_fatos("v15-repeticao", "v15")` e o bloco `t_regua` (modelo de bloco de partes prontas).

## O que fazer
1. Em `redator.py`, logo depois de `afirmacoes_erradas_da_regua()` e antes de "Partes prontas (executor)", crie a seção `# VERIFICAÇÃO DAS AFIRMAÇÕES SOBRE OS CASOS`, com um comentário de abertura no estilo da seção da régua (a ideia, com o exemplo "15 casos estáveis") e, comentadas em português, para iniciante:
   - `PALAVRAS_SITUACAO`: lista **ordenada** de tuplas `(categoria, regex)`, testadas sobre o texto em minúsculas, com `\b` no início; no fim, `\b` só depois de letra (nunca depois de ✓ ou ✗, que não são caracteres de palavra: `✓\b` falharia antes de espaço ou do fim do texto). Ordem e conteúdo mínimos:
     1. `"ganhos"`: `ganhos?` seguido, opcionalmente, de ` de casos estáveis` e de ` ✓`;
     2. `"perdas"`: `perdas?`, idem (**não** inclua "perdid": "987 foram perdidos" não é perda de caso);
     3. `"não mudaram"`: `não mudaram`, `não mudou`, `inalterad\w*`;
     4. `"mudaram"`: `mudaram`, `mudou` (**não** inclua "mudança");
     5. `"estável ✓"`: `estáve(l|is)` seguido de ` ✓`, ` corret\w*` ou ` cert\w*`;
     6. `"estável ✗"`: `estáve(l|is)` seguido de ` ✗` ou ` errad\w*`;
     7. `"sensível"`: `sensíve(l|is)`;
     8. `"estáveis"`: `estáve(l|is)` (sem qualificador).
   - `QUANTIFICADORES`: lista de `(regex, valor)`: `\bnenhuma?\b` -> 0; `\bnão houve\b` -> 0; `\btodos os (\d+ )?casos\b` -> `"total"` (o total de casos, passado à função).
   - `DISTANCIA_MAXIMA = 5` (palavras entre o item e a palavra de situação).
   - `pares_no_trecho(trecho, total)`: devolve a lista de pares `(item, categoria)`, **sem repetição**, na ordem em que o item aparece no trecho. Passos:
     a. `t = trecho.lower()`.
     b. Categorias: para cada `(categoria, regex)` de `PALAVRAS_SITUACAO`, na ordem, ache as ocorrências em `t` e guarde `(início, fim, categoria)`; em seguida, troque o trecho casado em `t` por espaços **do mesmo tamanho** (as posições não mudam e "estáveis" não casa de novo dentro de "ganho de casos estáveis").
     c. Itens: quantificadores (valor 0 ou `total`); códigos `\bc\d{2}\b` (devolvidos em maiúsculas, `"C08"`); números inteiros que não fazem parte de palavra (`v15`, `c08`), de fração (`44/45`: nenhum dos dois) nem de decimal (`7,08` e `7.08`: nenhum dos dois). Procure os itens no texto em minúsculas original (antes do passo b).
     d. Para cada item, a categoria mais próxima: conte as palavras (`\w+`) no texto entre o fim do item e o início da categoria (ou entre o fim da categoria e o início do item). Fica a de menor contagem; empate, a que vem **depois** do item. Sem categoria a no máximo `DISTANCIA_MAXIMA` palavras, o item é descartado.
   - `contagens_por_situacao(fatos)`: a partir de `fatos["comparacao"]`, devolve um dicionário `categoria -> set` de valores aceitos: `"estável ✓"`, `"estável ✗"`, `"sensível"` = contagem em `situacao_nova` e em `situacao_base`; `"estáveis"` = {✓ da versão, ✓+✗ da versão, ✓ da base, ✓+✗ da base}; `"mudaram"` = {casos com `mudou` True}; `"não mudaram"` = {os demais}; `"ganhos"` = {len(ganhos)}; `"perdas"` = {len(perdas)}.
   - `SITUACOES_DE_CASO = {"estável ✓": {"estável ✓"}, "estável ✗": {"estável ✗"}, "sensível": {"sensível"}, "estáveis": {"estável ✓", "estável ✗"}}`.
   - `fato_da_contagem(categoria, fatos)`: texto curto com o real; para as categorias de situação, `"<categoria>: N na versão, M na base"` (para `"estáveis"`: `"estáveis: N estáveis ✓ e K estáveis ✗ na versão; ... na base"`); para as demais, `"<categoria>: N"` (ganhos e perdas com a lista entre parênteses, se não vazia).
   - `fato_do_caso(codigo, fatos)`: `"<codigo>: <situação> na versão, <situação> na base"`.
2. Em `testar_redator.py`, acrescente o bloco `bloco("partes prontas dos casos", ...)` com os **fatos reais** (14 estáveis ✓, 0 ✗, 1 sensível C08, 0 mudaram, 15 não mudaram, 0 ganhos, 0 perdas; total 15). `pares_no_trecho(texto, 15)` deve dar:
   | Trecho | Pares esperados |
   |---|---|
   | `"14 estáveis, 1 sensível (C08)"` | `[(14, "estáveis"), (1, "sensível"), ("C08", "sensível")]` |
   | `"Não houve ganho de casos estáveis (valor 0)"` | `[(0, "ganhos")]` |
   | `"Ganhos de casos estáveis: 0"` | `[(0, "ganhos")]` |
   | `"A condição de perdas de casos estáveis também não foi atingida (valor 0)"` | `[(0, "perdas")]` |
   | `"Todos os 15 casos que foram testados permaneceram estáveis"` | `[(15, "estáveis")]` |
   | `"Todos os casos permaneceram estáveis"` | `[(15, "estáveis")]` |
   | `"Todos os 15 casos que não mudaram permaneceram inalterados"` | `[(15, "não mudaram")]` |
   | `"Nenhum caso mudou entre a base e a versão"` | `[(0, "mudaram")]` |
   | `"Há 15 casos estáveis ✓"` | `[(15, "estável ✓")]` |
   | `"0 estáveis ✗"` | `[(0, "estável ✗")]` |
   | `"O C08 é estável"` | `[("C08", "estáveis")]` |
   | `"A versão acertou 44/45 casos e 987 foram perdidos"` | `[]` |
   | `"Tempo médio: 7,08 s"` | `[]` |
   | `"com todas as condições cumpridas exceto a de ganhos de casos estáveis"` | `[]` |
   | `"Um erro ocorreu em C08, ordem invertida, tipo ação"` | `[]` |
   | `"A régua decidiu MANTER v15"` | `[]` |
   | `"Não houve mudança significativa"` | `[]` |

   E mais: `contagens_por_situacao(fatos)` dá `{"estável ✓": {14}, "estável ✗": {0}, "sensível": {1}, "estáveis": {14}, "mudaram": {0}, "não mudaram": {15}, "ganhos": {0}, "perdas": {0}}`; com uma cópia (`copy.deepcopy`) em que o C08 tem `situacao_nova = "estável ✓"` e `mudou = True`, `"estável ✓"` vira {14, 15}, `"sensível"` {0, 1}, `"mudaram"` {1} e `"não mudaram"` {14}; `fato_da_contagem("estável ✓", fatos)` contém "14"; `fato_do_caso("C08", fatos)` contém "C08" e "sensível".
3. Rode `testar_redator.py`, `testar_analisar.py` e `testar_analise.py` (com `export PYTHONIOENCODING=utf-8` no Git Bash). Se algum par da tabela não bater, ajuste as **partes prontas** (regex, ordem, distância) e registre o ajuste no Resultado; nunca a tabela.

## Arquivos a criar ou alterar
- `redator.py`
- `testar_redator.py`

## Critério de pronto (verificável)
- [ ] `.venv/Scripts/python testar_redator.py` -> "N/N verificações passaram", código de saída 0, com N maior que 105 (número no Resultado).
- [ ] `.venv/Scripts/python testar_analisar.py` -> 43/43 e `testar_analise.py` -> 43/43.
- [ ] `grep -n "def pares_no_trecho\|def contagens_por_situacao\|def fato_da_contagem\|def fato_do_caso\|PALAVRAS_SITUACAO = \|SITUACOES_DE_CASO = " redator.py` acha as 6 definições.
- [ ] `git status --short` mostra só `redator.py` e `testar_redator.py` (além de `.plano/`).

## Não alterar
- `PROMPT_ANALISTA`, `numeros_do_texto()`, `numeros_sem_lastro()`, `numeros_permitidos()`, `fatos_em_texto()`, a seção da régua (inclusive `frases_do_texto()` e `afirmacoes_erradas_da_regua()`).
- `fatos.py`, `analisar.py`, `app_pages/analise.py`, `agente.py`.
- `resultados/` inteiro (CSV, brutos, `resultados/analises/*.md`).
- Verificações existentes de `testar_redator.py`.

## Cuidados
- **Não** escreva `afirmacoes_erradas_sobre_casos()`: é a T02 (esqueleto) e a T03 (usuário).
- Não abra o conjunto oculto (`casos/casos_ocultos.json`); não chame o modelo.
- `re` já está importado em `redator.py`; nenhuma biblioteca nova.
- Os símbolos ✓ e ✗ são caracteres Unicode: no Git Bash, use `export PYTHONIOENCODING=utf-8` antes de rodar os testes.
- Comentários em português, explicando o propósito de cada bloco (o usuário está aprendendo Python).

## Resultado
Feito: seção "VERIFICAÇÃO DAS AFIRMAÇÕES SOBRE OS CASOS" em `redator.py` (PALAVRAS_SITUACAO, QUANTIFICADORES, DISTANCIA_MAXIMA, SITUACOES_DE_CASO, pares_no_trecho, contagens_por_situacao, fato_da_contagem, fato_do_caso) e bloco "partes prontas dos casos" em `testar_redator.py`. Todos os 17 pares da tabela bateram de primeira, sem ajuste.
Verificação: testar_redator 126/126 (antes 105), testar_analisar 43/43, testar_analise 43/43; grep acha as 6 definições; git status só redator.py e testar_redator.py.
