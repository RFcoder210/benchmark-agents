# T02 — Decimais com vírgula nos fatos enviados ao modelo

**Fase:** 1 — Consertos 1 a 3 (Python, sem modelo)
**Porte:** P
**Depende de:** T01
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
O texto dos fatos que `redator.fatos_em_texto()` envia ao modelo local escreve decimais com ponto (`tempo médio: 7.08 s`), e hoje o prompt pede ao modelo que troque por vírgula. O padrão do projeto é a vírgula decimal; o conserto robusto é o Python já enviar `7,08`. A verificação `numeros_sem_lastro()` precisa continuar aceitando o número citado com vírgula (inclusive arredondado, como `7,1`) e apontando número inventado. O `PROMPT_ANALISTA` NÃO muda nesta tarefa (eventual retirada da regra da vírgula do prompt fica para a T07, medida à parte).

## Arquivos para ler
- `redator.py` — `_linhas_resumo()` (a linha de tempo e tokens), `fatos_em_texto()`, `numeros_permitidos()` e `numeros_sem_lastro()`.
- `analisar.py` — `_virgula()` (referência de formatação; não importe de `analisar.py`, que já importa `redator.py`: seria importação circular).
- `testar_redator.py` — o dicionário `pequeno` (tempos 2.5, 2.0, 9.0, 1.5, 8.0) e os testes de `numeros_sem_lastro`.

## O que fazer
1. Antes de mudar o código, guarde a lista de referência: `.venv/Scripts/python -c "import fatos, redator; print(redator.numeros_permitidos(fatos.montar_fatos('v15-repeticao','v15')))"` (anote a saída no Resultado).
2. Em `redator.py`, crie a função `virgula(valor)`: número com vírgula decimal (`7.08` -> `"7,08"`, `44` -> `"44"`); `None` -> `"não disponível"`. Comentário em português explicando o propósito.
3. Em `_linhas_resumo()`, use `virgula()` em `tempo_medio_s`, `tempo_medio_sem_primeira_s`, `tempo_max_s` e `tokens_medios`. Confira se algum outro número com casas decimais chega ao texto (por exemplo, valores de condição ou `subida_alvo`); se chegar, formate também.
4. Garanta que nenhum número decimal do texto fique colado a outro número por vírgula sem espaço (as listas continuam separadas por ", ").
5. Em `testar_redator.py`, acrescente verificações (sem modelo):
   - fatos reais: o texto de `fatos_em_texto()` contém `7,08` e não contém `7.08`; nenhum trecho `\d\.\d` sobra no texto (use `re.search`);
   - dicionário `pequeno`: contém `2,5 s` e `9,0 s` (ou o formato que `str()` der para `9.0`, com vírgula);
   - `numeros_permitidos(fatos)` é igual à lista de referência do passo 1 (cole a lista no teste);
   - `numeros_sem_lastro("Tempo de 7,08 s e 7,1 s.", fatos) == []`;
   - `numeros_sem_lastro("Tempo de 7.08 s.", fatos) == []` (o modelo ainda pode escrever com ponto);
   - `numeros_sem_lastro("Tempo de 9,99 s.", fatos) == ["9,99"]`;
   - `virgula(None) == "não disponível"` e `virgula(7.08) == "7,08"`.
6. Rode `testar_redator.py`, `testar_analisar.py` e `testar_analise.py`.

## Arquivos a criar ou alterar
- `redator.py`
- `testar_redator.py`

## Critério de pronto (verificável)
- [ ] `.venv/Scripts/python testar_redator.py` -> "N/N verificações passaram", código de saída 0, com as verificações novas listadas.
- [ ] `.venv/Scripts/python testar_analisar.py` -> "32/32 verificações passaram"; `.venv/Scripts/python testar_analise.py` -> "38/38 verificações passaram".
- [ ] A saída de `numeros_permitidos()` para `v15-repeticao` × `v15` é igual antes e depois (as duas listas no Resultado).
- [ ] `git diff --stat` mostra só `redator.py` e `testar_redator.py` (além de `.plano/`).

## Não alterar
- `PROMPT_ANALISTA` (nem a regra "Escreva decimais com vírgula", que fica até a T07).
- `numeros_do_texto()` e `numeros_sem_lastro()` (escritas para o usuário em 06/12/2026; se parecerem precisar de mudança, pare e registre pendência).
- `fatos.py`, `analisar.py`, `resultados/*`.
- Verificações existentes de `testar_redator.py`; a única que pode ser ajustada é alguma que exija o ponto decimal no texto dos fatos (registre no Resultado).

## Cuidados
- `fatos` (o dicionário) continua com floats: só o texto enviado ao modelo muda. `numeros_permitidos()` junta o JSON (com ponto) e o texto (com vírgula) e converte tudo para float; por isso a lista não deve mudar.
- Não chame o modelo; não abra o conjunto oculto.

## Resultado
(preenchido pelo executor ao terminar: o que foi feito, arquivos alterados, evidência da verificação)

Feito: `virgula()` criada em redator.py; usada em tempo médio, sem a 1ª resposta, máximo, tokens médios, subida_alvo e valor/limite das condições. Acrescentado o bloco `virgula` (12 verificações) em testar_redator.py; nenhuma verificação existente alterada.
Lista de `numeros_permitidos` antes e depois (idêntica): [0.0, 1.0, 2.0, 3.0, 4.0, 4.8, 5.41, 6.0, 6.52, 7.08, 10.0, 11.0, 14.0, 15.0, 16.0, 18.0, 19.0, 23.0, 24.0, 27.0, 31.41, 32.64, 33.0, 44.0, 45.0, 98.0, 1824.0, 1920.0, 2026.0, 2808.0] (conferida por verificação no teste).
Evidência: testar_redator 52/52, testar_analisar 32/32, testar_analise 38/38, todos rc=0. git status: só redator.py e testar_redator.py (além de .plano/).
