---
document_id: DOC-EVID-SMC-01
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03
version: 1.0
created_at: 2026-12-26
status: READY_FOR_REVIEW
epistemic_status: EXTERNAL_EVIDENCE_REVIEW (não exaustiva)
dependencies: [DOC-COMMON-01 v3.1, DOC-SMC-00 v1.1, DOC-SMC-01 v2.0, DOC-SMC-02 v1.0]
next_step: Revisão do usuário.
---

# EVIDÊNCIA EXTERNA PARA CONCEITOS SMC

## 1. Conclusão

Há estudos sobre **mecanismos** que o vocabulário SMC menciona (agrupamento de stops, uso de stop orders, impacto do fluxo de ordens). Nesta busca **não encontrei estudo que teste order block, fair value gap, sweep, BOS ou CHoCH como definidos aqui, nos futuros do projeto**, nem fonte original que normatize o SMC. Isso não prova que não exista: a busca foi curta e não sistemática.

Nenhuma regra do projeto muda por causa deste documento.

## 2. Fontes lidas

| ID | Fonte | Nível | O que foi lido | O que sustenta | O que não sustenta |
|---|---|---|---|---|---|
| X1 | C. L. Osler, *Currency Orders and Exchange-Rate Dynamics*, FRBNY Staff Report 125, 2001. [PDF](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr125.pdf) | `ESTUDO_EMPIRICO` | Resumo e introdução | Em um grande banco de câmbio, stop-loss e take-profit se agrupam em **números redondos**, com padrões diferentes, o que ajuda a explicar reversão e aceleração nesses níveis. | Agrupamento em máximas/mínimas de swing; futuros; SMC. |
| X2 | C. L. Osler, *Stop-Loss Orders and Price Cascades in Currency Markets*, SR 150, 2002 (S4 do DOC-SMC-00) | `ESTUDO_EMPIRICO` | Resumo, p. 3 e 5 | Movimentos mais rápidos perto de agrupamentos de stops (FX, 1996–1998). | Causalidade provada; transferência para CME/ICE. |
| X3 | CFTC, *Stop Orders in Select Futures Markets*. [Página](https://www.cftc.gov/node/248396) | `ESTUDO_EMPIRICO` (equipe de regulador) | **Somente o resumo**; o PDF recusou o acesso (403) | Em E-mini S&P 500, Treasury 10 anos e WTI: stops são executados mais em dias voláteis; o slippage pode ser significativo, limitado pelas proteções da bolsa. | Onde os stops se concentram; BTC, ouro, prata ou Brent; qualquer padrão de preço. |
| X4 | Cont, Kukanov e Stoikov, *The Price Impact of Order Book Events*, J. of Financial Econometrics 12(1), 2014. [arXiv](https://arxiv.org/abs/1011.6402) | `ESTUDO_EMPIRICO` | Somente o resumo | Em 50 ações dos EUA, variações curtas de preço se relacionam com o desequilíbrio do fluxo de ordens e com a profundidade; a relação com volume é mais ruidosa. | Futuros; leitura de intenção; que OHLC substitua o book. |
| X5 | Park e Irwin, *What Do We Know About the Profitability of Technical Analysis?*, J. of Economic Surveys 21(4), 2007. [Resumo](https://experts.illinois.edu/en/publications/what-do-we-know-about-the-profitability-of-technical-analysis) | `ESTUDO_EMPIRICO` (revisão) | Somente o resumo | Entre 95 estudos modernos, 56 positivos, 20 negativos e 19 mistos; a maioria com problemas de data snooping, seleção ex post, risco e custos. | SMC; resultados atuais (os lucros são descritos até o início dos anos 1990). |

## 3. Encontrado e não lido

- A. Kondapally, *Quantifying Fair Value Gaps*, SSRN 6032676 (2025): o site recusou o acesso automatizado. É trabalho não verificado e **não** conta como evidência.

## 4. Implicações para a pesquisa (inferência minha)

- **Números redondos** são um nível candidato com apoio empírico em FX, diferente de swing. Registrado como hipótese `H-SMC-m03` no DOC-SMC-02 §8, comparada a pivôs; não testada.
- O denominador e a contagem de variantes do DOC-COMMON-05 são necessários: X5 aponta data snooping como problema recorrente.
- Perguntas sobre fluxo e profundidade exigem dados de book; OHLC não responde.

## 5. Lacunas

Estudos sobre BTC/MBT, NQ, ES, GC, SI e Brent; teste das zonas (OB, FVG); leitura integral de X3, X4 e X5.
