# T02 — Teste e esqueleto do resumo e da comparação; montar_fatos()

**Fase:** 1 — Módulo de fatos (entrega 1)
**Porte:** P
**Depende de:** T01
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
A T01 criou `fatos.py` com a leitura e o lacre do oculto. Faltam as duas funções centrais, que o usuário (iniciante em Python) vai **escrever ele mesmo** na T03: `resumo_execucao()` e `comparar_com_base()`. Esta tarefa prepara o terreno no estilo "teste primeiro": o teste que define o comportamento, o esqueleto comentado (corpo `raise NotImplementedError`) e a função `montar_fatos()`, que junta tudo num dicionário serializável em JSON (é ele que o redator receberá).

## Arquivos para ler
- `fatos.py` e `testar_fatos.py` (da T01)
- `comparar_versoes.py`: `situacao()`, `contar_mudancas()`, `versao_aprovada()` e as constantes `MINIMO_GANHOS`, `MAXIMO_PERDAS`, `MINIMO_SUBIDA_ALVO`
- `benchmark.py`, linhas 431-455 (`mostrar_resumo`: como o benchmark já resume uma execução)
- `.plano/historico/2026-11-app-pessoal/tarefas/T02-teste-e-esqueleto-rotulo.md` (exemplo de roteiro para o usuário)

## O que fazer
1. Em `fatos.py`, importe de `comparar_versoes` também `situacao`, `contar_mudancas`, `versao_aprovada`, `MINIMO_GANHOS`, `MAXIMO_PERDAS`, `MINIMO_SUBIDA_ALVO`; acrescente as constantes `ACOES = ["registrar", "perguntar", "ignorar"]` e `TIPOS_ERRO = ["formato", "acao", "campos"]`.
2. Crie os dois esqueletos, com docstring completa (o contrato abaixo) e corpo `raise NotImplementedError("Sua vez: veja o roteiro nos comentários")`. Acima de cada um, um **roteiro comentado** para iniciante, sem a solução: passos numerados, uma analogia, e os conceitos que ele vai usar (dicionário com `setdefault` ou `dict.get`, laço `for`, `sum()`, `len()`, `round()`, compreensão de lista, `sorted()`, reaproveitar funções importadas em vez de reescrevê-las).
   - `resumo_execucao(linhas_exec) -> dict`, com as chaves: `"rotulo"`, `"data"`; `"acertos"`, `"total"`, `"percentual"` (`round(100 * acertos / total)`); `"por_acao"`: `{acao: {"acertos": n, "total": n}}` (a ação esperada está na coluna `categoria`); `"por_ordem"`: idem pela coluna `ordem`; `"erros_por_tipo"`: sempre as 3 chaves de `TIPOS_ERRO`; `"erros"`: lista, na ordem do CSV, de `{"caso", "ordem", "tipo_erro", "campos_errados", "observacao"}` das linhas com `acertou == 0`; `"tempo_medio_s"` (`round(..., 2)`); `"tempo_medio_sem_primeira_s"` (média sem a 1ª linha da execução, que inclui a carga a frio do modelo; `None` se houver 1 linha só); `"tempo_max_s"` (`round(..., 2)`); `"tokens_medios"` (`round(...)`, inteiro).
   - `comparar_com_base(acertos_base, acertos_nova, neutra=False, alvo=None) -> dict`, com as chaves: `"casos"`: lista em `sorted(acertos_base)` de `{"caso", "base", "nova", "situacao_base", "situacao_nova", "mudou"}` (caso ausente na nova vale 0; `mudou` = situações diferentes, como em `mostrar_tabela`); `"ganhos"`, `"perdas"` (de `contar_mudancas`); `"total_base"`, `"total_nova"`, `"maximo"` (`3 * len(acertos_base)`); `"regua"`: `"normal"`, `"neutra"` ou `"dirigida"`; `"alvo"` (ou `None`); `"subida_alvo"` (`None` fora da dirigida); `"condicoes"`: lista de `{"nome", "valor", "limite", "cumprida"}` — normal: perdas, ganhos, total; neutra: perdas, total; dirigida: perdas, subida do caso-alvo, total (nomes contendo "perdas", "ganhos", "subida" e "total"); `"aprovada"`: **o resultado de `versao_aprovada()`** (nunca recalculado à mão).
