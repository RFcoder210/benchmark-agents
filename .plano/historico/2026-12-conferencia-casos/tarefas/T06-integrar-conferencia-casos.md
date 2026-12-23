# T06 — Conferência dos casos no analisar.py e na página Análise

**Fase:** 3 — Integração e documentação
**Porte:** M
**Depende de:** T05
**Executor:** executor-tarefa
**Revisão:** nenhuma

## Contexto mínimo
`redator.afirmacoes_erradas_sobre_casos(texto, fatos)` (T03, ajustada na T05) devolve a lista de trechos do texto do modelo que contradizem os fatos sobre os casos, cada um como `{"trecho", "fato"}`. Falta mostrar o resultado onde a análise aparece: no arquivo Markdown gravado por `analisar.py` e na página "Análise" do painel, do mesmo jeito que a conferência da régua (feita no plano anterior). Ela **informa, não bloqueia**: a análise é gravada mesmo com acusações.

## Arquivos para ler
- `redator.py` — `afirmacoes_erradas_sobre_casos()` e o formato da saída.
- `analisar.py` — `montar_markdown()` (seções "## Verificação dos números" e "## Verificação das afirmações sobre a régua") e `main()` (o que é impresso no terminal).
- `app_pages/analise.py` — trecho do botão "Gerar análise" e da exibição (`st.session_state["analise_gerada"]`, `st.warning`/`st.success`).
- `testar_analisar.py` (blocos `t_modelo_falso` e `t_regua`) e `testar_analise.py` (redator falso `texto_falso`, `avisos()`).

## O que fazer
1. `analisar.py`:
   - `montar_markdown(fatos, redacao=None, sem_lastro=None, versao_ollama=None, regua_errada=None, casos_errados=None)`: o novo parâmetro vem **por último, com padrão None**, para não quebrar chamadas existentes.
   - Com redação do modelo e `casos_errados` não None, depois da seção da régua (e antes de "## Como foi gerada"), acrescente `## Verificação das afirmações sobre os casos`: lista vazia -> `Nenhuma afirmação sobre os casos contradiz os fatos.`; com itens -> `Afirmações que contradizem os fatos:` e uma linha por item, `- "<trecho>" — fato: <fato>`. Com `casos_errados` None, a seção não aparece. Com `--sem-modelo`, nada muda.
   - Em `main()`, depois de `regua_errada`, calcule `casos_errados = redator.afirmacoes_erradas_sobre_casos(redacao["texto"], fatos)`, passe a `montar_markdown` e imprima `Afirmações sobre os casos: nenhuma contradiz os fatos.` ou `Afirmações sobre os casos que contradizem os fatos: N`.
2. `app_pages/analise.py`:
   - Ao gerar, calcule `casos_errados` como acima, passe a `montar_markdown` e guarde em `st.session_state["analise_gerada"]["casos_errados"]`.
   - Na exibição, depois do aviso da régua: `st.warning("Afirmações sobre os casos que contradizem os fatos:\n\n" + itens)` quando houver; senão `st.success("Nenhuma afirmação sobre os casos contradiz os fatos.")`. Use `.get("casos_errados")` ao ler o guardado, para não quebrar com um resultado guardado antes da mudança.
   - Sem CSS próprio (só componentes do Streamlit; tema "Grafite" fixo).
3. `testar_analisar.py`: acrescente verificações (redator falso, `ambiente.conferir_ollama`/`versao_ollama` trocados, pasta temporária, como em `t_regua`):
   - texto falso `"Todos os 15 casos permaneceram estáveis. A régua decidiu MANTER v15."` -> o arquivo tem a seção nova com 1 item contendo "estáveis" e "14"; `main` imprime "sobre os casos que contradizem os fatos: 1";
   - texto falso `"Há 14 casos estáveis e 1 sensível (C08)."` -> a seção diz "Nenhuma afirmação sobre os casos contradiz os fatos.";
   - `--sem-modelo` -> o arquivo não tem a seção nova;
   - `montar_markdown` chamado só com 5 argumentos posicionais (sem `casos_errados`) continua funcionando, sem a seção nova.
