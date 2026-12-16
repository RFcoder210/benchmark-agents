# Objetivo do projeto

> Preencha os campos marcados com **(obrigatório)** antes de executar `/orquestrar`.
> Escreva como se estivesse explicando a um colega que nunca viu o projeto.
> Preenchido em 14/12/2026: o usuário escolheu os "consertos do analista" como
> próximo objetivo. Prazo e disponibilidade repetem os do objetivo anterior
> (a confirmar pelo usuário junto com o plano). O objetivo anterior (agente
> analista do eval, T01–T14) foi concluído em 08/12/2026 e está arquivado em
> `.plano/historico/2026-12-analista/`.

## Objetivo final (obrigatório)
Corrigir os quatro pontos fracos do **agente analista do eval** que a primeira
análise real (T10/T14, 08/12/2026) revelou, mantendo o princípio **"Python
calcula, o modelo redige"**. Lição de 08/12: num modelo de 4B, mexer numa regra
do prompt desfaz outra; por isso, o conserto robusto é em Python, e mudanças no
`PROMPT_ANALISTA` só entram se forem indispensáveis, uma por geração e medidas.

Os quatro pontos, anotados em 08/12/2026:
1. **Casos sensíveis:** `fatos_em_texto()` (em `redator.py`) não lista os casos
   sensíveis (os que mudam conforme a ordem dos exemplos), e o modelo fica sem
   esse fato para redigir.
2. **Títulos:** o modelo escreve títulos `##`, que competem com os títulos do
   arquivo de análise; `analisar.py` deve rebaixá-los para `###`.
3. **Decimais:** os números com casas decimais chegam ao modelo com ponto; o
   Python deve enviá-los já com vírgula (padrão brasileiro do projeto), sem
   quebrar `numeros_sem_lastro()`.
4. **Afirmações, não só números:** a verificação confere se o número citado
   existe nos fatos, mas não o que se afirma com ele. No texto aprovado, uma
   frase disse "condição de perdas não atingida" quando estava cumprida, e uma
   geração disse "15 casos estáveis" e passou. Pelo menos as afirmações sobre a
   régua (cada condição cumprida ou não e a decisão final) devem ficar corretas
   por construção ou ser conferidas em Python.

## Critérios de conclusão (obrigatório)
- `fatos_em_texto()` lista os casos sensíveis da execução; testado sem modelo.
- `analisar.py` (e a página "Análise", se ela mostra o mesmo texto) rebaixa os
  títulos `##` do modelo para `###`; testado sem modelo.
- Os decimais chegam ao modelo com vírgula; `numeros_sem_lastro()` continua
  aceitando o número citado com vírgula e apontando número inventado; testado.
- As afirmações sobre as condições da régua e a decisão (MANTER/APROVAR) no
  arquivo de análise saem corretas por construção ou são conferidas em Python;
  um texto falso como "condição de perdas não atingida" com 0 perdas é
  detectado ou não pode ocorrer; testado sem modelo.
- Uma nova análise real de `v15-repeticao` contra `v15` foi gerada com o modelo
  (Ollama 0.40.4) e avaliada pelo usuário, com os números conferidos contra
  `comparar_versoes.py`.
- Todos os testes sem modelo continuam passando (`testar_fatos.py`,
  `testar_redator.py`, `testar_analisar.py`, `testar_analise.py`,
  `testar_dashboard.py`, `testar_executar.py` e os demais).
- README e CLAUDE.md atualizados, se o uso ou os limites do analista mudarem.

## Prazo final (obrigatório)
- Prazo final: sem prazo fixo.
- Entregas intermediárias (sem datas): 1. consertos 1 a 3 (casos sensíveis,
  títulos, decimais); 2. conserto 4 (afirmações sobre a régua); 3. análise real
  avaliada e documentação.

## Disponibilidade (obrigatório)
- Dias da semana em que vou trabalhar no projeto: sem dias fixos (sessões soltas,
  uma por dia de trabalho, conforme a rotina do CLAUDE.md).
- Horas por dia, em média: 2
- Commits: aprovação permanente do usuário (20/11): "sempre commite tudo quando
  for coerente" (tarefa, fase, planejamento em `.plano/`). Trabalho direto na
  `main`; todo commit é seguido de `git push` (CLAUDE.md, seção 3). Nunca
  `push --force` sem pedido explícito.
- Plano do Claude: Pro

## Situação atual
Agente analista do eval concluído em 08/12/2026: `fatos.py` (fatos sem modelo),
`redator.py` (`fatos_em_texto()`, `PROMPT_ANALISTA` sem algarismos,
`numeros_sem_lastro()`), `analisar.py` (grava Markdown em `resultados/analises/`)
e a página "Análise" do painel. Testes sem modelo: `testar_fatos.py` (67),
`testar_redator.py` (34), `testar_analisar.py` (32), `testar_analise.py` (38).
Primeira análise real (`v15-repeticao` × `v15`) com nota 5 do usuário, mas com
os quatro pontos fracos descritos acima. Temperatura 0 no redator torna o texto
reprodutível. Base oficial do agente de gastos: v15 (44/45).

## Restrições
- Somente ferramentas gratuitas; tudo feito em casa, sozinho.
- Nenhuma chamada de API paga sem estimativa de custo e confirmação.
- O benchmark nunca grava no Notion nem envia mensagens pelo Telegram.
- O conjunto oculto não é aberto, lido nem exposto pelo analista ou pelo app;
  o lacre atual (rótulos `-oculto` descartados, `montar_fatos` recusando-os) e os
  testes dele não podem ser enfraquecidos.
- O analista **só lê** o CSV e os brutos: nunca grava em `resultados/resultados.csv`.
- O agente de gastos (`agente.py`) não muda neste objetivo.
- O modelo roda no Ollama local 0.40.4; nos testes, o redator é sempre falso.
- Não gerar análises com uma execução do benchmark em andamento.
- Painel sem CSS próprio: só as opções do tema "Grafite".
- Etapas pequenas; as partes centrais ficam para o usuário escrever ou, se ele
  pedir, são escritas pela sessão e explicadas linha a linha.
- Passos que dependem do usuário (ligar o Ollama, gerar e avaliar a análise
  real, aprovar commit) constam como AGUARDA USUÁRIO, nunca são assumidos.

## Recursos disponíveis
Windows 11; Python 3.14 (`py`) e ambiente virtual `.venv` (Streamlit, Altair,
cliente do Ollama); Ollama 0.40.4 portátil com `qwen3:4b-instruct`; Git com
repositório público no GitHub; navegador embutido do app para testar o painel.
Hardware: 16 GB de RAM e GTX 1650 de 4 GB. Nenhuma senha ou chave neste arquivo.

## Meu nível técnico
Estudante de IA, aprendendo Python, quer se tornar engenheiro de agentes.
Explicar cada conceito novo com analogia, de forma formal e objetiva
(CLAUDE.md, seção 1).
