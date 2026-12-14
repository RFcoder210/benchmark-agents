# Análise de v15-repeticao contra v15 — 14/12/2026

## Fatos (calculados pelo Python)

### Resumo

- Tipo: lote de calibração (repetição para medir ruído)
- Execução de v15-repeticao: 2026-11-27 18:19; execução de v15: 2026-10-27 19:16

| Medida | v15-repeticao | v15 |
|---|---|---|
| Acertos | 44/45 (98%) | 44/45 (98%) |
| Ação registrar | 23/24 | 23/24 |
| Ação perguntar | 15/15 | 15/15 |
| Ação ignorar | 6/6 | 6/6 |
| Ordem original | 15/15 | 15/15 |
| Ordem invertida | 14/15 | 14/15 |
| Ordem girada | 15/15 | 15/15 |
| Erros de formato | 0 | 0 |
| Erros de acao | 1 | 1 |
| Erros de campos | 0 | 0 |
| Tempo médio (s) | 7,08 | 5,41 |
| Tempo médio sem a 1ª resposta (s) | 6,52 | 4,8 |
| Tokens médios por mensagem | 2808 | 2808 |

### Régua de aprovação

Régua usada: **normal**

| Condição | Valor | Limite | Cumprida |
|---|---|---|---|
| perdas de casos estáveis ✓ | 0 | 0 | sim |
| ganhos de casos estáveis ✓ | 0 | 2 | não |
| total de acertos não cai | 44 | 44 | sim |

**Decisão da régua: MANTER v15**

Total de acertos (casos x ordens): versão 44, base 44, máximo 45.

### Casos que mudaram

Nenhum caso mudou de situação (15 casos comparados).

### Erros da versão

| Caso | Ordem | Tipo | Campos errados | Observação |
|---|---|---|---|---|
| C08 | invertida | acao | acao | dica de categoria: transporte; categoria divergente (classificador: transporte); perguntou ['categoria']: "Em que foi esse gasto?" |

### Travas em Python acionadas

| Trava | v15-repeticao | v15 |
|---|---|---|
| chamada_recuperada | 0 | 0 |
| valor_travado | 1 | 1 |
| pagamento_retirado | 0 | 0 |
| pagamento_travado | 4 | 4 |
| categoria_travada | 1 | 1 |
| categoria_divergente | 2 | 2 |
| dica_categoria | 33 | 33 |

## Análise (redigida pelo modelo)

### Resumo  
Lote de calibração. Não há nova versão do agente. A execução de v15-repeticao mantém os mesmos acertos (44/45) e mesma distribuição por ação e ordem dos exemplos. A régua decidiu MANTER v15, com todas as condições cumpridas exceto a de ganhos de casos estáveis.

### O que mudou  
Nenhum caso mudou entre a base e a versão. Todos os 15 casos permaneceram inalterados. A situação de estável e sensível é idêntica nas duas versões: 14 estáveis, 1 sensível (C08).

### Erros  
Um erro ocorre no caso C08, ordem invertida, tipo ação: dica de categoria "transporte"; categoria divergente (classificador: transporte); perguntou "Em que foi esse gasto?" – este erro está presente tanto na versão quanto na base.

### Tempo e tokens  
Tempo médio: 7,08 s (versão) vs 5,41 s (base). Sem a 1ª resposta: 6,52 s vs 4,8 s. Máximo: 31,41 s vs 32,64 s. Tokens médios por mensagem: 2808 em ambas.  

### Conclusão  
A repetição não alterou o comportamento do agente. Não houve ganho de casos estáveis. A base e a versão têm a mesma consistência em acertos e erros. A decisão da régua é MANTER v15, conforme as condições estabelecidas.

## Verificação dos números

Todos os 12 números citados existem nos fatos.

## Verificação das afirmações sobre a régua

Afirmações que contradizem os fatos:
- "A régua decidiu MANTER v15, com todas as condições cumpridas exceto a de ganhos de casos estáveis" — fato: nem todas as condições foram cumpridas

## Como foi gerada

- Modelo: qwen3:4b-instruct
- Versão do Ollama: 0.40.4
- Tokens: 1349 de entrada e 373 de saída
- Tempo da chamada: 37,9 s
- Comando equivalente: `analisar.py --versao v15-repeticao --base v15`
