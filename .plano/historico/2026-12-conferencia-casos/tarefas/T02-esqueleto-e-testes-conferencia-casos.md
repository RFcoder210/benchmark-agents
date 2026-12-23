# T02 — Esqueleto e testes de afirmacoes_erradas_sobre_casos()

**Fase:** 1 — Função e testes
**Porte:** P
**Depende de:** T01
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
A T01 deixou em `redator.py` as partes prontas da terceira verificação do analista (`PALAVRAS_SITUACAO`, `QUANTIFICADORES`, `pares_no_trecho()`, `contagens_por_situacao()`, `SITUACOES_DE_CASO`, `fato_da_contagem()`, `fato_do_caso()`). Falta a função central, `afirmacoes_erradas_sobre_casos(texto, fatos)`, que o **usuário** vai escrever na T03 (projeto de aprendizado: as partes centrais são dele). Esta tarefa prepara o terreno, como a T04 do plano anterior fez para a régua: esqueleto com contrato e roteiro, testes que falham de propósito até a T03 e uma validação provisória do roteiro (que também dá a prévia nas 6 análises gravadas, a ser conferida pelo usuário na T04).

## Arquivos para ler
- `redator.py` — a seção "VERIFICAÇÃO DAS AFIRMAÇÕES SOBRE OS CASOS" (T01) e o esqueleto/docstring de `afirmacoes_erradas_da_regua()` (modelo de contrato e roteiro).
- `testar_redator.py` — o bloco `t_afirmacoes` (modelo de testes da função do usuário, inclusive a leitura das análises reais) e o bloco "partes prontas dos casos" (T01).
- `.plano/tarefas/T01-partes-prontas-conferencia-casos.md` — seção Resultado (ajustes feitos nas partes prontas, se houver).

## O que fazer
1. Em `redator.py`, no fim da seção dos casos, crie o **esqueleto** `afirmacoes_erradas_sobre_casos(texto, fatos)` que levanta `NotImplementedError("Tarefa T03: escreva esta função")`, com docstring de contrato e roteiro:
   - Contrato: lista de dicionários `{"trecho": <trecho como está no texto>, "fato": <o que os fatos dizem>}`, na ordem do texto; lista vazia se nada contradiz os fatos ou se `fatos` não tem `"comparacao"`. Um mesmo trecho entra no máximo uma vez.
   - Roteiro:
     a. Prepare: `comparacao = fatos.get("comparacao")` (sem ela, devolva `[]`); `contagens = contagens_por_situacao(fatos)`; `total = len(comparacao["casos"])`; um dicionário `situacoes` de código -> conjunto `{situacao_nova, situacao_base}`.
     b. Para cada trecho de `frases_do_texto(texto)` e cada `(item, categoria)` de `pares_no_trecho(trecho, total)`:
        - se `item` é número (`isinstance(item, int)`) e não está em `contagens[categoria]`: o fato é `fato_da_contagem(categoria, fatos)`;
        - se `item` é código de caso: pule se o código não está em `situacoes`, se `tem_negacao(trecho)` ou se a categoria não está em `SITUACOES_DE_CASO`; senão, se nenhuma situação real do caso está em `SITUACOES_DE_CASO[categoria]` (interseção de conjuntos vazia), o fato é `fato_do_caso(item, fatos)`.
     c. No primeiro erro do trecho, acrescente `{"trecho", "fato"}` e passe ao trecho seguinte.
   - Conceitos: laço `for` dentro de laço, `isinstance()`, conjunto (`set`) e interseção (`&`), dicionário por compreensão, `break`.
2. **Antes** de escrever os testes no projeto, valide o roteiro: implemente-o num arquivo temporário **fora do repositório** (no diretório temporário da sessão), rode-o contra os casos do passo 3 e contra as 6 análises gravadas e confirme os resultados. Se algum caso do passo 3 não bater, ajuste as **partes prontas** da T01 (registrando no Resultado), nunca o resultado esperado. Apague o arquivo temporário: a solução **não** fica em `redator.py`.
   - Para as análises: para cada `resultados/analises/analise_v15-repeticao_vs_v15_*.md`, o texto do modelo é o que fica depois de `## Análise (redigida pelo modelo)` e antes da primeira linha que começa com `## Verificação dos números` ou `## Como foi gerada` (o arquivo de 06/12 não tem a primeira). Prévia esperada pelo plano: 06/12 -> 0; 08/12 174959 -> 1; 180114 -> 0; 182005 -> 1; 183716 -> 0; 14/12 124034 -> 0. Se a prévia for diferente, **não** ajuste nada por causa dela: só registre no Resultado a lista real (arquivo, trecho, fato); quem decide é o usuário, na T04.
