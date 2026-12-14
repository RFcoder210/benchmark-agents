# T05 — Redator: chamada ao modelo, fatos em texto, teste e esqueletos

**Fase:** 2 — Redator (entrega 2)
**Porte:** M
**Depende de:** T04
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
Arquitetura do analista: Python calcula (`fatos.montar_fatos()`, pronto e conferido), o modelo local redige. Esta tarefa cria `redator.py`: transforma os fatos num texto compacto, chama o `qwen3:4b-instruct` no Ollama fixado e devolve o texto da análise com tokens e tempo. Também prepara, no estilo "teste primeiro", as partes que o **usuário** vai escrever na T06: o prompt do analista e a verificação de que todo número citado existe nos fatos ("o analista é avaliado, não só confiado"). Nenhum teste pode chamar o modelo.

## Arquivos para ler
- `fatos.py` (contrato de `montar_fatos`, `resumo_execucao`, `comparar_com_base`)
- `ambiente.py` (precisa ser importado **antes** de `import ollama`)
- `agente.py`: linhas 14-17 (`MODELO`) e 660-675 (como chama `ollama.chat` e lê `resposta.message.content`)
- `testar_fatos.py` e `testar_execucao.py` (estilo dos testes)

## O que fazer
1. Crie `redator.py` com cabeçalho comentado (analogia: "o repórter que só escreve com os números que a apuração entregou") e, nesta ordem, `import ambiente` e depois `import ollama`; `from agente import MODELO`; `json`, `re`, `time`.
2. Implemente (executor):
   - `fatos_em_texto(fatos) -> str`: texto em português, compacto e determinístico, com tudo o que o modelo pode citar: rótulos e datas da versão e da base; se a versão é calibração (`versao_eh_calibracao`); acertos/total e percentual de cada uma; por ação e por ordem; erros por tipo; lista de erros da versão (caso, ordem, tipo, observação); tempo médio, tempo sem a 1ª resposta, tokens médios; régua, cada condição (valor, limite, cumprida) e a decisão escrita por extenso ("APROVAR v15-repeticao" ou "MANTER v15"); casos que mudaram (base → nova) e a quantidade de casos que não mudaram; travas acionadas (ou "brutos indisponíveis"). Nunca o JSON inteiro (contexto do modelo).
   - `numeros_permitidos(fatos) -> list[float]`: todos os números de `json.dumps(fatos, ensure_ascii=False)` e de `fatos_em_texto(fatos)`, **depois de apagar as palavras que contêm letra** (mesma regra de `numeros_do_texto`: `re.sub(r"\b\w*[^\W\d_]\w*\b", " ", texto)`, para que `C12` ou `v15` não liberem 12 ou 15), extraídos com `\d+(?:[.,]\d+)?` (vírgula → ponto), sem repetição, ordenados. Comentário: "permitido = tudo o que o modelo recebeu".
   - `chamar_modelo(mensagens) -> dict`: `ollama.chat(model=MODELO, messages=mensagens, options={"temperature": 0})`; devolve `{"texto": resposta.message.content, "tokens_entrada": resposta.prompt_eval_count, "tokens_saida": resposta.eval_count}`.
   - `redigir(fatos, chamar=None) -> dict`: se `PROMPT_ANALISTA` for `None` ou vazio → `RuntimeError` dizendo que o prompt ainda não foi escrito (T06). Mensagens: `system` = `PROMPT_ANALISTA`; `user` = `"Fatos da execução:\n" + fatos_em_texto(fatos)`. Usa `chamar` ou, se `None`, **busca `chamar_modelo` no momento da chamada** (para os testes poderem trocar `redator.chamar_modelo`). Mede o tempo com `time.perf_counter()`. Devolve `{"texto": texto.strip(), "tokens_entrada", "tokens_saida", "tempo_s": round(..., 2), "modelo": MODELO}`.
3. Crie os esqueletos do usuário, cada um com roteiro comentado para iniciante (passos, analogia, conceitos), sem a solução:
   - `PROMPT_ANALISTA = None`. Roteiro do que o prompt deve pedir: papel (analista de avaliação de agentes); português do Brasil, formal e objetivo; **usar só números presentes nos fatos e nunca calcular números novos**; a decisão da régua vem pronta e deve ser relatada, não decidida pelo modelo; numa calibração (rótulo com hífen), falar de consistência e ruído (limiar de 2 a 4 casos ao só reordenar os exemplos; 1 execução por ordem), não de aprovação; seções curtas (Resumo, O que mudou, Erros, Tempo e tokens, Conclusão); até cerca de 300 palavras; não mencionar o conjunto oculto.
   - `numeros_do_texto(texto) -> list[str]`: devolve, na ordem, os números citados no texto, ignorando os que fazem parte de palavras com letras (`C08`, `v15`, `v15-repeticao2`, `qwen3`, `4b`, `1ª`). Dica no roteiro: primeiro apagar as palavras que contêm letra (`re.sub(r"\b\w*[^\W\d_]\w*\b", " ", texto)`), depois `re.findall(r"\d+(?:[.,]\d+)?", ...)`. `"44/45"` → `["44", "45"]`; `"98%"` → `["98"]`; `"7,08 s"` → `["7,08"]`.
   - `numeros_sem_lastro(texto, fatos) -> list[str]`: para cada número de `numeros_do_texto`, converte para `float` (vírgula → ponto), conta as casas decimais `k` e aceita se algum `p` de `numeros_permitidos(fatos)` tiver `round(p, k) == número`; devolve os não aceitos, sem repetição, na ordem em que aparecem.
   Os três com corpo/valor de esqueleto (`None` e `raise NotImplementedError("Sua vez: veja o roteiro nos comentários")`).
