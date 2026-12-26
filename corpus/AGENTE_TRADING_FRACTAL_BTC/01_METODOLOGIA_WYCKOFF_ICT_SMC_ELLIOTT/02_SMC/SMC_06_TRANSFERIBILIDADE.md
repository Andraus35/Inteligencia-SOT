---
document_id: DOC-SMC-06
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03.7
version: 1.0
created_at: 2026-12-26
status: APPROVED_BY_USER
decision: DEC-AT-015
epistemic_status: RESEARCH_OPERATIONALIZATION + HYPOTHESES (NOT_TESTED)
purpose: Rules for testing SMC hypotheses across the six project futures without assuming transfer.
dependencies: [DOC-SMC-00 v1.1, DOC-SMC-01 v2.0, DOC-SMC-02 v1.0, DOC-SMC-03 v1.0, DOC-SMC-04 v1.0, DOC-SMC-05 v1.0, DOC-COMMON-05 v1.1]
next_step: PH-03.8 (pesquisa prévia e documento).
---

# SMC 06 — TRANSFERIBILIDADE ENTRE OS SEIS FUTUROS

> Diz como levar uma hipótese de um contrato a outro sem presumir que ela vale. Não é setup, sinal de ordem nem evidência de vantagem.

## Pesquisa prévia

[DOC-PESQ-SMC-003](../../02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_003.md) (2026-12-26, com complemento). Não há estudo sobre transferência de conceitos SMC entre estes futuros. Os quatro estudos acadêmicos citados foram conhecidos só por resumo ou trecho.

## 1. Regra central

**Transferência é uma hipótese, testada contrato a contrato.** Uma definição homologada vale como definição nos seis; um resultado vale apenas no contrato, período e par de timeframes em que foi medido.

- Micro e padrão (MBT/BTC, MNQ/NQ, MGC/GC, MES/ES, SIL/SI) têm o mesmo subjacente e **séries separadas**. Juntar as amostras exige teste declarado antes.
- O Brent B é outra bolsa; nada da CME se presume para ele.

## 2. Ficha por instrumento

Toda análise declara esta ficha, com a data de conferência.

| Campo | Conteúdo |
|---|---|
| Identificação | bolsa, código, contrato padrão ou micro |
| Unidade e passo | tamanho, passo mínimo e valor do passo |
| Sessão | horários, pausas, manutenção e definição de data de negociação |
| Vencimento | ciclo, último dia e, se houver entrega física, primeiro aviso |
| Rolagem | critério (volume, posições em aberto ou dias) e data efetiva |
| Série | não ajustada, ajustada por diferença ou por razão |
| Limites | faixas de preço e pausas automáticas |
| Custo | piso em passos, por contrato |

### 2.1 Valores conferidos em 2026-12-26

| Contrato | Unidade | Passo | Sessão (CT) | Vencimento |
|---|---|---|---|---|
| BTC / MBT | 5 / 0,10 BTC | US$ 5 (US$ 25 / US$ 0,50) | 24/7; manutenção sáb. 2h–4h e seg.–sex. 16h00–16h02 | mensal; última sexta, 16h Londres |
| GC / MGC | 100 / 10 oz | 0,10 (US$ 10 / US$ 1) | dom. 17h – sex. 16h; pausa diária 16h–17h | terceiro dia útil antes do fim do mês |
| SI / SIL | 5.000 / 1.000 oz | 0,005 (US$ 25 / US$ 5) | igual ao ouro | terceiro dia útil antes do fim do mês |
| ES / MES | US$ 50 / US$ 5 por ponto | 0,25 (US$ 12,50 / US$ 1,25) | dom. 17h – sex. 16h; pausa diária 16h–17h | trimestral; ES encerra 9h30 ET da terceira sexta |
| NQ / MNQ | US$ 20 / US$ 2 por ponto | 0,25 (US$ 5, derivado / US$ 0,50) | `[NÃO VERIFICADO]` na página do NQ; FAQ dos micros | trimestral |
| Brent B | 1.000 barris | US$ 0,01 (US$ 10, derivado) | 01h00–23h00 de Londres | último dia útil do segundo mês anterior |

Fontes e links: DOC-PESQ-SMC-003 §3 e §9.

