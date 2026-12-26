---
document_id: DOC-SMC-02
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03.3
version: 1.0
created_at: 2026-12-25
status: APPROVED_BY_USER
approved_at: 2026-12-26
epistemic_status: SOURCE_VARIANTS + RESEARCH_OPERATIONALIZATION + HYPOTHESES (NOT_TESTED)
purpose: SMC micro events with observable rules, confirmation time and invalidation.
external_evidence: [DOC-EVID-SMC-01]
dependencies: [DOC-SMC-00 v1.1, DOC-SMC-01 v2.0, DOC-COMMON-01 v3.1, DOC-COMMON-03 v3.0, DOC-COMMON-05 v1.0]
not_consulted_by_design: [SOT/Bot repositories, material em quarentena, PH-04 ICT]
next_step: PH-03.4 (DOC-SMC-03, READY_FOR_REVIEW).
---

# SMC 02 — EVENTOS MICRO

> Fichas de detecção de fatos de preço. Não são setup, sinal de ordem nem evidência de edge. Contexto e bloqueios: [DOC-SMC-01](SMC_01_MACRO_v2.md). Vocabulário: [DOC-SMC-00](SMC_00_MODELO_OPERACIONAL_E_TERMINOLOGIA.md).

## 1. Regras comuns a todos os eventos

- **Escala:** a micro é o segundo timeframe do par (H4, H1, M15, M5). Somente candles fechados.
- **Horário:** cada evento guarda `event_start_ts` e `confirmation_ts` (quando ficou conhecido). Nada é usado antes de `confirmation_ts`.
- **Estados:** `CANDIDATO → EM_FORMACAO → CONFIRMADO / NAO_CONFIRMADO`; `CONFIRMADO → INVALIDADO`; `INDETERMINADO` se o dado não permite decidir.
- **Identidade:** `event_id`, `underlying_observation_id`, `derived_from_observation_ids`, contrato, venue, timeframe.
- **Bloqueio:** se o DOC-SMC-01 §8 der `BLOQUEAR_MICRO` ou `NAO_CLASSIFICAR`, o evento é **registrado**, mas não avaliado como oportunidade. Registrar os bloqueados preserva o denominador.
- **Parâmetros pré-registrados, sem valor padrão:** `L/R` micro; `k` de aceitação; `m` de displacement; período `a` do ATR; tolerância `τ` de EQH/EQL; largura mínima `w` de FVG; horizonte `h` de retorno.

As regras abaixo são `[PESQUISA]`, salvo o trecho atribuído em §9.

## 2. Eventos de estrutura

| ID | Evento | Observação e confirmação | Invalida quando | Não implica |
|---|---|---|---|---|
| E01 | Pivô micro | Máxima (mínima) maior (menor) que as `L` barras anteriores e `R` posteriores; `confirmation_ts` = fechamento da `R`-ésima posterior. | Não se invalida; pode ser rompido. | Ordens no nível. |
| E02 | BOS micro | Fechamento além do último pivô confirmado, no sentido da sequência micro. Pavio registrado à parte. | `k` fechamentos de volta antes da aceitação → `NAO_CONFIRMADO`. | Continuação; mudança do regime macro. |
| E03 | CHoCH micro | Primeiro fechamento além de pivô **contra** a sequência micro. Fica `CANDIDATO` a transição. | Novo BOS na direção anterior. | Reversão; transição macro. |
| E04 | MSS | `NÃO DEFINIDO` de forma estável nas fontes. Registrar como E03 mais E06, sem rótulo próprio. | — | Equivalência com CHoCH. |

## 3. Eventos de liquidez

| ID | Evento | Observação e confirmação | Invalida quando |
|---|---|---|---|
| E05 | EQH / EQL | Dois ou mais pivôs do mesmo lado a no máximo `τ` entre si; confirmado no último pivô. | Fechamento além do nível mais extremo. |
| E06 | Displacement | Corpo do candle (ou soma líquida da sequência) ≥ `m` × ATR(`a`) calculado **antes** do candle. Confirmado no fechamento. | Não se invalida; é medida. |
| E07a | Sweep por pavio | Excede a referência e o mesmo candle fecha dentro. | Fechamentos além, depois, atendendo `k`. |
| E07b | Excursão com retorno posterior | Negocia ou fecha além e volta a fechar dentro em até `h`, antes de `k` fechamentos fora. | Idem. |
| E07c | Aceitação | `k` fechamentos além: **não** é sweep. | — |
| E08 | Inducement | Opcional: pivô micro formado entre o fim do displacement e a zona candidata (E09/E10) do mesmo movimento. Fica `CANDIDATO`; só vira `CONFIRMADO` se o pivô for excedido antes de a zona ser tocada. | A zona é tocada sem exceder o pivô → `NAO_CONFIRMADO`. |

A referência do sweep é escolhida **antes** do evento. Intenção de “caçar stops” é `[NÃO VERIFICADO]`.

## 4. Zonas