4. Crie `testar_redator.py` (sem modelo): no início troque `redator.ollama.chat` por uma função que levanta `AssertionError("modelo chamado no teste")` (restaure no `finally`). Use `fatos.montar_fatos("v15-repeticao", "v15")` e um dicionário pequeno feito à mão. Verificações:
   - `fatos_em_texto`: contém `v15-repeticao`, `v15`, `44/45`, a decisão por extenso e o erro do C08; não contém `oculto`; é igual em duas chamadas (determinístico).
   - `numeros_permitidos` contém 44, 45 e o `tempo_medio_s` da versão.
   - `redigir` com `PROMPT_ANALISTA` temporariamente `None` → `RuntimeError`; com um prompt temporário e um `chamar` falso: 2 mensagens, `system` igual ao prompt, `user` contém `fatos_em_texto(fatos)`, texto devolvido sem espaços nas pontas, `modelo == MODELO`; sem `chamar`, com `redator.chamar_modelo` trocado por um falso, o falso é usado.
   - `numeros_do_texto` (falham até a T06): `"A v15-repeticao acertou 44/45 (98%)."` → `["44", "45", "98"]`; `"O C08 errou na ordem invertida."` → `[]`; `"Tempo médio de 7,08 s."` → `["7,08"]`; `"qwen3:4b-instruct"` → `[]`; `""` → `[]`.
   - `numeros_sem_lastro` com os fatos reais (falham até a T06): texto só com números dos fatos → `[]`; `"7,1 s"` aceito quando o tempo médio arredonda para 7,1; `"acertou 43/45"` → `["43"]`; `"37 ganhos e 37 perdas"` → `["37"]` (sem repetição). Antes, como pré-condição verificada no próprio teste, confirme que 43 e 37 **não** estão em `numeros_permitidos(fatos)`; se estiverem, troque por outros números ausentes.
   - `PROMPT_ANALISTA` é texto com pelo menos 200 caracteres (falha até a T06).
   - O texto de `redator.py` não contém `casos_ocultos`; o CSV tem a mesma data de modificação antes e depois.
   - Final `N/M verificações passaram` e `sys.exit(0 ou 1)`.

## Arquivos a criar ou alterar
- `redator.py` (novo)
- `testar_redator.py` (novo)

## Critério de pronto (verificável)
- [ ] `export PYTHONIOENCODING=utf-8; .venv/Scripts/python testar_redator.py; echo "saida=$?"` → passam todas as verificações de `fatos_em_texto`, `numeros_permitidos`, `redigir` e do lacre; falham só as de `numeros_do_texto`, `numeros_sem_lastro` e `PROMPT_ANALISTA`; `saida=1`; nenhuma linha com "modelo chamado no teste".
- [ ] `grep -n "PROMPT_ANALISTA = None" redator.py` encontra a linha e `grep -c "NotImplementedError" redator.py` ≥ 2.
- [ ] `testar_fatos.py` continua com todas as verificações passando.

## Não alterar
- `fatos.py`
- `testar_fatos.py`
- `agente.py`
- `resultados/resultados.csv`
- `casos/casos_ocultos.json`

## Cuidados
- **Não escreva** o prompt nem as duas funções de números: é a T06, do usuário.
- `import ambiente` antes de `import ollama` (senão o cliente aponta para a porta errada, 11434).
- Nenhum teste liga o Ollama; não rode `redigir` sem `chamar` falso nesta tarefa.
- Não altere `agente.py` (o agente de gastos não muda neste objetivo); só importe `MODELO`.

## Resultado
(preenchido pelo executor ao terminar)

**Concluída (06/12/2026).** Criados `redator.py` (fatos_em_texto, numeros_permitidos, chamar_modelo, redigir prontos; esqueletos `PROMPT_ANALISTA = None`, `numeros_do_texto`, `numeros_sem_lastro` com roteiro e NotImplementedError) e `testar_redator.py`. O modelo não foi chamado.
Verificação: `testar_redator.py` -> 24/27, saída 1; falham só numeros_do_texto, numeros_sem_lastro e PROMPT_ANALISTA (esperado até a T06). `grep` acha `PROMPT_ANALISTA = None` (linha 38); NotImplementedError aparece 2 vezes (além da contagem de linhas, os dois raise). `testar_fatos.py` 67/67.
