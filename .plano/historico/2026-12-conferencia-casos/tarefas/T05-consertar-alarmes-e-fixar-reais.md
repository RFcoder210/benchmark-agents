# T05 — Consertar alarmes falsos e fixar as análises reais nos testes

**Fase:** 2 — Conferência nas análises gravadas
**Porte:** M
**Depende de:** T04
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
Na T04, o usuário conferiu cada acusação de `redator.afirmacoes_erradas_sobre_casos()` nas 6 análises gravadas e marcou cada uma como verdadeira ou alarme falso. Esta tarefa conserta os alarmes falsos apontados por ele (pela decisão registrada na T04) e transforma o veredito em testes de regressão: cada análise gravada passa a ter, em `testar_redator.py`, o número de acusações que o usuário aprovou. Assim, um ajuste futuro que traga o alarme falso de volta é pego pelos testes.

## Arquivos para ler
- `.plano/tarefas/T04-usuario-conferir-acusacoes-reais.md` — seção Resultado: veredito de cada acusação e decisão de conserto (a: partes prontas; b: lógica da função do usuário, com quem conserta).
- `.plano/PENDENCIAS.md` — pendências abertas pela T04, se houver.
- `redator.py` — seção "VERIFICAÇÃO DAS AFIRMAÇÕES SOBRE OS CASOS".
- `testar_redator.py` — bloco `t_afirmacoes` (como as análises de 08/12 e 14/12 são lidas e conferidas para a régua) e o bloco `afirmacoes_erradas_sobre_casos` (T02).

## O que fazer
1. **Consertos.** Para cada alarme falso com decisão (a), ajuste as partes prontas (`PALAVRAS_SITUACAO`, `QUANTIFICADORES`, `DISTANCIA_MAXIMA`, `pares_no_trecho()`), com comentário em português citando a data e a frase que motivou o ajuste (como o comentário de `EXCECAO`). Para cada alarme falso com decisão (b), faça o ajuste na função do usuário **só** se a T04 registrar que ele pediu à sessão; se ele quis consertar sozinho e ainda não consertou, declare PENDENTE com essa razão.
   - Para cada conserto, acrescente em `testar_redator.py` uma verificação com a frase real que causou o alarme falso (esperado: 0 acusações) e outra com a mesma frase alterada para ficar falsa (esperado: 1), para provar que o conserto não desligou a verificação.
   - Se não houver alarme falso, pule este passo e registre "nenhum alarme falso" no Resultado.
2. **Testes de regressão com as análises gravadas.** Em `testar_redator.py`, no bloco `afirmacoes_erradas_sobre_casos`, para cada uma das 6 análises (`resultados/analises/analise_v15-repeticao_vs_v15_*.md`): leia o arquivo, recorte o texto do modelo (depois de `## Análise (redigida pelo modelo)` e antes da primeira linha `## Verificação dos números` ou `## Como foi gerada`) e confira que o número de acusações é o que a T04 aprovou como **verdadeiras** (alarmes falsos já consertados contam 0). Para cada acusação esperada, confira também uma palavra do trecho (por exemplo, "estáveis").
3. Marque como RESOLVIDA, em `.plano/PENDENCIAS.md`, cada pendência consertada (com a data).
4. Rode `testar_redator.py`, `testar_analisar.py` e `testar_analise.py`.

## Arquivos a criar ou alterar
- `redator.py` (só a seção dos casos)
- `testar_redator.py`
- `.plano/PENDENCIAS.md` (se houver pendência)

## Critério de pronto (verificável)
- [ ] `.venv/Scripts/python testar_redator.py` -> "N/N verificações passaram", código 0, com N maior que ao fim da T03 (números no Resultado).
- [ ] Há 6 verificações com as análises gravadas (uma por arquivo), com os números aprovados pelo usuário na T04 (tabela no Resultado: arquivo, esperado, obtido).
- [ ] Cada alarme falso consertado tem a verificação da frase real (0) e da frase alterada (1).
- [ ] `testar_analisar.py` -> 43/43 e `testar_analise.py` -> 43/43.
- [ ] `git status --short resultados/` vazio.

## Não alterar
- `resultados/` inteiro (as análises são registro histórico e dados de referência dos testes).
- O veredito da T04 (seção Resultado da T04).
- Verificações existentes de `testar_redator.py` (inclusive as das tabelas da T01 e da T02).
- `PROMPT_ANALISTA`, a seção da régua, `fatos.py`, `analisar.py`, `app_pages/analise.py`.

## Cuidados
- Um ajuste que faça uma verificação da T01 ou da T02 falhar não é conserto: tente outro ajuste; se não houver, declare PENDENTE.
- Não abrir o conjunto oculto; não chamar o modelo.
- `export PYTHONIOENCODING=utf-8` no Git Bash.

## Resultado
CONCLUIDA em 23/12/2026.

- Nenhum alarme falso (veredito da T04): passo 1 pulado, `redator.py` não mudou e não há pendência (`.plano/PENDENCIAS.md` não existe).
- `testar_redator.py`: bloco novo "análises reais (casos)", com 6 verificações (26 linhas acrescentadas, nenhuma existente alterada). Cada uma confere o número de acusações e a palavra "estáveis" no trecho acusado.

| Arquivo (`analise_v15-repeticao_vs_v15_...`) | Esperado | Obtido |
|---|---|---|
| 2026-12-06_193459 | 0 | 0 |
| 2026-12-08_174959 | 1 | 1 |
| 2026-12-08_180114 | 0 | 0 |
| 2026-12-08_182005 | 1 | 1 |
| 2026-12-08_183716 | 0 | 0 |
| 2026-12-14_124034 | 0 | 0 |

Evidência (sem modelo): `testar_redator.py` 163/163 (157 ao fim da T03), código 0; `testar_analisar.py` 43/43; `testar_analise.py` 43/43; `git status --short resultados/` vazio. Sem commit.
