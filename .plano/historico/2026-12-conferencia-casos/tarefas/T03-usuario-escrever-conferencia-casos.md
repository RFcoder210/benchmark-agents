# T03 — (U) AGUARDA USUÁRIO: escrever afirmacoes_erradas_sobre_casos()

**Fase:** 1 — Função e testes
**Porte:** P
**Depende de:** T02
**Executor:** usuário (com orientação da sessão; a sessão só escreve a função se o usuário pedir explicitamente, e então a explica linha a linha)
**Revisão:** nenhuma

## Contexto mínimo
Esta é a parte central da terceira verificação do analista: a função que lê o texto do modelo e aponta as frases que dizem uma contagem de casos errada ("15 casos estáveis" quando são 14) ou a situação errada de um caso ("o C08 é estável" quando ele é sensível). A T01 deixou as partes prontas e a T02 o esqueleto com o roteiro e os testes, que hoje falham de propósito. O projeto é de aprendizado: pelo CLAUDE.md, as partes centrais ficam para o usuário escrever.

## Arquivos para ler
- `redator.py` — seção "VERIFICAÇÃO DAS AFIRMAÇÕES SOBRE OS CASOS": `PALAVRAS_SITUACAO`, `QUANTIFICADORES`, `pares_no_trecho()`, `contagens_por_situacao()`, `SITUACOES_DE_CASO`, `fato_da_contagem()`, `fato_do_caso()` e o esqueleto de `afirmacoes_erradas_sobre_casos()` com o roteiro na docstring.
- `testar_redator.py` — bloco `afirmacoes_erradas_sobre_casos` (a tabela de textos e resultados esperados).

## O que fazer
1. A sessão apresenta ao usuário, de forma didática (analogia: o conferente que confere a contagem do estoque contra a planilha, prateleira por prateleira), o roteiro da função e os conceitos de Python envolvidos: laço `for` dentro de laço, `isinstance()`, conjunto (`set`) e interseção (`&`), dicionário por compreensão, `break`. Mostra também a saída de `pares_no_trecho()` para 2 ou 3 frases reais, para o usuário ver o que a função recebe. **AGUARDA USUÁRIO.**
2. O usuário escreve `afirmacoes_erradas_sobre_casos(texto, fatos)` em `redator.py`, substituindo o `raise NotImplementedError`. Se ele pedir, a sessão escreve e explica linha a linha.
3. Rodar `.venv/Scripts/python testar_redator.py` (com `export PYTHONIOENCODING=utf-8` no Git Bash) até todas as verificações passarem. Se uma falhar, a sessão explica o caso que falhou, sem mudar o teste.
4. Rodar também `testar_analisar.py` e `testar_analise.py`.

## Arquivos a criar ou alterar
- `redator.py` (só a função `afirmacoes_erradas_sobre_casos`; ajuste nas partes prontas só se a sessão encontrar um defeito nelas, registrado no Resultado)

## Critério de pronto (verificável)
- [ ] `.venv/Scripts/python testar_redator.py` -> "N/N verificações passaram", código de saída 0.
- [ ] `testar_analisar.py` -> 43/43 e `testar_analise.py` -> 43/43.
- [ ] `grep -n "NotImplementedError" redator.py` sem resultado.
- [ ] O Resultado registra quem escreveu a função (usuário ou sessão a pedido, com a frase do pedido) e os conceitos explicados.

## Não alterar
- `testar_redator.py` (define o critério de pronto).
- `resultados/` inteiro, `fatos.py`, `analisar.py`, `app_pages/analise.py`, `PROMPT_ANALISTA`, a seção da régua.

## Cuidados
- Não assumir a decisão do usuário: se ele não estiver presente, a tarefa fica AGUARDA USUÁRIO.
- A função só lê o texto e os fatos; não chama o modelo, não grava arquivo.
- Comentários em português explicando cada bloco.
- Não abrir o conjunto oculto.

## Resultado
CONCLUIDA em 23/12/2026.
- **Quem escreveu:** a sessão, a pedido do usuário ("Escreva você: Eu escrevo a função, explico linha a linha e rodo os testes"). Antes, o usuário escolheu escrever ele mesmo, mas a versão dele não chegou ao arquivo em disco.
- **Conceitos explicados:** laço dentro de laço, isinstance(), conjunto e interseção (&), dicionário por compreensão, break.
- **Arquivo alterado:** redator.py (só a função afirmacoes_erradas_sobre_casos).
- **Evidência:** testar_redator 157/157, testar_analisar 43/43, testar_analise 43/43, saída 0 nos três; nenhum NotImplementedError em redator.py.
