# T04 — Teste e esqueleto da conferência das afirmações sobre a régua

**Fase:** 2 — Conserto 4 (afirmações sobre a régua)
**Porte:** M
**Depende de:** T03
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
A verificação atual do analista (`numeros_sem_lastro()`) confere se cada número do texto existe nos fatos, mas não o que se afirma com ele. Na análise aprovada de 08/12/2026, o modelo escreveu "A condição de perdas de casos estáveis também não foi atingida (valor 0)", quando a condição estava **cumprida**. Decisão do plano: conferir em Python, sem mudar o prompt, as afirmações sobre as condições da régua e sobre a decisão (APROVAR/MANTER). Esta tarefa prepara tudo para o usuário: funções de apoio prontas, o esqueleto de `afirmacoes_erradas_da_regua()` com roteiro, e os testes (que falham de propósito até a T05, quando o usuário escreve a função).

## Arquivos para ler
- `redator.py` — o estilo dos esqueletos da T06 anterior (`numeros_do_texto`, `numeros_sem_lastro`: docstring com roteiro e "Conceitos").
- `fatos.py` — `comparar_com_base()`: `comparacao["condicoes"]` é uma lista de `{"nome", "valor", "limite", "cumprida"}` com os nomes exatos `"perdas de casos estáveis ✓"`, `"ganhos de casos estáveis ✓"`, `"total de acertos não cai"` e `"subida do caso-alvo <CASO> (ordens)"`; `comparacao["aprovada"]` é True/False; a régua neutra não tem a condição de ganhos.
- `testar_redator.py` — estrutura dos testes.
- As análises reais de 08/12/2026 em `resultados/analises/`: `analise_v15-repeticao_vs_v15_2026-12-08_174959.md` (geração 1), `..._180114.md` (geração 2), `..._182005.md` (geração 3) e `..._183716.md` (geração 4, idêntica à 2). O texto do modelo fica entre as linhas `## Análise (redigida pelo modelo)` e `## Verificação dos números`.

## O que fazer
1. Em `redator.py`, numa seção nova "VERIFICAÇÃO DAS AFIRMAÇÕES SOBRE A RÉGUA", crie as **partes prontas** (executor), comentadas em português:
   - `VERBOS_JULGAMENTO = ("cumprid", "atingid", "satisfeit", "atendid", "respeitad")` — radicais que indicam que o trecho julga uma condição.
   - `PALAVRAS_CONDICAO = {"perdas": ("perda",), "ganhos": ("ganho",), "total": ("total",), "subida": ("alvo", "subida")}` — a chave é a primeira palavra do nome da condição.
   - `frases_do_texto(texto)`: devolve a lista de trechos (strings sem espaços nas pontas, sem vazios). Divide por linha; ignora linhas de título (começam com `#`); tira marcadores de lista (`- `, `* `) do início; dentro da linha, divide em `.`, `!` ou `?` que **não** estejam entre dois algarismos (7.08 não é dividido), em `;` e nos conectivos `, mas `, `, pois `, ` porque ` e `, enquanto `.
   - `condicao_citada(trecho, condicoes)`: devolve o dicionário da condição cujas palavras (de `PALAVRAS_CONDICAO`, pela primeira palavra do nome) aparecem no trecho em minúsculas; devolve `None` se nenhuma ou mais de uma condição aparecer.
   - `tem_negacao(trecho)`: True se o trecho, em minúsculas, tem a palavra "não" ou "nao" (como palavra inteira) ou contém "descumprid".
