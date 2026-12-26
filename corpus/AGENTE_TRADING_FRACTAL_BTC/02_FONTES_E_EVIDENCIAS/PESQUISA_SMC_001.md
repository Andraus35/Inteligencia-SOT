---
document_id: DOC-PESQ-SMC-001
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03
version: 1.0
created_at: 2026-12-26
status: READY_FOR_REVIEW
rule: DOC-GOV-PESQ-01
scope: SMC — PH-03.1 a PH-03.5; primeira rodada, não sistemática
---

# PESQUISA SMC 001 — ESTADO DA ARTE, BENCHMARKS E REPOSITÓRIOS

## 1. Resposta curta

- **Não encontrei** estudo revisado por pares que teste order block, FVG, sweep, BOS ou CHoCH nos futuros do projeto.
- **Não encontrei** pesquisa sobre confluência entre escolas (Wyckoff, SMC, ICT, PO3) nem sobre combinar conceitos do próprio SMC.
- Há um teste aberto, de autor comercial e sem revisão, em câmbio semanal: order block, FVG e sweep ficaram dentro da faixa do acaso.
- Há estudos pré-registrados em futuros Nasdaq sobre outros sinais intradiários: a maioria sem vantagem confirmada depois de custos.
- Há evidência direta de dois riscos do nosso método: look-ahead entre timeframes e implementações que usam candles futuros.

## 2. Buscas

Data: 2026-12-26. Ferramentas: busca de repositórios da API do GitHub (ordenada por estrelas) e busca TinyFish (web e artigos).

| Onde | Termos |
|---|---|
| GitHub | `smart money concepts`; `order block fair value gap backtest`; `smc indicator python`; `walk forward backtesting deflated sharpe` |
| Artigos | cascatas de stops e reversão intradiária; momentum e reversão intradiários em futuros; suporte/resistência e data snooping; análise multi-timeframe; combinação de sinais técnicos |
| Web | deflated Sharpe e PBO; estudos pré-registrados com resultado nulo em futuros |

**Inclusão:** trata do evento, do método de teste ou do mercado do projeto e tinha conteúdo acessível. **Exclusão como evidência:** não lido, só título, material promocional sem método.

## 3. Fontes lidas