3. Em `testar_redator.py`, acrescente o bloco `bloco("afirmacoes_erradas_sobre_casos", ...)`, cada verificação dentro do bloco, com os **fatos reais** (`fatos`) e `a = redator.afirmacoes_erradas_sobre_casos`:
   | Texto | Acusações esperadas |
   |---|---|
   | "Todos os 15 casos permaneceram estáveis." | 1 (fato contém "14") |
   | "Os 14 casos estáveis e o 1 sensível não mudaram." | 0 |
   | "Há 14 casos estáveis ✓." | 0 |
   | "Há 15 casos estáveis ✓." | 1 |
   | "Nenhum caso é estável ✗." | 0 |
   | "Há 2 casos sensíveis." | 1 |
   | "Nenhum caso mudou." | 0 |
   | "3 casos mudaram." | 1 |
   | "Os 15 casos que não mudaram seguem iguais." | 0 |
   | "Não houve ganho de casos estáveis (valor 0)." | 0 |
   | "Houve 2 ganhos de casos estáveis." | 1 |
   | "Perdas de casos estáveis: 0." | 0 |
   | "O C08 é estável." | 1 (fato contém "C08" e "sensível") |
   | "O C08 é sensível." | 0 |
   | "O C01 é estável ✓." | 0 |
   | "O C01 é sensível." | 1 |
   | "O C08 não é estável." | 0 (negação: não julgado) |
   | "O C99 é estável." | 0 (caso inexistente) |
   | "A versão acertou 44/45 casos e 987 foram perdidos." | 0 |
   | "Um erro ocorreu em C08, ordem invertida." | 0 |
   | "Todos os 15 casos são estáveis e o C08 é estável ✓." | 1 (o trecho entra uma vez só) |
   | "Todos os 15 casos permaneceram estáveis. O C08 é estável." | 2 (dois trechos, na ordem do texto) |
   - `a("Todos os casos permaneceram estáveis.", {})` -> `[]` (sem comparação).
   - Cópia (`copy.deepcopy(fatos)`) em que o C08 tem `situacao_nova = "estável ✓"` e `mudou = True`: "O C08 é estável ✓." -> 0; "O C08 é sensível." -> 0 (vale a base); "O C08 é estável ✗." -> 1; "1 caso mudou." -> 0; "Nenhum caso mudou." -> 1.
   - **Não** acrescente ainda verificações com as análises gravadas: elas entram na T05, com o veredito do usuário.
4. No topo de `testar_redator.py`, acrescente ao comentário: até a T03, as verificações de `afirmacoes_erradas_sobre_casos` falham de propósito.
5. Rode `testar_redator.py`, `testar_analisar.py` e `testar_analise.py`.

## Arquivos a criar ou alterar
- `redator.py`
- `testar_redator.py`

## Critério de pronto (verificável)
- [ ] `.venv/Scripts/python testar_redator.py`: todas as verificações antigas e as da T01 passam; **só** as de `afirmacoes_erradas_sobre_casos` falham (o Resultado traz o "X/Y verificações passaram" e o nome da falha).
- [ ] `.venv/Scripts/python testar_analisar.py` -> 43/43 e `testar_analise.py` -> 43/43.
- [ ] `grep -n "NotImplementedError" redator.py` mostra só o esqueleto de `afirmacoes_erradas_sobre_casos`.
- [ ] O Resultado traz a evidência do passo 2: a saída da implementação provisória para cada linha da tabela e para as 6 análises (arquivo, número de acusações, trecho e fato), e a confirmação de que o arquivo provisório foi apagado.
- [ ] `git status --short` mostra só `redator.py` e `testar_redator.py` (além de `.plano/`).

## Não alterar
- `resultados/` inteiro (as análises gravadas são registro histórico e dados de referência).
- `PROMPT_ANALISTA`, `numeros_sem_lastro()`, a seção da régua, `fatos.py`, `analisar.py`, `app_pages/analise.py`.
- Verificações existentes de `testar_redator.py`, inclusive as da T01.

## Cuidados
- Não deixe a solução da função do usuário no projeto (CLAUDE.md, seção 1).
- O hook `testar-ao-editar` vai mostrar FALHA nas verificações novas: é esperado até a T03.
- Não abra o conjunto oculto; não chame o modelo.
- `export PYTHONIOENCODING=utf-8` no Git Bash antes de rodar os testes (✓ e ✗).

## Resultado
(preenchido pelo executor ao terminar: o que foi feito, arquivos alterados, evidência da verificação)

### Resultado (executor, 17/12/2026)
- `redator.py`: esqueleto `afirmacoes_erradas_sobre_casos()` (contrato + roteiro, `NotImplementedError("Tarefa T03...")`). `testar_redator.py`: bloco `afirmacoes_erradas_sobre_casos` (22 linhas da tabela, sem comparação, cópia com C08 alterado) e comentário no topo. Partes prontas da T01 não precisaram de ajuste.
- Passo 2 (implementação provisória fora do repositório, **apagada**): as 22 linhas da tabela, o caso `{}` e as 5 da cópia do C08 bateram com o esperado. Análises gravadas (prévia, sem ajustes): 06/12 193459 -> 0; 08/12 174959 -> 1 ("Todos os 15 casos que foram testados permaneceram estáveis" | estáveis: 14 estáveis ✓ e 0 estáveis ✗ na versão; 14 estáveis ✓ e 0 estáveis ✗ na base); 180114 -> 0; 182005 -> 1 ("Todos os casos permaneceram estáveis" | mesmo fato); 183716 -> 0; 14/12 124034 -> 0. Igual à prévia do plano.
- `testar_redator.py`: 126/127; única falha: `afirmacoes_erradas_sobre_casos (exceção) -> NotImplementedError('Tarefa T03: escreva esta função')` (o bloco para na primeira chamada, por isso conta 1 falha). `testar_analisar.py` 43/43; `testar_analise.py` 43/43.
- `grep NotImplementedError redator.py`: só a linha 506 (o esqueleto). `git status --short`: só `redator.py` e `testar_redator.py`.
