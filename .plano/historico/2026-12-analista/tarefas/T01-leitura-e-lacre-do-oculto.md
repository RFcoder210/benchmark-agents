# T01 — Leitura dos dados e lacre do oculto (fatos.py, parte 1)

**Fase:** 1 — Módulo de fatos (entrega 1)
**Porte:** M
**Depende de:** nenhuma
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
O projeto vai ganhar um "agente analista do eval": Python calcula os fatos de uma execução do benchmark e um modelo local só redige o texto. Esta tarefa cria a base do módulo `fatos.py`: ler o CSV e os brutos **descartando tudo o que é do conjunto oculto já na leitura**, achar a execução mais recente de um rótulo e contar acertos por caso e sinais das travas. Não há modelo nesta tarefa. O usuário é iniciante em Python: comentários em português, com o propósito de cada bloco e uma analogia no cabeçalho (ex.: "o arquivista que só entrega as pastas liberadas").

## Arquivos para ler
- `comparar_versoes.py` (187 linhas): `NOMES_ORDENS`, `acertos_por_caso()` (regra: `ordem in NOMES_ORDENS` e maior `data`; ela usa `sys.exit` e não filtra `-oculto`, por isso não pode ser usada aqui, só comparada nos testes).
- `benchmark.py`: linhas 26-30 (`PASTA_RESULTADOS`), 92 (`ARQUIVO_CSV`), 192-207 (`salvar_brutos`, formato do nome) e 377-404 (`avaliar`, colunas do CSV).
- `execucao.py` e `testar_execucao.py`: estilo de módulo sem tela e de teste do projeto (`conferir(...)`, contagem final, `sys.exit(0 ou 1)`).
- Primeiras 3 linhas de `resultados/resultados.csv` (`head -3`) e a estrutura de um registro de `resultados/brutos_v15-repeticao_2026-11-27_1824.json` (só esse ou o da v15; **nunca** um brutos com `-oculto` no nome).

## O que fazer
1. Crie `fatos.py` com cabeçalho comentado (o que é, analogia, "sem modelo e sem tela", "nunca lê o conjunto oculto") e:
   - Imports: `csv`, `glob`, `json`, `os`, `datetime`; `from benchmark import ARQUIVO_CSV, PASTA_RESULTADOS`; `from comparar_versoes import NOMES_ORDENS`.
   - Constantes: `BASE_OFICIAL = "v15"` (comentário: atualizar junto do `HISTORICO` do `dashboard.py` ao aprovar uma versão); `SUFIXO_OCULTO = "-oculto"`; `SINAIS_BRUTOS = ["chamada_recuperada", "valor_travado", "pagamento_retirado", "pagamento_travado", "categoria_travada", "categoria_divergente", "dica_categoria"]`.
   - `eh_oculto(rotulo) -> bool`: `True` se o rótulo termina em `SUFIXO_OCULTO`.
   - `ler_linhas(caminho=ARQUIVO_CSV) -> list[dict]`: lê com `encoding="utf-8-sig"`, `newline=""`, `delimiter=";"`. **Descarta a linha `-oculto` logo ao lê-la**, antes de qualquer conversão ou armazenamento. Converte `acertou`, `execucao_n` e `tokens` para `int` e `tempo_s` para `float` (vírgula → ponto). CSV inexistente → `[]`.
   - `execucoes_disponiveis(linhas) -> list[str]`: rótulos cuja execução mais recente está no protocolo (todas as linhas com `ordem in NOMES_ORDENS` e **exatamente 3 linhas por caso**), na ordem cronológica da `data` dessa execução. Nunca inclui rótulo oculto (defesa extra, mesmo que `linhas` tenha vindo de outro lugar).
   - `linhas_da_execucao(linhas, rotulo) -> list[dict]`: rótulo oculto → `ValueError` com a palavra "oculto"; filtra o rótulo e `ordem in NOMES_ORDENS`, fica com a maior `data`, mantém a ordem do CSV; nenhuma linha → `ValueError("Nenhuma execução ...")`; algum caso sem exatamente 3 linhas → `ValueError` com "protocolo".
   - `acertos_por_caso(linhas_exec) -> dict`: `{id_caso: soma de acertou}`.
   - `caminho_brutos(rotulo, data, pasta=PASTA_RESULTADOS) -> str | None`: rótulo oculto → `ValueError`; procura `brutos_{rotulo}_*.json` em `pasta`, **descarta qualquer nome que contenha `-oculto`**, lê o carimbo do nome (`%Y-%m-%d_%H%M`; nome fora do formato é ignorado) e devolve o caminho com o menor carimbo ≥ `data` (`%Y-%m-%d %H:%M`). Comentário: o carimbo é o fim da execução, a `data` do CSV é o início. Nenhum → `None`.
   - `ler_brutos(caminho) -> list`: recusa (`ValueError`) caminho cujo nome contenha `-oculto`; senão `json.load` em UTF-8.
   - `contar_travas(registros) -> dict`: `{"contagem": {sinal: n}, "casos": {sinal: ["C08 (invertida)", ...]}}` para cada sinal de `SINAIS_BRUTOS`, contando `registro["resposta"].get(sinal)` verdadeiro (brutos antigos não têm todos os sinais). Rótulo do caso: `f"{id_caso} ({ordem})"`.