2. Crie o **esqueleto** de `afirmacoes_erradas_da_regua(texto, fatos)` que levanta `NotImplementedError("Tarefa T05: escreva esta função")`, com docstring de contrato e roteiro:
   - Devolve uma lista de dicionários `{"trecho": <trecho como está no texto>, "fato": <o que os fatos dizem>}`, na ordem do texto; lista vazia se nada contradiz os fatos.
   - Roteiro: para cada trecho de `frases_do_texto(texto)`, com `t = trecho.lower()`:
     a. **Condição**: se algum verbo de `VERBOS_JULGAMENTO` está em `t` e `"ou não"` não está em `t` (frase neutra), então `diz_cumprida = not tem_negacao(trecho)`. Se `"todas as condições"` está em `t`, o valor real é `all(c["cumprida"] for c in condicoes)`; senão, `c = condicao_citada(trecho, condicoes)` e o valor real é `c["cumprida"]` (se `c` for `None`, pule). Se `diz_cumprida` difere do real, acrescente o trecho com `fato` = `"condição '<nome>': cumprida (valor V, limite L)"` ou `"... não cumprida ..."` (para "todas as condições": `"nem todas as condições foram cumpridas"` ou `"todas as condições foram cumpridas"`).
     b. **Decisão**: se `"APROVAR"` está no trecho (maiúsculas) ou `"aprovad"` está em `t`, a frase diz "aprovada" quando não há negação (ou quando é `"APROVAR"`); se `"MANTER"` está no trecho (maiúsculas), a frase diz "não aprovada". Se o que a frase diz difere de `comparacao["aprovada"]`, acrescente o trecho com `fato` = `"decisão da régua: APROVAR <versão>"` ou `"decisão da régua: MANTER <base>"`.
     c. Um mesmo trecho entra no máximo uma vez.
   - Conceitos: laço for, `in` com textos, `any()`/`all()`, dicionário, lista de dicionários.
3. **Antes** de escrever os testes no projeto, valide o roteiro: implemente-o num arquivo temporário fora do repositório (no diretório temporário da sessão), rode-o contra os casos abaixo e as quatro análises reais e confirme os resultados esperados. Se algum caso não bater, ajuste as **partes prontas** (listas de palavras, separadores) ou o roteiro, nunca o resultado esperado das análises reais. Apague o arquivo temporário; a solução **não** fica em `redator.py`.
4. Em `testar_redator.py`, acrescente o bloco `bloco("afirmações sobre a régua", ...)`. Use `fatos` reais de `v15-repeticao` × `v15` (régua normal; perdas cumprida, ganhos não cumprida, total cumprida; MANTER v15) e cópias com `copy.deepcopy`:
   - Partes prontas (devem passar já nesta tarefa): `frases_do_texto("Tempo de 7.08 s. Fim.")` == `["Tempo de 7.08 s", "Fim"]`; títulos `##`/`###` ignorados; `"A condição de ganhos não foi cumprida, mas a de perdas foi cumprida."` vira dois trechos; `condicao_citada` acha perdas, ganhos, total e (com uma cópia dirigida) o alvo, e devolve `None` para trecho com duas condições; `tem_negacao("também não foi atingida")` é True e `tem_negacao("anotação")` é False.
   - Função do usuário (falham de propósito até a T05), com os fatos reais:
     | Texto | Acusações esperadas |
     |---|---|
     | "A condição de perdas não foi atingida." | 1 (trecho com "perdas"; fato com "cumprida (valor 0") |
     | "A condição de perdas foi cumprida." | 0 |
     | "A condição de ganhos foi cumprida." | 1 |
     | "A condição de ganhos não foi cumprida." | 0 |
     | "Todas as condições foram cumpridas." | 1 |
     | "A régua decidiu MANTER v15, com todas as condições cumpridas ou não conforme definido." | 0 |
     | "Não houve ganho de casos estáveis (valor 0)." | 0 |
     | "A condição de ganhos não foi cumprida, mas a de perdas foi cumprida." | 0 |
     | "A versão foi aprovada pela régua." | 1 (fato com "MANTER v15") |
     | "A régua decidiu MANTER v15." | 0 |
     | "Por ser calibração, não se fala em aprovação." | 0 |
   - Cópia com `aprovada = True` e todas as condições cumpridas: "A régua decidiu MANTER v15." -> 1; "A versão foi aprovada." -> 0; "A versão não foi aprovada." -> 1.
   - Cópia neutra (condições só de perdas e total): "A condição de ganhos foi cumprida." -> 0 (condição inexistente é ignorada).
   - Cópia dirigida (condição `"subida do caso-alvo C08 (ordens)"` com `cumprida` False): "A condição do caso-alvo foi cumprida." -> 1.
   - **Análises reais de 08/12/2026** (lidas dos arquivos, só o trecho do modelo): geração 1 -> 0 acusações; geração 2 -> exatamente 1, com "perdas" no trecho; geração 3 -> 0; geração 4 -> exatamente 1, com "perdas" no trecho.
   - Cada verificação da função do usuário roda dentro de `bloco(...)`, para que o `NotImplementedError` vire FALHA, não pare o teste.
