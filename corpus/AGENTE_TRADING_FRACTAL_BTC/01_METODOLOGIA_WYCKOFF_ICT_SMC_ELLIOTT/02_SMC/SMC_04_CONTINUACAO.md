---
document_id: DOC-SMC-04
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03.5
version: 1.0
created_at: 2026-12-26
status: APPROVED_BY_USER
approved_at: 2026-12-26
epistemic_status: RESEARCH_HYPOTHESES (NOT_TESTED)
purpose: SMC continuation models as falsifiable research hypotheses, bullish and bearish.
dependencies: [DOC-SMC-01 v2.0, DOC-SMC-02 v1.0, DOC-SMC-03 v1.0, DOC-COMMON-04 v3.0, DOC-COMMON-05 v1.0]
next_step: PH-03.6 (DOC-SMC-05, READY_FOR_REVIEW).
---

# SMC 04 — MODELOS DE CONTINUAÇÃO

> Hipóteses de pesquisa com uma única escola (SMC). Não são instrução de execução, não definem alvo, stop, risco ou tamanho de posição e não têm evidência de vantagem. Regras e estados vêm dos DOC-SMC-01 a 03.

## Pesquisa prévia

Registro: [DOC-PESQ-SMC-001](../../02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_001.md) (2026-12-26). Não há estudo que teste estes modelos. A pesquisa acrescentou a referência de acaso com a mesma geometria, o menor efeito detectável e o teste de look-ahead (§6).

## 1. Identificação

| `setup_id` | Ideia | Direção |
|---|---|---|
| M-SMC-C1-B / C1-S | Excursão contra a tendência, retorno e novo rompimento a favor | Alta / baixa |
| M-SMC-C2-B / C2-S | Rompimento macro aceito e reteste que se sustenta | Alta / baixa |

Alta e baixa são variantes testadas separadamente.

## 2. Contexto macro e gate de espera

| Exigência | C1 | C2 |
|---|---|---|
| Regime (DOC-SMC-01 §4) | Tendência na direção do modelo | Aceitação (`k` fechamentos) além da âncora, na direção do modelo |
| Localização (alta; baixa espelhada) | Discount ou borda inferior | Reteste do nível rompido |
| Espera que bloqueia | Qualquer uma do §8 | Qualquer uma, exceto `AGUARDAR_RETESTE`, que o próprio modelo acompanha |
| Cenário alternativo | CHoCH macro: transição | Reentrada na faixa |

Lateralização: em `FAIXA` nenhum dos dois se aplica; faixa não é tratada como acumulação.

## 3. Sequência micro e confirmação (variante de alta)

### M-SMC-C1-B

| Ordem | Observação | Confirmação | Invalida |
|---:|---|---|---|
| 1 | E07a ou E07b abaixo de um pivô micro escolhido antes | Fechamento de volta acima | `k` fechamentos abaixo |
| 2 | E02 (BOS micro) ou E03 (CHoCH micro) para cima | Fechamento além do pivô | Fechamento abaixo do extremo da excursão |
| 3 | Zona E09 ou E10 criada por esse movimento | `confirmation_ts` da zona | `close_beyond_far_edge` |
| 4 | `zone_touched` dentro de `h` | Toque registrado | Sem toque em `h`: `NAO_CONFIRMADO`, permanece na amostra |

### M-SMC-C2-B

| Ordem | Observação | Confirmação | Invalida |
|---:|---|---|---|
| 1 | Aceitação macro acima da âncora | `k` fechamentos | Fechamento de volta antes de `k` |
| 2 | Retorno ao nível rompido dentro de `h` | Toque no nível | Sem retorno em `h`: caso `NAO_CONFIRMADO` |
| 3 | Sustentação: nenhum fechamento **macro** abaixo do nível até E02 micro para cima | E02 confirmado | Fechamento macro de volta à faixa |