| ID | Fonte | Nível e leitura | Sustenta | Não sustenta |
|---|---|---|---|---|
| P1 | FibAlgo, [smart-money-concepts-backtest](https://github.com/FibAlgo/smart-money-concepts-backtest) (MIT; 0 estrelas; atualizado 2026-12-24) | `EDUCACIONAL` (autor vende/indica indicadores); README em parte; código não lido nem executado | Método de comparar cada regra com 1.000 mercados aleatórios. Em câmbio semanal (Fed/BCE), OB, sweep e FVG dentro do acaso; rompimentos de estrutura acima do acaso sobretudo antes de 1999. | Intradiário, pavios, futuros ou as nossas definições; resultado revisado. |
| P2 | [Structural Limits of OHLCV-Based Intraday Momentum Signals in MNQ Futures](https://arxiv.org/abs/2605.04004) (arXiv, pré-publicação) | `ESTUDO_EMPIRICO`; resumo | 14 famílias de sinais em 5 min, 2021–2025, walk-forward e custos: nenhuma passou os cinco critérios; 11 não cobriram o atrito. O próprio resumo cita dois “controles positivos” com vantagem. | SMC; outros instrumentos; os controles positivos, cuja construção não foi lida. |
| P3 | [Opening Range Breakout in Nasdaq-100 Futures: pre-registered tests](https://ssrn.com/abstract=7785739) (SSRN) | `ESTUDO_EMPIRICO`; resumo | Cinco hipóteses pré-registradas, holdout selado: nenhuma sustentada; a amostra de 3 anos só detectaria vantagem de ~70 ticks. | SMC; ausência de qualquer vantagem. |
| P4 | G. Febo, [Sixteen Years of Nasdaq Futures Against Chance](https://zenodo.org/records/23224048) (pré-publicação) | `ESTUDO_EMPIRICO`; resumo | Comparar com a probabilidade geométrica do acaso; erro de rotular saídas por tempo como perda total; custos tornam o caso negativo. | SMC; revisão por pares. |
| P5 | Sobreiro e outros, [Multi-Timeframe Feature Engineering for Bitcoin](https://www.mdpi.com/2571-9394/8/3/40), *Forecasting* 8(3) | `ESTUDO_EMPIRICO`; resumo e introdução em parte | Um look-ahead sutil no alinhamento do timeframe maior inflou o AUC em ~0,20; após correção, retorno líquido provavelmente desprezível. | Regras SMC; futuros datados. |
| P6 | joshyattridge, [smart-money-concepts](https://github.com/joshyattridge/smart-money-concepts) (MIT; 2.374 estrelas; atualizado 2026-04-03) | `EDUCACIONAL` (implementação); README e trechos de `smc.py`; não executado | Implementação popular de pivôs, FVG, OB e liquidez, útil como referência de variantes. | Uso em tempo real sem deslocamento: nos trechos lidos, o FVG é marcado no candle central usando o candle seguinte (`shift(-1)`) e o pivô usa candles futuros (`shift(-n)`) e remove pivôs depois. |

Achados anteriores continuam em [DOC-EVID-SMC-01](SMC_EVIDENCIAS_EXTERNAS.md) e as fontes de definição no DOC-SMC-00 §10.

## 4. Encontrado e não lido (não conta como evidência)

- Sullivan, Timmermann e White, *Data-Snooping, Technical Trading Rule Performance, and the Bootstrap*, J. of Finance, 1999 (PDF inacessível).
- Marshall, Cahan e Cahan, análise técnica intradiária nos EUA, 2008 (acesso recusado).
- Bailey e López de Prado, *The Deflated Sharpe Ratio*, 2014 (obtido; lida só a capa).
- Outros repositórios de SMC com MIT ou sem licença; kits de validação (purged CV, deflated Sharpe) como `algomaschine/algomaschine-kit` (MIT). Nenhum código executado ou copiado.
- Pré-publicações sobre confluência multi-timeframe em cripto (SSRN 7381578 e 7442857).

## 5. Cobertura temática

| Frente | Situação |
|---|---|
| Macro | Sem estudo sobre regime por swings (nosso §4). |
| Micro | Só P1 e P6 tratam dos eventos; nenhum com as nossas definições. |
| Macro–micro | P5 mostra o risco de look-ahead; sem teste da ponte. |
| Continuação | Só indiretamente (rompimentos em P1; ORB em P3). |
| Reversão | P1 (sweep); X1 e X2 sobre stops em câmbio. |
| Intraconfluência | **Lacuna.** |
| Interconfluência | **Lacuna**; prevista para PH-06 a PH-08. |
| Fontes originais do SMC | **Lacuna**; não há autoridade única identificada. |

## 6. O que isto muda

Nenhum documento homologado foi alterado. **Propostas, para decisão do usuário:**

1. **Referência de acaso com a mesma geometria** (mesmas distâncias de alvo e invalidação, mercados embaralhados) como comparação obrigatória, além da referência simples (P1, P4).
2. **Poder estatístico** no pré-registro: menor efeito detectável com a amostra (P3).
3. **Teste de look-ahead** obrigatório para qualquer implementação: nenhum evento visível antes de `confirmation_ts`, inclusive entre timeframes (P5, P6).
4. **Preenchimento de FVG não é evidência:** comparar sempre com o acaso (P1).
5. **Custos como piso** antes de qualquer outra métrica (P2, P4).
6. Ler integralmente as fontes do §4 sobre data snooping antes de revisar o DOC-COMMON-05.

As propostas 1 a 3 já foram incorporadas ao DOC-SMC-04, que ainda não é homologado.

## 7. Limites

Uma rodada curta, só em inglês, sem base acadêmica paga; várias leituras só pelo resumo; pré-publicações sem revisão. Não encontrar não prova que não exista.