2. Crie `testar_fatos.py` (sem modelo, sem Ollama) no estilo de `testar_execucao.py`: cabeçalho comentado, `conferir(nome, condicao, detalhe)`, cada bloco em `try/except Exception` (erro vira FALHA e o teste segue), linha final `N/M verificações passaram`, `sys.exit(0 if tudo passou else 1)`. Marque esta parte como `# PARTE A — leitura e lacre do oculto` (a T02 acrescenta a Parte B). Verificações mínimas:
   - **Dados falsos** em `tempfile.TemporaryDirectory()`: um CSV escrito com `csv.writer` (BOM, `;`, vírgula decimal) com 2 casos × 3 ordens para os rótulos `vA` e `vA-rep`, duas execuções de `vA` em datas diferentes (só a mais recente deve valer) e 3 linhas de `vX-oculto` com `observacao` contendo `SEGREDO-OCULTO`. Brutos falsos na mesma pasta: `brutos_vA_<carimbo>.json` (dois carimbos), um com nome `-oculto` cujo conteúdo é `SEGREDO-OCULTO` (texto inválido como JSON, para provar que nunca é aberto).
   - `ler_linhas` não devolve nenhuma linha oculta e `"SEGREDO"` não aparece em `json.dumps(linhas)`; tipos convertidos (`int`, `float`); CSV inexistente → `[]`.
   - `execucoes_disponiveis` → `["vA", "vA-rep"]` (sem oculto); `linhas_da_execucao(..., "vA")` só tem a data mais recente; `"vX-oculto"` → `ValueError`; rótulo inexistente → `ValueError`; caso com 2 linhas → `ValueError`.
   - `caminho_brutos` escolhe o carimbo certo (menor ≥ data), devolve `None` sem candidato e nunca devolve o nome oculto; `ler_brutos` recusa caminho com `-oculto` **sem abri-lo**.
   - **Espião de `open`**: troque `builtins.open` por um invólucro que anota os caminhos abertos (restaure no `finally`); rode `ler_linhas`, `execucoes_disponiveis`, `linhas_da_execucao`, `caminho_brutos` e `ler_brutos` sobre os dados falsos e sobre os reais; nenhum caminho anotado pode conter `oculto`.
   - **Dados reais**: `"v15-oculto"` não está em `execucoes_disponiveis(ler_linhas())`; `"v15"` e `"v15-repeticao"` estão e `"v2-t0.7"` não; para `v15`, `v15-repeticao`, `v8` e `v4`, `acertos_por_caso(linhas_da_execucao(...))` é igual a `comparar_versoes.acertos_por_caso(v)`; `caminho_brutos("v15", "2026-10-27 19:16")` termina em `brutos_v15_2026-10-27_1920.json` e `caminho_brutos("v15-repeticao", "2026-11-27 18:19")` em `brutos_v15-repeticao_2026-11-27_1824.json`; `contar_travas` do brutos da `v15-repeticao` dá as mesmas contagens que uma contagem independente feita no teste sobre o JSON.
   - **Código-fonte**: o texto de `fatos.py` não contém `casos_ocultos` nem `ARQUIVO_CASOS_OCULTOS`.
   - **CSV intacto**: `os.stat(ARQUIVO_CSV).st_mtime` igual antes e depois.

## Arquivos a criar ou alterar
- `fatos.py` (novo)
- `testar_fatos.py` (novo)

## Critério de pronto (verificável)
- [ ] `export PYTHONIOENCODING=utf-8; .venv/Scripts/python testar_fatos.py; echo "saida=$?"` → `N/N verificações passaram` (todas) e `saida=0`.
- [ ] `grep -n "casos_ocultos\|ARQUIVO_CASOS_OCULTOS" fatos.py` não encontra nada.
- [ ] `git status --short resultados/` vazio (nada gravado em `resultados/`).
- [ ] Continuam passando: `testar_regua.py` (11/11) e `testar_dashboard.py` (43/43).

## Não alterar
- `resultados/resultados.csv`
- `comparar_versoes.py`
- `benchmark.py`
- `casos/casos.json`
- `casos/casos_ocultos.json`

## Cuidados
- **Nunca** abra, liste com conteúdo nem cite em comando de terminal um arquivo oculto real (`casos/casos_ocultos.json`, `brutos_*-oculto*.json`): o hook `proteger-oculto.py` bloqueia. Nos testes, o arquivo oculto é **falso** e fica numa pasta temporária; o nome dele é montado no código, nunca digitado num comando do Bash.
- Não use `comparar_versoes.acertos_por_caso()` dentro de `fatos.py` (ela chama `sys.exit` e não filtra o oculto); só nos testes, para comparar.
- Nada de código fora de funções além de imports e constantes (o módulo será importado pela página a cada recarga).
- Não crie a pasta `resultados/analises/` (é da T07). Não rode `benchmark.py`.
- Comentários em português, formais e objetivos.

## Resultado
(preenchido pelo executor ao terminar: o que foi feito, arquivos alterados, evidência da verificação)

**Feito (05/12/2026):** criados `fatos.py` (leitura com lacre do oculto, execuções, acertos, caminho_brutos, ler_brutos, contar_travas) e `testar_fatos.py` (Parte A, 33 verificações, com espião de `open`). Evidência: `testar_fatos.py` 33/33 e saída 0; grep de `casos_ocultos` em `fatos.py` vazio; `git status --short resultados/` vazio; `testar_regua.py` 11/11; `testar_dashboard.py` 43/43.
