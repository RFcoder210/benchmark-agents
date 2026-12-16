# T06 — Conferência da régua no analisar.py e na página Análise

**Fase:** 2 — Conserto 4 (afirmações sobre a régua)
**Porte:** M
**Depende de:** T05
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
`redator.afirmacoes_erradas_da_regua(texto, fatos)` (T05) devolve a lista de trechos do texto do modelo que contradizem a régua, cada um como `{"trecho", "fato"}`. Falta mostrar o resultado onde a análise aparece: no arquivo Markdown gravado por `analisar.py` e na página "Análise" do painel. Como a verificação dos números, ela **informa, não bloqueia**: a análise é gravada mesmo com acusações.

## Arquivos para ler
- `redator.py` — `afirmacoes_erradas_da_regua()` e o formato da saída.
- `analisar.py` — `montar_markdown()` (seção "## Verificação dos números") e `main()` (o que é impresso no terminal).
- `app_pages/analise.py` — trecho do botão "Gerar análise" e da exibição (`st.session_state["analise_gerada"]`, `st.warning`/`st.success` dos números).
- `testar_analisar.py` (blocos `t_modelo_falso`, `t_sem_lastro_vazio`) e `testar_analise.py` (redator falso, `avisos()`).

## O que fazer
1. `analisar.py`:
   - `montar_markdown(fatos, redacao=None, sem_lastro=None, versao_ollama=None, regua_errada=None)`: o novo parâmetro vem **por último, com padrão None**, para não quebrar as chamadas existentes (a página chama com 4 argumentos posicionais).
   - Com redação do modelo, depois da seção "## Verificação dos números", acrescente a seção `## Verificação das afirmações sobre a régua`: se `regua_errada` é lista vazia, a linha `Nenhuma afirmação sobre a régua contradiz os fatos.`; se tem itens, `Afirmações que contradizem os fatos:` seguida de uma linha por item, no formato `- "<trecho>" — fato: <fato>`. Se `regua_errada` é `None` com redação (chamada antiga), não escreva a seção. Com `--sem-modelo`, nada muda.
   - Em `main()`, depois de `numeros_sem_lastro`, calcule `regua_errada = redator.afirmacoes_erradas_da_regua(redacao["texto"], fatos)`, passe-a a `montar_markdown` e imprima `Afirmações sobre a régua: nenhuma contradiz os fatos.` ou `Afirmações sobre a régua que contradizem os fatos: N` (N = quantidade).
2. `app_pages/analise.py`:
   - Ao gerar, calcule `regua_errada` como acima, passe-a a `montar_markdown` e guarde-a em `st.session_state["analise_gerada"]`.
   - Na exibição, depois do aviso dos números: `st.warning` com o título "Afirmações sobre a régua que contradizem os fatos:" e os itens (trecho e fato) quando houver; senão `st.success("Nenhuma afirmação sobre a régua contradiz os fatos.")`.
   - Sem CSS próprio (só componentes do Streamlit; tema "Grafite" fixo).
3. `testar_analisar.py`: acrescente verificações:
   - redator falso com `"A condição de perdas não foi atingida. A régua decidiu MANTER v15."` -> o arquivo gravado tem a seção nova com 1 item contendo "perdas" e "cumprida"; `main` imprime "contradizem os fatos: 1";
   - redator falso com `"A régua decidiu MANTER v15."` -> a seção diz "Nenhuma afirmação sobre a régua contradiz os fatos.";
   - `--sem-modelo` -> o arquivo não tem a seção nova;
   - `montar_markdown` chamado só com 4 argumentos posicionais continua funcionando (sem a seção nova).
4. `testar_analise.py`: acrescente verificações com redator falso:
   - texto com a frase falsa das perdas -> `avisos()` contém "régua" e "perdas";
   - texto sem afirmações sobre a régua (o falso atual, com "987") -> há um `success` com "Nenhuma afirmação sobre a régua".
   Se alguma verificação existente contar quantos `warning`/`success` a página mostra, ajuste a contagem para o comportamento novo e registre no Resultado; não apague verificações.
5. Rode `testar_redator.py`, `testar_analisar.py`, `testar_analise.py` e `testar_dashboard.py`.

## Arquivos a criar ou alterar
- `analisar.py`
- `app_pages/analise.py`
- `testar_analisar.py`
- `testar_analise.py`

## Critério de pronto (verificável)
- [ ] `.venv/Scripts/python testar_analisar.py` e `testar_analise.py` -> "N/N verificações passaram", código 0, com mais verificações que no fim da T05 (números no Resultado).
- [ ] `.venv/Scripts/python testar_redator.py` e `testar_dashboard.py` com todas as verificações passando.
- [ ] `.venv/Scripts/python analisar.py --versao v15-repeticao --base v15 --sem-modelo` roda sem erro; o arquivo gerado é apagado em seguida (não fica em `resultados/analises/`) e o Resultado confirma que não tem a seção nova.
- [ ] `git status --short resultados/` vazio ao fim.

## Não alterar
- `redator.py` (inclusive `afirmacoes_erradas_da_regua`, escrita na T05) e `testar_redator.py`.
- `fatos.py`, `resultados/resultados.csv`, brutos, `resultados/analises/*.md` existentes, `.streamlit/config.toml`.

## Cuidados
- Testes do painel: o redator é **sempre falso** (`redator.chamar_modelo` trocado e `redator.ollama.chat` trocado por função que falha); nunca o modelo real.
- O título da seção dos números (`## Verificação dos números`) não muda: testes existentes dependem dele. Atenção: `t_modelo_falso` em `testar_analisar.py` recorta o texto entre `## Verificação dos números` e `## Como foi gerada`; a seção nova fica dentro desse recorte e não pode trazer números que quebrem as verificações "lista 43" e "não lista 44 nem 45" (com o texto falso atual ela diz só "Nenhuma afirmação...", sem algarismos).
- Não abrir o conjunto oculto; não gravar no CSV.

## Resultado
Feito: `montar_markdown(..., regua_errada=None)` com a seção "## Verificação das afirmações sobre a régua" (só com redação e regua_errada não None); `main()` calcula, passa e imprime; página Análise calcula, guarda em `analise_gerada["regua_errada"]` e mostra `st.warning`/`st.success`. Testes novos: bloco `regua` em testar_analisar (+8) e 2 verificações em testar_analise (+3 no total, 1 sucesso e 1 par régua falsa + exceção).
Resultados: testar_analisar 43/43 (antes 35), testar_analise 43/43 (antes 40), testar_redator 94/94, testar_dashboard 43/43, todos código 0. Nenhuma contagem existente de warning/success precisou de ajuste.
`analisar.py --versao v15-repeticao --base v15 --sem-modelo` rodou sem erro; arquivo sem a seção nova (grep = 0), apagado em seguida; `git status --short resultados/` vazio.
Arquivos: analisar.py, app_pages/analise.py, testar_analisar.py, testar_analise.py.