3. Implemente (você, executor) `montar_fatos(versao, base=BASE_OFICIAL, neutra=False, alvo=None, caminho_csv=ARQUIVO_CSV, pasta_brutos=PASTA_RESULTADOS) -> dict`:
   - `neutra` e `alvo` juntos → `ValueError`; `eh_oculto(versao)` ou `eh_oculto(base)` → `ValueError` **antes de ler qualquer arquivo**.
   - Lê as linhas uma vez, separa as duas execuções, calcula `acertos_por_caso` de cada; `alvo` fora dos casos da base → `ValueError`.
   - Devolve `{"versao": resumo_execucao(nova), "base": resumo_execucao(base), "versao_eh_calibracao": "-" in versao, "comparacao": comparar_com_base(...), "brutos": {"versao": nome do arquivo ou None, "base": ...}, "travas": {"versao": contar_travas(...) ou None, "base": ...}}`. Travas = `None` quando não houver brutos ou quando o número de registros for diferente do número de linhas da execução.
4. Em `testar_fatos.py`, acrescente `# PARTE B — resumo, comparação e montar_fatos` (a Parte A não muda):
   - Linhas montadas à mão (no formato de `ler_linhas`, 2 a 3 casos × 3 ordens, com erros de tipos diferentes e tempos escolhidos para dar contas exatas) e o resumo esperado **inteiro** escrito no teste; conferir também `tempo_medio_sem_primeira_s` e o caso de 1 linha (`None`).
   - `comparar_com_base` com dicionários pequenos nas três réguas: ganhos, perdas, totais, número e nomes das condições, `aprovada` igual a `versao_aprovada(...)` e a `all(c["cumprida"] for c in condicoes)`; caso ausente na nova conta 0.
   - Dados reais: `montar_fatos("v15-repeticao", "v15")` é serializável (`json.dumps`), `versao["acertos"]` igual à soma de `acertou` contada no teste direto do CSV, `comparacao["ganhos"] == []`, `comparacao["perdas"] == []`, `comparacao["aprovada"] is False`, `versao_eh_calibracao is True`, brutos com os nomes da T01, e `"oculto"` não aparece em `json.dumps(fatos)`; `montar_fatos("v15-oculto")` → `ValueError`; `montar_fatos("v15", alvo="C99")` → `ValueError`; `neutra=True, alvo="C08"` → `ValueError`.
5. Rode o teste: a Parte A continua passando e as verificações que usam os esqueletos falham.

## Arquivos a criar ou alterar
- `fatos.py` (imports, constantes, 2 esqueletos com roteiro, `montar_fatos`)
- `testar_fatos.py` (Parte B)

## Critério de pronto (verificável)
- [ ] `export PYTHONIOENCODING=utf-8; .venv/Scripts/python testar_fatos.py; echo "saida=$?"` → todas as verificações da Parte A passam, as da Parte B que dependem dos esqueletos aparecem como `FALHA`, e `saida=1`.
- [ ] `grep -c "NotImplementedError" fatos.py` ≥ 2 e os corpos de `resumo_execucao` e `comparar_com_base` são só o `raise` (conferir com `sed -n` nas duas funções).
- [ ] `.venv/Scripts/python -c "import fatos"` não dá erro.

## Não alterar
- `resultados/resultados.csv`
- `comparar_versoes.py`
- `benchmark.py`
- `casos/casos_ocultos.json`

## Cuidados
- **Não escreva a solução** de `resumo_execucao` e `comparar_com_base`: o roteiro orienta; quem implementa é o usuário (T03).
- O teste da Parte B deve trazer os valores esperados **escritos no teste** (calculados à mão a partir das linhas inventadas), não calculados pelo próprio código testado.
- Não cite nomes de arquivos ocultos em comandos do Bash. Não rode `benchmark.py`.
- Comentários em português.

## Resultado
Concluída. `fatos.py`: imports, `ACOES`, `TIPOS_ERRO`, esqueletos `resumo_execucao` e `comparar_com_base` (roteiro comentado + docstring, corpo só `raise NotImplementedError`) e `montar_fatos` implementada. `testar_fatos.py`: Parte B com valores escritos à mão.
Verificação: `testar_fatos.py` -> 37/43, saida=1; as 6 FALHAS são só os blocos que chamam os esqueletos (NotImplementedError); Parte A e os 4 testes de ValueError do montar_fatos passam. `import fatos` ok; `grep -c NotImplementedError` = 2.
Checagem extra (fora do projeto, em scratchpad): com uma implementação de referência temporária injetada por monkeypatch, o teste dá 67/67, confirmando que os valores esperados da Parte B estão corretos. A referência não foi gravada no projeto.