- **Menor sequência suficiente:** C1: passos 1 e 2 (3 e 4 são a variante com reteste, testada à parte). C2: passos 1 a 3.
- **Primeiro instante sem look-ahead:** o fechamento do candle que completa o último passo exigido.
- **Mesma observação:** em C1, o BOS, o displacement, o FVG e o OB do mesmo movimento contam uma vez.
- **Inducement (E08):** registrado quando ocorre; não é exigido.

## 4. Invalidação, falha e não classificação

| Situação | Estado |
|---|---|
| CHoCH macro antes da confirmação | `INVALIDADO` |
| Fechamento macro aceito além da âncora oposta | `INVALIDADO` |
| Sequência incompleta ao fim de `h` | `NAO_CONFIRMADO` |
| Ordem intrabarra necessária e sem dados de negócios | `INDETERMINADO` |
| Rolagem, gap de sessão ou dado ausente na janela | `NAO_CLASSIFICAR` |
| Preço no centro, chop, compressão sem resolução | `BLOQUEAR_MICRO` |

## 5. Variante de baixa e assimetria

A baixa espelha as regras: excursão acima de pivô, rompimento para baixo, localização em premium ou borda superior. A simetria é **hipótese**: velocidade, liquidez e sessão podem diferir por direção e por instrumento; os resultados não são somados antes de comparar.

## 6. Avaliação posterior

- **Consequência medida:** fechamento micro além do último pivô macro na direção do modelo, dentro de `H` barras micro, **antes** de qualquer invalidação do §4.
- **Resultado:** `SUCESSO` se ocorrer primeiro; `FALHA` se a invalidação vier primeiro; `INDETERMINADO` se nenhum ou se os dois na mesma barra.
- **Também registrar:** excursão máxima a favor e contra, em ticks, e custos para leitura líquida (DOC-COMMON-05).
- **Comparação de base:** continuação simples por rompimento de máxima de `n` barras no mesmo regime.
- **Referência de acaso:** mesmos pontos de decisão, distâncias até a consequência e até a invalidação, em mercados embaralhados; um resultado só conta se superar essa faixa.
- **Poder:** pré-registrar o menor efeito detectável com a amostra; amostra incapaz de detectá-lo resulta em `INDETERMINADO`.
- **Look-ahead:** testar que nenhum evento, em nenhum timeframe, é visível antes de `confirmation_ts`.
- **Ablações:** sem gate macro; sem passo 1 (C1); sem reteste.

`h`, `H`, `k`, `n` e os parâmetros dos documentos anteriores são pré-registrados; cada combinação conta como variante.

## 7. Matriz de confluência

Apenas SMC: contexto, estrutura, localização, liquidez inferida, sequência e invalidação. Wyckoff, ICT e PO3: `NÃO AVALIADO` neste documento; a comparação é das PH-06 a PH-08.

## 8. Hipóteses

| ID | Hipótese | Refutada se |
|---|---|---|
| H-SMC-C01 | C1 tem consequência diferente da comparação de base. | Sem diferença fora da amostra, após custos. |
| H-SMC-C02 | Exigir o reteste (passos 3 e 4) muda o resultado de C1. | Sem diferença, ou só reduz a amostra. |
| H-SMC-C03 | C2 difere da comparação de base. | Sem diferença fora da amostra. |

## 9. Limites e evidência contrária

- Regras e parâmetros são escolhas da pesquisa; outra escolha gera outra amostra.
- Nem DOC-EVID-SMC-01 nem DOC-PESQ-SMC-001 encontraram estudo revisado que teste estes eventos; um teste aberto, comercial e em câmbio semanal, ficou dentro do acaso para OB, FVG e sweep.
- Condicionar ao regime já embute a direção: um resultado positivo pode ser só tendência, o que a comparação de base precisa isolar.
- Testes: `NOT RUN` (replay, backtest, fora da amostra, custos).

## 10. Checklist

- [x] Alta e baixa separadas; não trade e indeterminação definidos.
- [x] Sem alvo, stop, risco ou instrução de execução.
- [x] Hipóteses falsificáveis com comparação de base.
- [x] Homologação do usuário (2026-12-26, DEC-AT-010), como hipótese não testada.
