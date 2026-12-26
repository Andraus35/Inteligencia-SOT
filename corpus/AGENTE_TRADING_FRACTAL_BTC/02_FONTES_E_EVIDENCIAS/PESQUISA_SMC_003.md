---
document_id: DOC-PESQ-SMC-003
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03.7
version: 1.0
created_at: 2026-12-26
status: READY_FOR_REVIEW
rule: DOC-GOV-PESQ-01
scope: transferibilidade entre os seis futuros; rodada curta, não sistemática
---

# PESQUISA SMC 003 — TRANSFERIBILIDADE ENTRE OS SEIS FUTUROS

## 1. Resposta curta

- **Não há base para presumir transferência.** Não encontrei estudo que teste conceitos do SMC entre estes futuros.
- Os seis diferem em calendário, vencimento, limites e passo de preço. A mesma regra em barras não observa a mesma coisa em cada um.
- **Ruptura no Bitcoin da CME:** desde 29/05/2026 os futuros de cripto negociam 24/7. Antes e depois são regimes diferentes, e o gap de fim de semana deixou de se formar.
- Mesmo em regras clássicas de tendência em commodities, dois estudos com frequências e métodos diferentes chegam a conclusões diferentes (E1 e E2).

## 2. Buscas

Data: 2026-12-26. Ferramentas: busca e leitura TinyFish e busca web. Termos (em inglês): transferibilidade de regras técnicas entre futuros; horários e manutenção CME 24/7; especificações GC, MGC, SI, SIL, ES, NQ, BTC, MBT e Brent; limites de preço e circuit breakers; séries contínuas e métodos de ajuste; rolagem no GitHub; sazonalidade intradiária; descoberta de preço entre micro e padrão; gap de fim de semana no Bitcoin.

Inclusão: página oficial de bolsa; estudo com dados e método declarados; repositório ou material de vendedor apenas para vocabulário e método. Nenhum código foi executado ou copiado.

## 3. Contratos (nível `BOLSA_REGULADOR`)

Páginas lidas em 2026-12-26. “Derivado” indica valor calculado por mim a partir do multiplicador ou tamanho, não lido como tal.