5. No topo de `testar_redator.py`, atualize o comentário: até a T05, as verificações de `afirmacoes_erradas_da_regua` falham de propósito.
6. Rode `testar_redator.py`, `testar_analisar.py` e `testar_analise.py`.

## Arquivos a criar ou alterar
- `redator.py`
- `testar_redator.py`

## Critério de pronto (verificável)
- [ ] `.venv/Scripts/python testar_redator.py`: todas as verificações antigas e as das partes prontas passam; **só** as verificações de `afirmacoes_erradas_da_regua` falham (lista no Resultado, com o total "X/Y verificações passaram").
- [ ] `.venv/Scripts/python testar_analisar.py` e `testar_analise.py` com todas as verificações passando (mesmos números do fim da T03).
- [ ] O Resultado traz a evidência da validação do passo 3 (saída da implementação provisória para cada caso e para as 4 análises reais) e confirma que o arquivo provisório foi apagado.
- [ ] `grep -n "NotImplementedError" redator.py` mostra o esqueleto de `afirmacoes_erradas_da_regua`.
- [ ] `git diff --stat` mostra só `redator.py` e `testar_redator.py` (além de `.plano/`).

## Não alterar
- `resultados/analises/*.md` (são dados de referência dos testes), `resultados/resultados.csv`, brutos.
- `PROMPT_ANALISTA`, `numeros_do_texto()`, `numeros_sem_lastro()`, `numeros_permitidos()`, `fatos.py`, `analisar.py`, `app_pages/analise.py`.
- Verificações existentes de `testar_redator.py`.

## Cuidados
- Não deixe a solução da função do usuário no projeto: é a parte central que ele vai escrever (CLAUDE.md, seção 1).
- O hook `testar-ao-editar` vai mostrar FALHA nas verificações novas: é esperado até a T05.
- Não abra o conjunto oculto. Não chame o modelo.
- Comparação de textos em minúsculas para palavras comuns; "APROVAR" e "MANTER" em maiúsculas (são as palavras que os fatos usam na decisão).

## Resultado
Feito: em `redator.py`, seção "VERIFICAÇÃO DAS AFIRMAÇÕES SOBRE A RÉGUA" com `VERBOS_JULGAMENTO`, `PALAVRAS_CONDICAO`, `frases_do_texto`, `condicao_citada`, `tem_negacao` (prontas) e o esqueleto `afirmacoes_erradas_da_regua` (NotImplementedError, linha 242, com contrato e roteiro). Em `testar_redator.py`: comentário do topo e dois blocos novos (partes prontas; função do usuário).

Validação do roteiro (implementação provisória fora do repositório, já apagada): as 11 linhas da tabela bateram (1,0,1,0,1,0,0,0,1,0,0); cópia aprovada: MANTER->1, "aprovada"->0, "não aprovada"->1; neutra: 0; dirigida: 1. Análises reais: 174959 -> 0; 180114 -> 1 ("A condição de perdas de casos estáveis também não foi atingida (valor 0)", fato "cumprida (valor 0, limite 0)"); 182005 -> 0; 183716 -> 1 (mesmo trecho). Nenhum ajuste foi necessário.

Verificação: testar_redator.py 72/73 passaram; a única falha é `afirmacoes_erradas_da_regua (exceção) -> NotImplementedError('Tarefa T05: escreva esta função')` (o bloco inteiro cai numa falha só, pois a exceção interrompe o bloco). testar_analisar 35/35; testar_analise 40/40. git status: só redator.py e testar_redator.py (além de .plano/).