| ID | Zona | Criação e limites | Invalida quando |
|---|---|---|---|
| E09 | Fair value gap | Três candles fechados. Alta: `High(C1) < Low(C3)`, zona `[High(C1), Low(C3)]`. Baixa espelhada. Largura ≥ `w`. Conhecido no fechamento de `C3`. | Fechamento além da borda oposta. |
| E10 | Order block | Último candle contrário antes do movimento que produz E02 ou E03. `CANDIDATO` até o fechamento do rompimento, que é o `confirmation_ts`. Limite primário high–low; corpo registrado à parte. | Fechamento além da borda oposta. |
| E11 | Breaker | `NÃO DEFINIDO` nas fontes conferidas. Não derivar de OB invalidado. | — |

## 5. Retorno à zona

| Código | Observação |
|---|---|
| `zone_touched` | Preço alcança a borda próxima depois de `confirmation_ts`. |
| `zone_entered` | Negocia dentro. |
| `50pct_reached` | Alcança o meio. |
| `zone_fully_traversed` | Alcança a borda oposta. |
| `close_beyond_far_edge` | Fecha além dela; a zona passa a `INVALIDADO`. |

Guardar `visit_number`, idade da zona em barras e profundidade. `mitigation` é palavra da fonte, nunca código de evento. Sem toque em `h`, a zona recebe `NAO_CONFIRMADO` para a hipótese de retorno e **permanece na amostra**.

## 6. Sequência e dependências

Nenhum evento é obrigatório para outro, exceto: E10 exige E02 ou E03; E08 exige zona candidata; os códigos do §5 exigem zona.

Exemplo: uma queda excede um EQL, o mesmo candle fecha dentro, a alta seguinte é forte, rompe um topo e deixa um vazio.

| Rótulo | Observação subjacente |
|---|---|
| E07a sweep | O1 (excursão e retorno) |
| E06 displacement, E03 CHoCH, E09 FVG, E10 OB | O2 (o movimento de alta) |

São cinco rótulos e **duas** observações. O2 não é confirmado quatro vezes.

**Contraexemplos:** pavio além de um nível sem referência escolhida antes; `k` fechamentos fora chamados de sweep; candle contrário chamado de OB sem rompimento; vazio entre sessões ou rolagem chamado de FVG; CHoCH em M5 usado para virar o regime diário.

## 7. Dados

OHLC por contrato basta para E01–E03, E05–E07a, E09 e E10. A ordem dos acontecimentos **dentro** de um candle exige dados de negócios; sem eles, registrar `INDETERMINADO`. Volume não é usado pelas fontes SMC como critério; se medido, é camada complementar. Gap de sessão, manutenção e rolagem são marcados e excluídos de E06 e E09 salvo regra pré-registrada.

## 8. Hipóteses

Todas `NÃO TESTADAS`; seguir DOC-COMMON-05. Mantidas do DOC-SMC-00: H-SMC-003 (OB com displacement e rompimento), H-SMC-004 (largura de FVG), H-SMC-005 (primeira visita), H-SMC-006 (inducement acrescenta informação).

| ID | Hipótese | Refutada se |
|---|---|---|
| H-SMC-m01 | E07a tem consequência diferente de E07b. | Distribuições indistinguíveis. |
| H-SMC-m02 | Eventos registrados sob bloqueio macro diferem dos liberados. | Sem diferença estável: o bloqueio não acrescenta nada. |
| H-SMC-m03 | Excursões em torno de **números redondos** têm consequência diferente das em torno de pivôs (E01), para a mesma regra E07. Passo do número redondo e distância pré-registrados por contrato; níveis coincidentes formam grupo à parte. | Sem diferença fora da amostra, ou efeito explicado por um dos grupos apenas por coincidência de nível. |

## 9. Fontes

| ID | Trecho | Sustenta | Nível |
|---|---|---|---|
| S1 [Titan FX](https://research.titanfx.com/technical-analysis/candlestick-chart/what-is-smart-money-concepts) | §2, §3, §4, §5 | BOS/CHoCH; OB e invalidação por fechamento; FVG; sweep | `EDUCACIONAL` |
| S2 [KCM](https://academy.kcmtrade.com/guides/smart-money-concepts) | “core smart money concepts” | Inducement; EQH/EQL | `EDUCACIONAL` |
| S6 [Traders MBA](https://traders.mba/education/smart-money-concepts-smc-trading-explained/) | “Displacement…”; “Worked sequence” | Limiar por ATR anterior (exemplo); double-counting | `EDUCACIONAL` |

Sem fonte original da escola nem estudo empírico. A regra de inducement do E08 é inteiramente da pesquisa.

## 10. Testes e checklist

| Teste | Resultado |
|---|---|
| T-MET-001 — não equivalência | `PASS DOCUMENTAL` |
| T-SCH-010 — bloqueio micro | `PASS DOCUMENTAL` (depende do DOC-SMC-01) |
| T-SCH-004 — ponte macro→micro | `NOT RUN` (PH-03.4) |
| Replay, backtest, fora da amostra, custos | `NOT RUN` |

- [x] Cada evento tem horário de confirmação e invalidação.
- [x] Dependências e observação subjacente explícitas.
- [x] Sem sinal de ordem.
- [x] Homologação do usuário (2026-12-26, DEC-AT-007), como base de pesquisa não testada.
