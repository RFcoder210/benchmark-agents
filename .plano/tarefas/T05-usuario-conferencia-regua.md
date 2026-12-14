# T05 — (U) AGUARDA USUÁRIO: escrever afirmacoes_erradas_da_regua()

**Fase:** 2 — Conserto 4 (afirmações sobre a régua)
**Porte:** P
**Depende de:** T04
**Executor:** usuário (com orientação da sessão; a sessão só escreve a função se o usuário pedir explicitamente, e então a explica linha a linha)
**Revisão:** nenhuma

## Contexto mínimo
Esta é a parte central do conserto 4: a função que lê o texto do modelo e aponta as frases que contradizem a régua (uma condição dita "não cumprida" quando foi cumprida, ou a decisão errada). A T04 deixou em `redator.py` as funções de apoio prontas, o esqueleto com o roteiro e os testes em `testar_redator.py`, que hoje falham de propósito. O projeto é de aprendizado: pelo CLAUDE.md, as partes centrais ficam para o usuário escrever.

## Arquivos para ler
- `redator.py` — seção "VERIFICAÇÃO DAS AFIRMAÇÕES SOBRE A RÉGUA": `VERBOS_JULGAMENTO`, `PALAVRAS_CONDICAO`, `frases_do_texto()`, `condicao_citada()`, `tem_negacao()` e o esqueleto de `afirmacoes_erradas_da_regua()` com o roteiro na docstring.
- `testar_redator.py` — bloco "afirmações sobre a régua" (a tabela de textos e resultados esperados).

## O que fazer
1. A sessão apresenta ao usuário, de forma didática (analogia: o revisor que confere a matéria contra a ata da reunião), o roteiro da função e os conceitos de Python envolvidos: laço `for`, `in` com textos, `lower()`, `any()`/`all()`, dicionário e lista de dicionários. **AGUARDA USUÁRIO.**
2. O usuário escreve `afirmacoes_erradas_da_regua(texto, fatos)` em `redator.py`, substituindo o `raise NotImplementedError`. Se ele pedir, a sessão escreve e explica linha a linha.
3. Rodar `.venv/Scripts/python testar_redator.py` (com `export PYTHONIOENCODING=utf-8` no Git Bash) até todas as verificações passarem. Se uma verificação falhar, a sessão explica o caso que falhou, sem mudar o teste.
4. Rodar também `testar_analisar.py` e `testar_analise.py`.

## Arquivos a criar ou alterar
- `redator.py` (só a função `afirmacoes_erradas_da_regua`; ajustes nas partes prontas só se a sessão encontrar um defeito nelas, registrado no Resultado)

## Critério de pronto (verificável)
- [ ] `.venv/Scripts/python testar_redator.py` -> "N/N verificações passaram", código de saída 0 (inclusive as 4 análises reais de 08/12/2026: gerações 1 e 3 com 0 acusações, 2 e 4 com 1 acusação sobre perdas).
- [ ] `testar_analisar.py` e `testar_analise.py` com todas as verificações passando.
- [ ] `grep -n "NotImplementedError" redator.py` sem resultado.
- [ ] O Resultado registra quem escreveu a função (usuário ou sessão a pedido) e os conceitos explicados.

## Não alterar
- `testar_redator.py` (define o critério de pronto).
- `resultados/analises/*.md`, `resultados/resultados.csv`, `fatos.py`, `analisar.py`, `app_pages/analise.py`, `PROMPT_ANALISTA`.

## Cuidados
- Não assumir a decisão do usuário: se ele não estiver presente, a tarefa fica AGUARDA USUÁRIO.
- A função só lê o texto e os fatos; não chama o modelo, não grava arquivo.
- Comentários em português explicando cada bloco.

## Resultado
CONCLUIDA em 14/12/2026. A função `afirmacoes_erradas_da_regua()` foi escrita pela sessão a pedido do usuário ("Escreva e explique") e explicada linha a linha na conversa. Conceitos: laço for, `in` com textos, lower(), any()/all(), dicionário, lista de dicionários, None como "ainda não achei". Partes prontas da T04 inalteradas. Arquivo alterado: redator.py. Verificação: testar_redator 94/94 (inclusive as 4 análises reais de 08/12: 0, 1, 0, 1), testar_analisar 35/35, testar_analise 40/40; `grep NotImplementedError redator.py` sem resultado.