**Não verificado:** primeiro aviso de entrega dos metais; limites do Brent; página própria do NQ. Sem esses dados, o instrumento afetado não entra em teste.

## 3. Tempo: dia, semana e sessão

A matriz S1→H4, D1→H1, H4→M15, H1→M5 é a mesma; a construção dos candles não é.

- O candle diário e o semanal seguem a **data de negociação da bolsa**, declarada na ficha.
- No Bitcoin, negócios de fim de semana e feriado pertencem à data do dia útil seguinte.
- **Bitcoin antes e depois de 29/05/2026 são amostras separadas** até teste em contrário. O gap de fim de semana só existe na primeira.
- O horário do dia é normalizado por contrato: cada barra é comparada com o padrão do mesmo horário, estimado **apenas com dados passados**.

## 4. Série contínua e rolagem

| Tipo de regra | Preço a usar |
|---|---|
| Nível absoluto (número redondo, H-SMC-m03; máxima ou mínima anterior) | contrato não ajustado |
| Distância em preço (tamanho de zona, excursão) | ajuste por diferença |
| Retorno percentual | ajuste por razão |

- O critério de rolagem e o ajuste são fixados antes do teste e contados como variantes se forem mais de um.
- O ajuste reescreve o passado; o teste usa a série **como era conhecida** em cada instante ou declara a limitação.
- Zona ou nível criado antes da rolagem é convertido pelo mesmo ajuste ou descartado; a escolha é declarada.

## 5. Parâmetros

- Tolerâncias, tamanhos mínimos e distâncias em **unidades relativas** (múltiplos de ATR da mesma escala) e nunca abaixo de um número mínimo de passos.
- Contagens em barras (`N`, `k`, `h`, `H`) mantêm o mesmo valor entre contratos no teste principal; como o número de barras por dia difere, o relato mostra também o tempo decorrido.
- Ajustar parâmetro por instrumento cria nova variante e exige período fora da amostra próprio.

## 6. Marcações e exclusões

Eventos com janela que toque um destes fatos são marcados e analisados à parte, com a regra definida antes:

- rolagem ou vencimento;
- pausa por limite ou interrupção automática;
- manutenção, pausa diária ou feriado;
- dado ausente (`NAO_CLASSIFICAR`, como no DOC-SMC-03).

## 7. Como relatar a transferência

| Estado | Condição |
|---|---|
| `NAO_TESTADO` | Sem teste no contrato. É o estado inicial de todos. |
| `INDETERMINADO` | Testado, sem poder estatístico suficiente (DOC-COMMON-05 §9). |
| `NAO_REPRODUZIDO` | Com poder, não difere da referência de acaso. |
| `REPRODUZIDO` | Difere das referências, fora da amostra, com custos e correção por teste múltiplo, na mesma definição. |

`REPRODUZIDO` descreve aquele contrato e período. Não é homologação nem autorização de execução.

## 8. Hipóteses

| ID | Hipótese | Refutada se |
|---|---|---|
| H-SMC-T01 | O efeito medido num contrato padrão também aparece no micro correspondente. | O micro fica na faixa do acaso com poder suficiente, ou difere do padrão além da incerteza. |
| H-SMC-T02 | Parâmetros em unidades relativas reduzem a diferença entre contratos em relação a parâmetros fixos. | A dispersão entre contratos não diminui. |
| H-SMC-T03 | No Bitcoin, as frequências de eventos micro diferem antes e depois de 29/05/2026. | Diferença compatível com a variação entre períodos de mesmo tamanho. |

Cada contrato × variante conta como tentativa no teste múltiplo. O período posterior a 29/05/2026 ainda é curto; `INDETERMINADO` é o resultado esperado enquanto não houver amostra.

## 9. Limites

- Especificações mudam: conferir de novo antes de qualquer teste.
- Volume, custo real e liquidez por horário não foram medidos; fontes de dados ficam para depois da PH-03.9.
- Testes: `NOT RUN`.

## 10. Checklist

- [x] Os seis instrumentos, com lacunas declaradas.
- [x] Macro e micro: construção de candles, sessão e série.
- [x] Sem alvo, stop, risco ou execução.
- [x] Hipóteses falsificáveis.
- [x] Pesquisa prévia registrada.
- [x] Homologação do usuário (DEC-AT-015).
