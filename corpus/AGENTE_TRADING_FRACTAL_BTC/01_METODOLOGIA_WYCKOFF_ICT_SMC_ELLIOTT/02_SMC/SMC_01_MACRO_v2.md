---
document_id: DOC-SMC-01
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03.2
version: 2.0
created_at: 2026-12-25
status: APPROVED_BY_USER
approved_at: 2026-12-25
epistemic_status: SOURCE_VARIANTS + RESEARCH_OPERATIONALIZATION + HYPOTHESES (NOT_TESTED)
purpose: SMC macro context, ranges and waiting states for listed futures.
dependencies: [DOC-SMC-00 v1.1, DOC-COMMON-01 v3.1, DOC-COMMON-02 v3.0, DOC-COMMON-03 v3.0, DOC-COMMON-05 v1.0]
not_consulted_by_design: [SOT/Bot repositories, DOC-SMC-01 v1.0 em quarentena, PH-04 ICT]
next_step: PH-03.3 (DOC-SMC-02, READY_FOR_REVIEW).
---

# SMC 01 — CONTEXTO MACRO, FAIXAS E ESTADOS DE ESPERA

> Escrito sem leitura nem reaproveitamento do `DOC-SMC-01 v1.0` em quarentena. Não é setup, sinal de ordem nem evidência de edge. Vocabulário e conceitos: [DOC-SMC-00](SMC_00_MODELO_OPERACIONAL_E_TERMINOLOGIA.md).

## 1. Pergunta e conclusão

**Pergunta:** que contexto o SMC permite descrever no timeframe superior (direção, faixa, transição ou indeterminação), onde o preço está e quando é preciso esperar?

**Conclusão:** as fontes consultadas oferecem estrutura por swings (BOS/CHoCH), níveis de liquidez inferida e a divisão premium/discount. **Não** oferecem critério de faixa, taxonomia de lateralizações, critério de aceitação nem estados de espera. Essas partes são operacionalização desta pesquisa, marcada como `[PESQUISA]`, e não regra do SMC.

## 2. O que vem das fontes e o que é da pesquisa

| Elemento | Origem | Trecho | Limite |
|---|---|---|---|
| Tendência por máximas e mínimas ascendentes/descendentes; BOS a favor, CHoCH primeiro contra | `[FONTE]` S1, S2 | S1 §2; S2 “core smart money concepts” | Wick × fechamento varia (S1 §2). |
| CHoCH é só o primeiro sinal; BOS na nova direção esclarece | `[FONTE]` S1 | S1 §2 | Não confirma reversão. |
| Estrutura interna × swing | `[FONTE]` S3 | “How to Trade…” | Sem parâmetros publicados. |
| Direção definida no timeframe superior; em conflito ele prevalece | `[FONTE]` S1, S2 | S1 §6; S2 “fit together” e “common SMC mistakes” | Variante educacional; aqui é hipótese (H-SMC-M01), não regra de resolução. |
| Liquidez acima de máximas e abaixo de mínimas; EQH/EQL | `[FONTE]` S1, S2 | S1 §5; S2 “core smart money concepts” | Inferida; ordens não são observadas. |
| Premium acima de 50%, discount abaixo | `[FONTE]` S2 | “premium and discount zones” | Depende das âncoras. |
| Faixa, centro, borda, aceitação, reentrada, lateralizações, esperas | `[PESQUISA]` + DOC-COMMON-01 | — | Não atribuir ao SMC. |

Todas as fontes SMC são de nível `EDUCACIONAL`; nenhuma sustenta eficácia.

## 3. Unidade macro e dados

- **Pares a testar** (DEC-AT-002): S1 (semanal)→H4, D1→H1, H4→M15, H1→M5. “Macro” é o primeiro timeframe do par.
- Somente candles fechados. Um pivô só existe depois das `R` barras de confirmação; o horário em que ficou conhecido é registrado.
- Contrato e venue identificados; rolagem, sessão e timezone conforme DOC-COMMON-05. Cheio e micro não se somam.

**Parâmetros pré-registrados por experimento, sem valor padrão:** `L/R` do pivô; critério de rompimento (primário: fechamento além; wick registrado à parte); `N` pivôs internos para reconhecer faixa; largura `b` da banda de borda e de centro, como fração da faixa; `k` fechamentos para aceitação; tolerância de EQH/EQL.

## 4. Regime macro `[PESQUISA]`

Avaliado a cada candle macro fechado, **nesta ordem**; vale a primeira condição atendida.

| Ordem | Regime | Condição |
|---:|---|---|
| 1 | `INDETERMINADO` | Dados ausentes ou inconsistentes, ou menos de dois pivôs de máxima e dois de mínima confirmados. |
| 2 | `FAIXA` | Há par de âncoras fixado (§5), pelo menos `N` pivôs confirmados depois dele, contidos entre as âncoras, e nenhum fechamento fora. |
| 3 | `TRANSICAO` | O último rompimento por fechamento é contrário à sequência anterior (CHoCH) e ainda não houve BOS na nova direção. |
| 4 | `TENDENCIA_ALTA` / `TENDENCIA_BAIXA` | Sequência HH+HL, ou LH+LL, sem CHoCH posterior. |
| 5 | `INDETERMINADO` | Nenhuma das anteriores (por exemplo, HH com LL). |

