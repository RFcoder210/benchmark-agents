# Objetivo do projeto

> Preencha os campos marcados com **(obrigatório)** antes de executar `/orquestrar`.
> Escreva como se estivesse explicando a um colega que nunca viu o projeto.
> Rascunho de 16/12/2026, feito pela sessão a partir da escolha do usuário
> ("conferir mais afirmações"), **aprovado pelo usuário em 16/12/2026**. Prazo, disponibilidade
> e restrições repetem os do objetivo anterior (consertos do analista, concluído
> em 16/12/2026 e arquivado em `.plano/historico/2026-12-consertos-analista/`).

## Objetivo final (obrigatório)
Ampliar a verificação do **agente analista do eval** para as afirmações sobre os
**casos**, mantendo o princípio **"Python calcula, o modelo redige"** e sem mexer
no `PROMPT_ANALISTA`.

Hoje o texto do modelo passa por duas verificações em `redator.py`:
`numeros_sem_lastro()` (o número citado existe nos fatos?) e
`afirmacoes_erradas_da_regua()` (as frases sobre as condições da régua e a
decisão APROVAR/MANTER estão certas?). Fica de fora **a quem o número se refere**:
em 08/12/2026 uma geração disse "15 casos estáveis" quando eram 14 estáveis ✓ e
1 sensível, e passou, porque 15 existe nos fatos (é o total de casos). O mesmo
vale para um caso citado pelo código: "o C08 é estável" não é conferido.

O objetivo é uma terceira verificação, no mesmo estilo da conferência da régua
(por palavras, só informa, não bloqueia), que confira:
1. **Contagens por situação:** frases que ligam um número a "estáveis ✓"
   ("estáveis corretos"), "estáveis ✗", "sensíveis", "casos que mudaram",
   "ganhos" ou "perdas" batem com os fatos da versão e da base.
2. **Casos citados pelo código:** quando a frase diz a situação de um caso
   (`C01`…`C15`), ela bate com `situacao_nova`/`situacao_base` dos fatos.

## Critérios de conclusão (obrigatório)
- Uma função nova em `redator.py` aponta as afirmações erradas sobre contagens
  de casos e sobre a situação de um caso citado; um texto falso como "15 casos
  estáveis" (com 14 estáveis ✓) e "o C08 é estável" (com o C08 sensível) é
  detectado; frases corretas equivalentes não são acusadas; testado sem modelo.
- Aplicada às **6 análises reais já gravadas** em `resultados/analises/`
  (06/12, quatro de 08/12 e 14/12), sem chamar o modelo: cada acusação é
  conferida pelo usuário como verdadeira ou alarme falso, e os alarmes falsos
  apontados por ele são consertados.
- O resultado aparece numa seção própria do arquivo gerado por `analisar.py` e
  na página "Análise", sem bloquear a gravação; testado sem modelo (redator
  falso).
- Todos os testes sem modelo continuam passando (`testar_fatos.py`,
  `testar_redator.py`, `testar_analisar.py`, `testar_analise.py`,
  `testar_dashboard.py`, `testar_executar.py` e os demais).
- README e CLAUDE.md atualizados com a nova verificação e os limites dela.
- Opcional, a critério do usuário: uma nova análise real com o Ollama 0.40.4.

## Prazo final (obrigatório)
- Prazo final: sem prazo fixo.
- Entregas intermediárias (sem datas): 1. função e testes; 2. conferência nas
  análises reais gravadas; 3. integração ao `analisar.py` e à página, e
  documentação.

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
Analista concluído em 08/12/2026 e consertado em 14–16/12/2026: `fatos.py`
(fatos sem modelo; cada caso tem `situacao_base` e `situacao_nova`),
`redator.py` (`fatos_em_texto()` já envia a situação dos casos e a lista dos
sensíveis; `numeros_sem_lastro()`; `afirmacoes_erradas_da_regua()` com
`frases_do_texto()`, `tem_negacao()` e o tratamento de exceção `EXCECAO`),
`analisar.py` e a página "Análise". Testes sem modelo em 16/12/2026:
`testar_fatos.py` 67, `testar_redator.py` 105, `testar_analisar.py` 43,
`testar_analise.py` 43. Na `v15-repeticao` × `v15`: 14 estáveis ✓, 0 estáveis ✗,
1 sensível (C08) nas duas; 0 ganhos, 0 perdas.

## Restrições
- Somente ferramentas gratuitas; tudo feito em casa, sozinho.
- Nenhuma chamada de API paga sem estimativa de custo e confirmação.
- O benchmark nunca grava no Notion nem envia mensagens pelo Telegram.
- O conjunto oculto não é aberto, lido nem exposto pelo analista ou pelo app;
  o lacre atual (rótulos `-oculto` descartados, `montar_fatos` recusando-os) e os
  testes dele não podem ser enfraquecidos.
- O analista **só lê** o CSV e os brutos: nunca grava em `resultados/resultados.csv`.
- As análises já gravadas em `resultados/analises/` são registro histórico: são
  lidas, nunca reescritas.
- O agente de gastos (`agente.py`) e o `PROMPT_ANALISTA` não mudam neste objetivo.
- O modelo roda no Ollama local 0.40.4; nos testes, o redator é sempre falso.
- Não gerar análises com uma execução do benchmark em andamento.
- Painel sem CSS próprio: só as opções do tema "Grafite".
- Etapas pequenas; as partes centrais ficam para o usuário escrever ou, se ele
  pedir, são escritas pela sessão e explicadas linha a linha.
- Passos que dependem do usuário (conferir as acusações, ligar o Ollama, avaliar
  uma análise real, aprovar commit) constam como AGUARDA USUÁRIO, nunca são
  assumidos.

## Recursos disponíveis
Windows 11; Python 3.14 (`py`) e ambiente virtual `.venv` (Streamlit, Altair,
cliente do Ollama); Ollama 0.40.4 portátil com `qwen3:4b-instruct`; Git com
repositório público no GitHub; navegador embutido do app para testar o painel.
Hardware: 16 GB de RAM e GTX 1650 de 4 GB. Nenhuma senha ou chave neste arquivo.

## Meu nível técnico
Estudante de IA, aprendendo Python, quer se tornar engenheiro de agentes.
Explicar cada conceito novo com analogia, de forma formal e objetiva
(CLAUDE.md, seção 1).