| Contrato | Unidade | Passo mínimo | Sessão (CT, salvo indicação) | Vencimento | Lido em |
|---|---|---|---|---|---|
| BTC | 5 BTC | US$ 5 = US$ 25 | 24/7; manutenção sáb. 2h–4h e seg.–sex. 16h00–16h02 | última sexta do mês, 16h Londres | [especificação](https://www.cmegroup.com/markets/cryptocurrencies/bitcoin/bitcoin.contractSpecs.html) |
| MBT | 0,10 BTC | US$ 5 = US$ 0,50 | igual ao BTC | igual ao BTC | [especificação](https://www.cmegroup.com/markets/cryptocurrencies/bitcoin/micro-bitcoin.contractSpecs.html) |
| GC | 100 oz | 0,10 = US$ 10 | dom. 17h – sex. 16h, pausa de 60 min às 16h | terceiro dia útil antes do fim do mês | [especificação](https://www.cmegroup.com/markets/metals/precious/gold/specs) |
| MGC | 10 oz | 0,10 = US$ 1 | igual ao GC | terceiro dia útil antes do fim do mês | [especificação](https://www.cmegroup.com/markets/metals/precious/e-micro-gold/specs) |
| SI | 5.000 oz | 0,005 = US$ 25 | igual ao GC | terceiro dia útil antes do fim do mês | [especificação](https://www.cmegroup.com/markets/metals/precious/silver/specs) |
| SIL | 1.000 oz (1/5 do SI) | não lido | não lido | não lido | [página do produto](https://www.cmegroup.com/markets/metals/precious/1000-oz-silver.contractSpecs.html) |
| ES / MES | US$ 50 / US$ 5 por ponto | 0,25 (ES: US$ 12,50, derivado; MES: US$ 1,25) | dom. 17h – sex. 16h; o FAQ cita ainda parada 16h15–16h30 ET (ver abaixo) | trimestral, terceira sexta; rolagem na segunda anterior | [FAQ micro](https://cmegroup.com/articles/faqs/micro-e-mini-equity-index-futures-frequently-asked-questions.html), [datas de rolagem](https://www.cmegroup.com/trading/equity-index/rolldates.html) |
| NQ / MNQ | US$ 20 / US$ 2 por ponto | 0,25 (NQ: US$ 5, derivado; MNQ: US$ 0,50) | igual ao ES | igual ao ES | os mesmos |
| Brent B (ICE) | 1.000 barris | US$ 0,01 (US$ 10, derivado) | 01h00–23h00 Londres; abre dom. 23h | último dia útil do segundo mês anterior ao do contrato | [ICE](https://ice.com/products/219/Brent-Crude-Futures/specs) |

**Divergências e ressalvas:**

- O comunicado de [anúncio do 24/7](https://www.prnewswire.com/news-releases/cme-group-to-launch-247-cryptocurrency-futures-and-options-trading-on-may-29-302692346.html) fala em manutenção semanal de pelo menos duas horas; a especificação atual traz também a pausa diária de dois minutos. Vale a especificação, conferida por data.
- Negócios de fim de semana e feriado recebem a **data de negociação do dia útil seguinte** (mesmo comunicado). Isso afeta onde começam e terminam o candle diário e o semanal.
- A parada 16h15–16h30 ET vem de um FAQ com valores de 2023. **Não confirmei que continua em vigor.**

**Limites de preço** ([CME](https://cmegroup.com/education/articles-and-reports/understanding-price-limits-and-circuit-breakers), página datada de 2020; [FAQ micro](https://cmegroup.com/articles/faqs/micro-e-mini-equity-index-futures-frequently-asked-questions.html)):

- Índices: 7% para os dois lados no período noturno, com pausa dinâmica de 3,5% em uma hora; no período diurno, 7%, 13% e 20% apenas para baixo.
- Metais, energia e cripto: pausa de dois minutos se o preço andar 10% em 60 minutos.
- Brent (ICE): **não lido**.

## 4. Fontes lidas

| ID | Fonte | Nível e leitura | Sustenta | Não sustenta |
|---|---|---|---|---|
| E1 | Szakmary, Shen e Sharma, *Trend-following trading strategies in commodity futures: a re-examination*, J. of Banking & Finance, 2010. [Página](https://www.sciencedirect.com/science/article/pii/S037842660900199X) | `ESTUDO_EMPIRICO`; **só o resumo, via busca** | Médias móveis e canais mensais, 28 mercados, 48 anos: retorno líquido positivo em pelo menos 22. | Intradiário, SMC, período atual. |
| E2 | Marshall, Cahan e Cahan, *Can commodity futures be profitably traded with quantitative market timing strategies?*, J. of Banking & Finance, 2008. [Página](https://www.sciencedirect.com/science/article/pii/S0378426607004001) | `ESTUDO_EMPIRICO`; **só o resumo, via busca** | Mais de 7.000 regras em 15 commodities, com controle de data snooping: não consistentemente lucrativas. | Intradiário, SMC. |
| E3 | Andersen e Bollerslev, *Intraday periodicity and volatility persistence in financial markets*, J. of Empirical Finance, 1997. [Página](https://www.sciencedirect.com/science/article/pii/S0927539897000042) | `ESTUDO_EMPIRICO`; **só trecho, via busca** | A volatilidade intradiária tem padrão periódico forte, que encobre outras dinâmicas se não for filtrado. | O padrão de cada um dos seis contratos. |
| E4 | Fassas, *Price discovery in a new futures market: Micro E-mini index futures*, J. of Derivatives, 2021. [PDF](https://www.pm-research.com/content/iijderiv/early/2021/04/05/jod.2021.1.131.full.pdf) | `ESTUDO_EMPIRICO`; **só o resumo, via busca** | Nos três meses estudados, os micros de índice participaram bem da descoberta de preço. | Que micro e padrão tenham a mesma microestrutura, custo ou volume; metais e Bitcoin. |
| V1 | Kumocast, [440 gaps de fim de semana](https://www.kumocast.io/research/bitcoin-cme-gaps) | `EDUCACIONAL` (vendedor); lida | Método útil: comparar com nível aleatório e placebo de meio de semana. Relata que gaps abaixo de 1% não preenchem mais que o acaso, e os de 2% a 5% preenchem mais. | Eficácia; usa preço à vista da Binance, não o futuro. |
| V2 | Whitman Trading, [342 gaps](https://whitmantrading.com/terms/cme-gap/) | `EDUCACIONAL`; lida | Contagem em série contínua diária, excluindo trocas de contrato; o fim da pausa semanal em 29/05/2026. | Eficácia; sem comparação com o acaso. |
| R1 | [mindymallory/RollFutures](https://github.com/mindymallory/RollFutures) | `EDUCACIONAL`; só o README; licença e atividade não conferidas | Rolagem por volume, posições em aberto ou dias até o vencimento são implementações usuais. | Qual método é correto. |
| R2 | [openalgo, issue 916](https://github.com/marketcalls/openalgo/issues/916) | `EDUCACIONAL`; lida em parte | Série contínua depende de escolhas de rolagem e ajuste; o mantenedor a trata como opinião de pesquisa, não fato de mercado. | Evidência quantitativa. |

Sobre ajuste de séries, a busca trouxe só material de praticantes: o ajuste por diferença preserva distâncias em preço, mas desloca níveis e distorce percentuais antigos; o ajuste por razão preserva retornos percentuais. **Não encontrei** estudo que meça o efeito sobre regras deste tipo.

Da rodada 002: Sullivan, Timmermann e White (desempenho no Dow não confirmado no futuro de S&P 500) e Hsu e Kuan (resultados diferentes entre índices jovens e maduros) também contrariam a transferência automática.

## 5. Encontrado e não lido

- Lee, *What recedes and what remains when markets go 24/7: evidence from Bitcoin and Ether futures*, SSRN 7546659, 2026: acesso recusado. É o estudo mais direto sobre a ruptura e **deve ser obtido**.
- Grant, Wolf e Yu (2005) continua não lido.
- Datas de primeiro aviso de entrega (metais), limites do Brent, especificação do SIL e páginas próprias de ES e NQ.
- Fontes de dados históricos: ficam para depois da PH-03.9, como decidido.

## 6. Cobertura temática

| Frente | Situação |
|---|---|
| Alinhamento macro | Calendário e rolagem mudam onde começam semana e dia; sem estudo sobre SMC. |
| Alinhamento micro | Sazonalidade intradiária, passo de preço e pausas diferem por contrato. |
| Relação macro–micro | Lacuna. |
| Reversão | Gap de fim de semana do Bitcoin: só fontes de vendedor, e o mecanismo acabou em 2026. |
| Continuação | E1 e E2 (tendência em commodities), fora do SMC e do intradiário. |
| Intraconfluência | Lacuna. |
| Interconfluência | Lacuna. |

## 7. Propostas para o documento da PH-03.7

Propostas de pesquisa, não regras vigentes.

1. Transferência é **hipótese por instrumento**, testada em separado; nada é herdado de um contrato para outro, nem do padrão para o micro.
2. **Ficha por instrumento** com sessão, manutenção, limites, passo, unidade, regra de rolagem, construção da série e data de conferência.
3. Parâmetros em **unidades relativas** (múltiplos de ATR ou de passos), com o horário do dia normalizado.
4. Regras sobre **níveis de preço** (números redondos, máxima da semana anterior) usam preços do contrato não ajustado; regras de distância ou percentual declaram o método de ajuste.
5. Eventos junto de rolagem, vencimento, pausa de limite ou manutenção são marcados e analisados à parte.
6. No Bitcoin, **antes e depois de 29/05/2026** são amostras separadas até teste em contrário; a definição de dia e semana precisa ser declarada.
7. Cada combinação de instrumento e variante conta como tentativa no teste múltiplo.

## 8. Limites

Rodada curta; os quatro estudos foram conhecidos apenas por resumo ou trecho; sem base acadêmica paga. Especificações mudam: conferir de novo antes de qualquer teste. Não encontrar não prova que não exista. Esta pesquisa não valida edge nem autoriza execução.

## 9. Complemento de 2026-12-26 (na escrita do DOC-SMC-06)

Páginas lidas depois do registro acima (nível `BOLSA_REGULADOR`):

- [SIL](https://www.cmegroup.com/markets/metals/precious/1000-oz-silver/specs): 1.000 oz; passo 0,005 = US$ 5; dom. 17h – sex. 16h CT com pausa diária às 16h; contratos de três meses seguidos e de janeiro, março, maio, julho, setembro e dezembro em 12 meses; encerra no terceiro dia útil antes do fim do mês; entrega física.
- [ES](https://www.cmegroup.com/markets/equities/sp/e-mini-sandp500/specs): passo 0,25 = US$ 12,50; manutenção diária 16h–17h CT; encerra 9h30 ET da terceira sexta. A página atual **não lista** a parada 16h15–16h30 ET do FAQ citado no §3.

Continuam não lidos: a página própria do NQ (não carregou), o primeiro aviso de entrega dos metais e os limites do Brent.