**Saídas de `TRANSICAO`:** pivô confirmado e fechamento além dele na nova direção → tendência nova; fechamento além do extremo da tendência anterior → tendência anterior retomada; `N` pivôs contidos → `FAIXA`.

Estrutura interna nunca altera o regime macro; é registrada à parte e pode coexistir em sentido contrário.

## 5. Faixa de referência, localização e liquidez

**Âncoras:** `range_high_id` e `range_low_id`, pivôs swing confirmados, com horário de seleção. O primeiro par é a primeira máxima e a primeira mínima swing confirmadas. O par fica **fixo**: pivôs contidos não o redefinem. Ele só é substituído depois de um fechamento aceito fora (§7), pelo par formado pelo pivô novo confirmado e pelo último pivô oposto anterior a ele. Sem âncoras reproduzíveis, localização e premium/discount são `INDETERMINADO`.

| Localização `[PESQUISA]` | Condição (posição `p` = (preço − mínima) / (máxima − mínima)) |
|---|---|
| `FORA_DA_FAIXA` | `p < 0` ou `p > 1` |
| `BORDA_INFERIOR` | `0 ≤ p ≤ b` |
| `BORDA_SUPERIOR` | `1 − b ≤ p ≤ 1` |
| `CENTRO` | `0,5 − b/2 ≤ p ≤ 0,5 + b/2` |
| intermediária | demais valores; registrar premium (`p > 0,5`) ou discount (`p < 0,5`) |

Exigir `b < 1/3`, para que as bandas não se sobreponham.

**Liquidez:** `externa` = além das âncoras; `interna` = pivôs e EQH/EQL dentro da faixa. Ambas são **pools inferidos**, com origem identificada. Não representam ordens observadas nem alvo garantido.

## 6. Lateralizações

| Subtipo (DOC-COMMON-01 §3A) | O SMC define? | Tratamento nesta pesquisa |
|---|---|---|
| Range horizontal, range bounce, rotação no equilíbrio | `NÃO DEFINIDO` | Descrever pela observação; regime `FAIXA` quando atender §4. Um único toque não é range bounce. |
| Compressão/coil, triângulo | `NÃO DEFINIDO` | Registrar amplitude decrescente; `AGUARDAR_RESOLUCAO`. |
| Canal inclinado | `NÃO DEFINIDO` | A sequência de pivôs pode classificar como tendência; registrar a inclinação e a sobreposição. |
| Consolidação pós-impulso | `NÃO DEFINIDO` | Estrutura interna; não altera o regime macro. |
| Broadening | `NÃO DEFINIDO` | Limites instáveis; `SEM_LEITURA_OPERACIONAL`. |
| Ranges aninhados | Interna × swing (S3) | Registrar hierarquia; não somar como confirmações. |
| Chop | `NÃO DEFINIDO` | `INDETERMINADO` se não houver pivôs reproduzíveis. |
| Rompimento e reentrada | Sweep (S1 §5), só como rótulo do evento | Ver §7; não é reversão automática. |

Faixa não significa acumulação nem distribuição: esses são rótulos de Wyckoff, com critérios próprios.

## 7. Rompimento, aceitação e rejeição `[PESQUISA]`

| Observação além de uma âncora | Estado |
|---|---|
| Só pavio; fechamento dentro | Rejeição observada; registrar como `sweep` candidato, sem atualizar o regime. |
| Fechamento fora, ainda sem `k` fechamentos | `EM_FORMACAO`; `AGUARDAR_RESOLUCAO`. |
| `k` fechamentos consecutivos fora | Aceitação `CONFIRMADO`; atualizar regime e âncoras quando houver novo pivô. |
| Fechamento fora seguido de fechamento dentro antes de `k` | `NAO_CONFIRMADO`; reentrada. |

O mesmo movimento rotulado como sweep, rompimento falho e CHoCH interno tem um único `underlying_observation_id`.

## 8. Estados de espera e bloqueio da micro

Vale a primeira linha aplicável.

