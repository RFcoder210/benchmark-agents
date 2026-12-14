# Objetivo do projeto

> Preencha os campos marcados com **(obrigatório)** antes de executar `/orquestrar`.
> Escreva como se estivesse explicando a um colega que nunca viu o projeto.
> Preenchido em 05/12/2026 com as respostas do usuário (objetivo, arquitetura,
> modelo, saída e prazo). O objetivo anterior (app pessoal, T01–T13) foi concluído
> em 27/11/2026 e está arquivado em `.plano/historico/2026-11-app-pessoal/`.

## Objetivo final (obrigatório)
Criar o **agente analista do eval**: um programa que lê os dados produzidos pelo
benchmark (`resultados/resultados.csv` e `resultados/brutos_*.json`) e escreve,
em português, a análise crítica de uma execução comparada a uma versão de base
(por exemplo, `v15-repeticao` contra `v15`), no lugar da análise que hoje é feita
item a item na sessão do Claude.

Arquitetura decidida pelo usuário em 05/12/2026: **Python calcula, o modelo
redige**. Todos os números (acertos por ação, ganhos e perdas por caso, decisão
da régua, tipos de erro, tempo e tokens) saem de código determinístico e
testável, reaproveitando `comparar_versoes.py`; o modelo de linguagem só
transforma esses fatos em texto. Modelo: `qwen3:4b-instruct` no Ollama local
(gratuito), de preferência o 0.40.4 fixado na porta 11500, que o lançador já liga.
Saída: um script que grava a análise em Markdown e uma página "Análise" no painel.

## Critérios de conclusão (obrigatório)
- Um módulo de **fatos** calcula, sem modelo, a partir do CSV e dos brutos: o
  resumo de uma execução, a comparação com a base pela régua de
  `comparar_versoes.py` (casos ganhos, perdidos e estáveis), os erros por tipo
  (formato, ação, campos) e o tempo e os tokens; com testes sem modelo.
- O analista **nunca** lê o conjunto oculto: ignora rótulos com final `-oculto`,
  os brutos dessas execuções e `casos/casos_ocultos.json`; isso é testado.
- Um **redator** envia os fatos ao modelo local com um prompt próprio e recebe o
  texto da análise. Uma verificação em Python confere que todo número citado no
  texto existe nos fatos (o próprio analista é avaliado, não só confiado).
- Um script (por exemplo, `analisar.py --versao v15-repeticao --base v15`) grava
  a análise em Markdown (fatos + texto) numa pasta de análises; sem `--base`,
  usa a base oficial (v15).
- Uma página "Análise" no painel escolhe a execução e a base, gera a análise e a
  mostra; testada com AppTest **sem o modelo** (redator trocado por um falso).
- Uma análise real de `v15-repeticao` contra `v15` foi gerada com o modelo e
  avaliada pelo usuário (os números conferem com `comparar_versoes.py`).
- `testar_dashboard.py`, `testar_executar.py` e os demais testes sem modelo
  continuam passando.
- README e CLAUDE.md atualizados com o uso do analista.

## Prazo final (obrigatório)
- Prazo final: sem prazo fixo.
- Entregas intermediárias (sem datas): 1. módulo de fatos com testes;
  2. redator com a verificação de números; 3. script que grava a análise;
  4. página "Análise" no painel; 5. análise real avaliada e documentação.

## Disponibilidade (obrigatório)
- Dias da semana em que vou trabalhar no projeto: sem dias fixos (sessões soltas,
  uma por dia de trabalho, conforme a rotina do CLAUDE.md).
- Horas por dia, em média: 2
- Commits: aprovação permanente do usuário (20/11): "sempre commite tudo quando
  for coerente" (tarefa, fase, planejamento em `.plano/`), para aproveitar o
  aprendizado como portfólio. Trabalho direto na `main`; todo commit é seguido de
  `git push` (CLAUDE.md, seção 3). Nunca `push --force` sem pedido explícito.
- Plano do Claude: Pro

## Situação atual
Benchmark v1 concluído: base v15 com 44/45 nos casos de ajuste e 15/15 no
conjunto oculto (28/10). App pessoal concluído em 27/11: `app.py` com as páginas
"Visão geral" (`dashboard.py`) e "Executar" (`app_pages/executar.py`, regras e
processo em `execucao.py`), lançador `abrir_benchmark.bat`, opção `--rotulo` no
`benchmark.py`. Primeira execução real pelo botão: `v15-repeticao`, 44/45,
idêntica à v15. `comparar_versoes.py` já compara duas versões caso a caso (0 a 3
ordens) e aplica as réguas (padrão, `--neutra`, `--alvo`). Hoje a análise crítica
dos resultados é feita pelo Claude na sessão; não existe código que a escreva.

## Restrições
- Somente ferramentas gratuitas; tudo feito em casa, sozinho.
- Nenhuma chamada de API paga sem estimativa de custo e confirmação.
- O benchmark nunca grava no Notion nem envia mensagens pelo Telegram.
- O conjunto oculto não é aberto, lido nem exposto pelo analista ou pelo app.
- O analista **só lê** o CSV e os brutos: nunca grava em `resultados/resultados.csv`.
- O agente de gastos (`agente.py`) não muda neste objetivo (a v15 segue como base).
- O modelo roda no Ollama local; chamadas ao modelo nos testes só com o redator
  trocado por um falso (como em `testar_executar.py`).
- Painel sem CSS próprio: só as opções do tema "Grafite".
- Etapas pequenas; as partes centrais (por exemplo, as funções de fatos e o
  prompt do redator) ficam para o usuário escrever, com orientação.
- Passos que dependem do usuário (ligar o Ollama, gerar a análise real, avaliá-la,
  aprovar commit) constam como AGUARDA USUÁRIO, nunca são assumidos.

## Recursos disponíveis
Windows 11; Python 3.14 (`py`) e ambiente virtual `.venv` (Streamlit, Altair,
cliente do Ollama); Ollama 0.40.4 portátil com `qwen3:4b-instruct`; Git com
repositório público no GitHub; navegador embutido do app para testar o painel.
Hardware: 16 GB de RAM e GTX 1650 de 4 GB. Nenhuma senha ou chave neste arquivo.

## Meu nível técnico
Estudante de IA, aprendendo Python, quer se tornar engenheiro de agentes.
Explicar cada conceito novo com analogia, de forma formal e objetiva
(CLAUDE.md, seção 1).