4. `testar_analise.py`: com redator falso:
   - texto com `"O C08 é estável."` -> `avisos()` contém "casos" e "C08";
   - com o falso atual (`texto_falso`, "44/45 casos e 987 foram perdidos") -> há um `success` com "Nenhuma afirmação sobre os casos".
   Se alguma verificação existente contar quantos `warning`/`success` a página mostra, ajuste a contagem para o comportamento novo e registre no Resultado; não apague verificações.
5. Rode `testar_redator.py`, `testar_analisar.py`, `testar_analise.py` e `testar_dashboard.py`.

## Arquivos a criar ou alterar
- `analisar.py`
- `app_pages/analise.py`
- `testar_analisar.py`
- `testar_analise.py`

## Critério de pronto (verificável)
- [ ] `.venv/Scripts/python testar_analisar.py` e `testar_analise.py` -> "N/N verificações passaram", código 0, cada um com mais verificações que 43 (números no Resultado).
- [ ] `testar_redator.py` (mesmo N do fim da T05) e `testar_dashboard.py` (43/43) passando.
- [ ] `.venv/Scripts/python analisar.py --versao v15-repeticao --base v15 --sem-modelo` roda sem erro; o arquivo gerado é apagado em seguida e o Resultado confirma que ele não tinha a seção nova.
- [ ] `git status --short resultados/` vazio ao fim.

## Não alterar
- `redator.py` e `testar_redator.py`.
- `fatos.py`, `resultados/resultados.csv`, brutos, `resultados/analises/*.md` existentes, `.streamlit/config.toml`.

## Cuidados
- Testes do painel: o redator é **sempre falso** (`redator.chamar_modelo` trocado e `redator.ollama.chat` trocado por função que falha); nunca o modelo real.
- Os títulos `## Verificação dos números` e `## Verificação das afirmações sobre a régua` não mudam: testes existentes dependem deles. `t_modelo_falso` recorta de `## Verificação dos números` até `## Como foi gerada` e exige que o recorte não tenha "44" nem "45": com o texto falso atual ("43/45, contra 44/45") a seção nova diz só "Nenhuma afirmação...", sem algarismos — confira. `t_regua` recorta da régua até `## Como foi gerada`: a seção nova entra nesse recorte; confira que as verificações dele continuam passando.
- Em `testar_analise.py`, uma verificação exige que "44" não apareça nos avisos com o `texto_falso`: a conferência dos casos não pode acusar esse texto (a T01 garante que "perdidos" não é perda).
- Não abrir o conjunto oculto; não gravar no CSV; não chamar o modelo.

## Resultado
CONCLUÍDA em 23/12/2026.

- Feito: `montar_markdown()` ganhou `casos_errados` (último parâmetro, padrão None) e a seção "Verificação das afirmações sobre os casos"; `main()` imprime o resultado; a página Análise mostra aviso ou sucesso (lê com `.get`). A conferência só informa.
- Arquivos: `analisar.py`, `app_pages/analise.py`, `testar_analisar.py`, `testar_analise.py`.
- `testar_analisar.py`: 51/51 (antes 43), código 0. `testar_analise.py`: 46/46 (antes 43), código 0.
- `testar_redator.py`: 163/163, código 0. Com a saída redirecionada é preciso `PYTHONIOENCODING=utf-8`: sem isso ele sai com código 1 ao imprimir o símbolo de "estável" na codificação do Windows (o arquivo está em "Não alterar" e não foi mexido).
- `testar_dashboard.py`: 43/43, código 0.
- `analisar.py --versao v15-repeticao --base v15 --sem-modelo`: código 0; o arquivo gerado não tinha a seção nova e foi apagado; `git status --short resultados/` vazio.
- Nenhuma verificação existente precisou de ajuste de contagem. Modelo não chamado; sem commit.
