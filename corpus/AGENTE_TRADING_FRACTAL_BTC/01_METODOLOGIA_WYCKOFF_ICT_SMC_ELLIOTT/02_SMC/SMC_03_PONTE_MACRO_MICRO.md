---
document_id: DOC-SMC-03
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03.4
version: 1.0
created_at: 2026-12-26
status: APPROVED_BY_USER
approved_at: 2026-12-26
epistemic_status: RESEARCH_OPERATIONALIZATION + HYPOTHESES (NOT_TESTED)
purpose: Connect SMC macro context to micro events without creating a trade signal.
dependencies: [DOC-SMC-01 v2.0, DOC-SMC-02 v1.0, DOC-COMMON-01 v3.1, DOC-COMMON-02 v3.0, DOC-COMMON-05 v1.0]
next_step: PH-03.5 (DOC-SMC-04, READY_FOR_REVIEW).
---

# SMC 03 — PONTE MACRO → MICRO

> Diz **quando** um fato micro pode ser lido à luz do contexto e com que relação. Não é setup, sinal de ordem nem evidência de edge. Tudo aqui é `[PESQUISA]`: as fontes SMC só recomendam olhar o timeframe maior (DOC-SMC-01 §2).

## 1. Unidade: a leitura da ponte

Uma leitura é feita no fechamento de um candle micro, para um contrato e um par de timeframes (S1→H4, D1→H1, H4→M15, H1→M5):

| Campo | Conteúdo |
|---|---|
| `bridge_id`, contrato, par, `read_ts` | Identificação |
| `macro_regime`, `macro_location`, `macro_wait_state` | DOC-SMC-01 §4, §5 e §8, **do último candle macro fechado antes de `read_ts`** |
| `micro_events` | Eventos do DOC-SMC-02 com `confirmation_ts ≤ read_ts` |
| `alignment` | §3 |
| `decision` | `BLOQUEAR_MICRO`, `NAO_CLASSIFICAR` ou `PERMITIR_AVALIACAO` |
| `explanation` | Texto livre, citando os `event_id` |

O candle macro em formação nunca é usado.

## 2. Ordem de decisão

1. Dado ausente, rolagem não tratada ou pivôs insuficientes em qualquer escala → `NAO_CLASSIFICAR`.
2. Estado macro de espera (DOC-SMC-01 §8, ordens 1 a 6) → o mesmo bloqueio. A micro **não** o revoga.
3. Sem espera → `PERMITIR_AVALIACAO`, e calcula-se o alinhamento.

## 3. Alinhamento

| Valor | Condição |
|---|---|
| `ALINHADO` | O último E02 (BOS) ou E03 (CHoCH) micro confirmado aponta a mesma direção do regime macro de tendência. |
| `CONTRADITORIO` | Aponta a direção oposta. |
| `PARCIAL` | Há E02/E03 a favor seguido de sweep ou CHoCH contrário ainda não resolvido. |
| `INDETERMINADO` | Regime `FAIXA`, `TRANSICAO` ou `INDETERMINADO`, ou não há E02/E03 micro desde a última mudança de regime. |

`CONTRADITORIO` não muda o regime nem gera leitura contrária: a micro pode ser apenas oscilação interna.

## 4. Matriz por contexto

| Contexto macro | Eventos micro que vale observar | Enfraquece | Invalida a leitura | Indeterminado quando |
|---|---|---|---|---|
| Tendência, preço fora do centro | E07 contra a direção seguido de E02 a favor; E09/E10 criados por esse movimento | E03 contrário repetido | Fechamento macro aceito além da âncora oposta | Só há rótulos derivados de um mesmo movimento sem rompimento |
| Faixa, preço na borda | E07 na âncora; E03 no sentido do interior | Fechamentos repetidos além da âncora, abaixo de `k` | Aceitação fora (`k` fechamentos) | Pavio e fechamento na mesma barra sem dados de negócios |
| Faixa, centro ou intermediário | Registrar apenas | — | — | Sempre bloqueado |
| Transição | Registrar apenas | — | — | Sempre bloqueado |
| Aguardando reteste | Código de retorno (§5 do DOC-SMC-02) à zona ou ao nível rompido | Retorno profundo com fechamento contrário | `close_beyond_far_edge` | Horizonte `h` vencido sem retorno |

Os eventos são observações possíveis, não uma sequência obrigatória. E08 (inducement) é opcional.

## 5. Respostas às perguntas do dossiê

1. **Menor sequência coerente:** regime macro sem espera → um E02 ou E03 micro confirmado.
2. **Obrigatório:** só o estado macro e o horário de confirmação. Sweep, FVG, OB e inducement são contextuais.
3. **Reação local:** evento micro contrário ao regime, ou sem E02/E03.
4. **Atualizar a escala superior:** apenas um fechamento **macro** que atenda o DOC-SMC-01. Soma de eventos micro não atualiza.
5. **O que refutaria a ponte:** eventos `ALINHADO` e bloqueados com consequências indistinguíveis dos demais, fora da amostra.

## 6. Exemplos

- **Atende:** diário em tendência de alta, preço abaixo do meio do range; em H1, o pavio excede um fundo e fecha dentro, depois um fechamento rompe o topo anterior. Leitura: `PERMITIR_AVALIACAO`, `ALINHADO`; duas observações (O1 excursão, O2 alta).
- **Não atende:** mesmo H1, mas com o diário em `TRANSICAO`. Os eventos são registrados e a decisão é `BLOQUEAR_MICRO`.
- **Não atende:** o candle diário atual, ainda aberto, já passou do topo. Ele não altera o regime antes de fechar.

## 7. Hipóteses

Não testadas; seguir DOC-COMMON-05.

| ID | Hipótese | Refutada se |
|---|---|---|
| H-SMC-P01 | Consequência após leitura `ALINHADO` difere da após `CONTRADITORIO`. | Sem diferença estável. |
| H-SMC-P02 | O bloqueio macro remove mais casos sem consequência do que com consequência. | Remove os dois na mesma proporção. |
| H-SMC-P03 | O efeito difere entre os quatro pares de timeframes. | Indistinguível; os pares não se justificam separadamente. |

## 8. Limites

- Timeframes aninhados compartilham dados: macro e micro não são duas confirmações independentes.
- A ponte herda a subjetividade dos parâmetros `L`, `R`, `k`, `m`, `b` e `N`; cada combinação conta como variante.
- O texto `explanation` pode ser produzido por IA; os campos anteriores vêm de regras determinísticas, e `INDETERMINADO` é resposta válida (DEC-AT-002).

## 9. Testes

| Teste | Resultado |
|---|---|
| T-SCH-004 — ponte macro→micro | `PASS DOCUMENTAL` |
| Replay, backtest, fora da amostra, custos | `NOT RUN` |

- [x] Regra de não uso de candle aberto.
- [x] Bloqueios e indeterminação explícitos.
- [x] Sem sinal de ordem.
- [x] Homologação do usuário (2026-12-26, DEC-AT-008), como base de pesquisa não testada.
