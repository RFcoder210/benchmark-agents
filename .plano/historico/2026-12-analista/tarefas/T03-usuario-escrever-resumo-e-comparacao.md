# T03 — AGUARDA USUÁRIO: escrever resumo_execucao() e comparar_com_base()

**Fase:** 1 — Módulo de fatos (entrega 1)
**Porte:** P
**Depende de:** T02
**Executor:** AGUARDA USUÁRIO (o usuário escreve o código; a sessão principal orienta, explica os conceitos e revisa, sem escrever a solução por ele, salvo pedido explícito)
**Revisão:** nenhuma

## Contexto mínimo
Parte central do analista, reservada ao usuário para aprendizado (CLAUDE.md, seção 1). A T02 deixou em `fatos.py` o esqueleto comentado das duas funções e, em `testar_fatos.py`, a Parte B, que hoje falha. Estas funções produzem os números que o modelo vai citar: se elas errarem, a análise erra.

## Arquivos para ler
- `fatos.py`: roteiros acima de `resumo_execucao()` e `comparar_com_base()`
- `testar_fatos.py`, Parte B (o que se espera de cada função)
- `comparar_versoes.py`: `situacao()`, `contar_mudancas()`, `versao_aprovada()` (para reaproveitar, não reescrever)

## O que fazer (o usuário, com orientação)
1. Escrever `resumo_execucao(linhas_exec)` seguindo o roteiro; rodar `.venv\Scripts\python testar_fatos.py` e ver as verificações do resumo passarem.
2. Escrever `comparar_com_base(acertos_base, acertos_nova, neutra=False, alvo=None)`, chamando `contar_mudancas()` e `versao_aprovada()` (a decisão nunca é recalculada à mão); rodar o teste de novo.
3. Sessão principal: ao surgir cada conceito (dicionário de dicionários, `setdefault`, média, `round`, compreensão de lista, reaproveitamento de função importada), explicar brevemente com analogia e revisar o código do usuário apontando problemas, em vez de reescrevê-lo. Se o usuário pedir "escreva para mim", escrever e explicar linha a linha, e registrar isso no Resultado.

## Arquivos a criar ou alterar
- `fatos.py` (só o corpo das duas funções)

## Critério de pronto (verificável)
- [ ] `.venv\Scripts\python testar_fatos.py` mostra `N/N verificações passaram` (todas) e termina com código 0.
- [ ] `grep -c "NotImplementedError" fatos.py` = 0.

## Não alterar
- `testar_fatos.py`
- `comparar_versoes.py`
- `resultados/resultados.csv`
- `casos/casos_ocultos.json`

## Cuidados
- Não mudar o contrato (nomes das chaves) descrito nas docstrings: o redator e a página dependem dele.
- Não chamar `comparar_versoes.acertos_por_caso()` dentro de `fatos.py`.

## Resultado
(preenchido ao terminar: quem escreveu, conceitos explicados, saída do teste)

- 05/12: `resumo_execucao()`, bloco 1 (total, acertos, percentual, por_acao,
  por_ordem, erros_por_tipo) **escrito pela sessão a pedido do usuário** ("faça o
  bloco 1"), explicado linha a linha. Conceitos: len/sum com expressão geradora,
  round, dicionário de dicionários com setdefault (gaveta aponta para o mesmo
  dicionário), compreensão de dicionário, string vazia como falso. Valores
  conferidos contra RESUMO_ESPERADO: 6/6 chaves OK.
- 05/12: bloco 2 (erros, tempos, tokens, return) **também escrito pela sessão a
  pedido do usuário** ("Faça o bloco 2"), explicado linha a linha. Conceitos:
  compreensão de lista com filtro, fatiamento [1:], lista vazia como falso,
  max(), round sem casas → int. testar_fatos: 42/46; as 5 verificações de resumo
  passam; as 4 falhas restantes são de comparar_com_base (ainda NotImplementedError).
- 05/12: `comparar_com_base()` **escrita pela sessão a pedido do usuário** ("Faça
  você"), explicada linha a linha. Reaproveita contar_mudancas(), situacao() e
  versao_aprovada() (a decisão nunca é recalculada; as condições só a explicam).
  Conceitos: dict.get com valor padrão, sorted(), .values(), if/elif/else,
  f-string, listas de dicionários.
- Critérios: `.venv\Scripts\python testar_fatos.py` → **67/67, exit 0**;
  `grep -c NotImplementedError fatos.py` → **0**. T03 CONCLUIDA.