| Ordem | Situação | Estado macro | Micro | Sai da espera quando |
|---:|---|---|---|---|
| 1 | Dados ou pivôs insuficientes; limites instáveis | `SEM_LEITURA_OPERACIONAL` | `NAO_CLASSIFICAR` | Regime deixa de ser `INDETERMINADO`. |
| 2 | `TRANSICAO` | `AGUARDAR_MACRO` | `BLOQUEAR_MICRO` | Uma das saídas do §4. |
| 3 | Fechamento fora ainda sem aceitação; compressão | `AGUARDAR_RESOLUCAO` | `BLOQUEAR_MICRO` | Aceitação ou reentrada (§7). |
| 4 | `FAIXA`, preço no centro ou em posição intermediária | `AGUARDAR_LOCALIZACAO` | `BLOQUEAR_MICRO` | Preço alcança uma borda. |
| 5 | Preço na borda, sem fechamento que mostre rejeição ou rompimento | `AGUARDAR_BORDA` | `BLOQUEAR_MICRO` | Fechamento conforme §7. |
| 6 | Tendência após aceitação, quando a hipótese exigir reteste | `AGUARDAR_RETESTE` | `BLOQUEAR_MICRO` | Reteste observado ou hipótese expirada no horizonte pré-registrado. |

Se nada se aplica, a micro pode ser **avaliada** (`PERMITIR_AVALIACAO`). Isso não é permissão de entrada.

## 9. Contribuição para continuação e reversão

| | Contexto macro que mantém a hipótese aberta | Enfraquece | Invalida |
|---|---|---|---|
| Continuação (alta; baixa espelhada) | `TENDENCIA_ALTA`, preço em discount ou na borda inferior, âncora inferior intacta | CHoCH interno repetido; preço aceito no centro sem progresso | Fechamento aceito abaixo da âncora inferior |
| Reversão | Borda externa alcançada e CHoCH macro por fechamento | Reentrada na direção anterior | Novo BOS na direção anterior |

A simetria entre alta e baixa é operacional, não demonstrada: testar separadamente. Sequências micro pertencem à PH-03.3 e a ponte macro→micro à PH-03.4.

## 10. Hipóteses falsificáveis

Nenhuma testada. Seguir DOC-COMMON-05.

| ID | Hipótese | Comparação | Refutada se |
|---|---|---|---|
| H-SMC-M01 | Eventos micro alinhados ao regime macro têm consequência diferente dos contrários. | Alinhados × contrários, por par de timeframes. | Sem diferença estável fora da amostra. |
| H-SMC-M02 | Eventos iniciados na borda diferem dos iniciados no centro. | Borda × centro. | Distribuições indistinguíveis após custos. |
| H-SMC-M03 | Exigir `k` fechamentos reduz reentradas sem eliminar o efeito. | Valores de `k` pré-registrados. | Sem redução, ou efeito desaparece. |
| H-SMC-M04 | O regime por swings difere de um filtro simples de rompimento de máxima/mínima de `n` barras. | Regime SMC × referência simples. | A referência simples explica o mesmo resultado. |

## 11. Contraexemplos e limites

- HH com LL: faixa em expansão, não tendência; `INDETERMINADO`.
- Pavio longo além da máxima semanal e fechamento dentro: não é BOS.
- CHoCH em H1 dentro de tendência diária: estrutura interna, não transição macro.
- Pivô desenhado no passado antes das `R` barras: look-ahead.
- Salto entre contratos na rolagem criando rompimento: artefato de dado; `INDETERMINADO`.
- Preço no meio da faixa com FVG visível: continua bloqueado pela localização.
- A regra `N`/`k`/`b` é escolha da pesquisa; variantes mudam o regime e entram na contagem de variantes.

## 12. Para a confluência interescolas

O SMC contribui com direção por swings, âncoras e localização relativa. A faixa e os swings podem ser a **mesma observação** que um trading range de Wyckoff: não contam duas vezes. Fases de acumulação/distribuição e a leitura de volume não vêm do SMC.

## 13. Fontes

| ID | Fonte | Nível |
|---|---|---|
| S1 | [Titan FX Research](https://research.titanfx.com/technical-analysis/candlestick-chart/what-is-smart-money-concepts), §2, §5, §6 | `EDUCACIONAL` |
| S2 | [KCM Trade Academy](https://academy.kcmtrade.com/guides/smart-money-concepts), seções citadas no §2 | `EDUCACIONAL` |
| S3 | [LuxAlgo](https://www.luxalgo.com/library/indicator/smart-money-concepts-smc/), “How to Trade…” | `EDUCACIONAL` |

Trechos conferidos em 2026-12-25. Não há fonte `ORIGINAL_DA_ESCOLA` nem estudo empírico sobre estas regras.

## 14. Testes e checklist

| Teste | Resultado |
|---|---|
| T-SCH-010 — lateralizações, espera e bloqueio (parte macro) | `PASS DOCUMENTAL` |
| T-SCH-004 — ponte macro→micro | `NOT RUN` (PH-03.4) |
| Replay, backtest, fora da amostra, custos | `NOT RUN` |

- [x] Fonte separada da operacionalização de pesquisa.
- [x] Estados de espera e bloqueios explícitos, com condição de saída.
- [x] Sem equivalência com Wyckoff, ICT ou PO3.
- [x] Homologação do usuário (2026-12-25), como base de pesquisa; regras `[PESQUISA]` continuam não testadas.
