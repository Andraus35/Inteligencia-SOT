---
document_id: DOC-PESQ-SMC-004
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03.8
version: 1.1
created_at: 2026-12-26
status: READY_FOR_REVIEW
rule: DOC-GOV-PESQ-01
scope: limitações e evidências do SMC; rodada curta, não sistemática
---

# PESQUISA SMC 004 — LIMITAÇÕES E EVIDÊNCIAS

**Pergunta:** o que a evidência registrada e uma busca curta sustentam, e não sustentam, sobre os conceitos SMC usados na PH-03?

**Inclusão:** trata de um conceito SMC, do método de teste ou do mercado do projeto e teve ao menos resumo ou trecho acessível. **Exclusão como evidência:** não lido, só título, material promocional sem método. Vendedor entra como `EDUCACIONAL` e não sustenta eficácia.

## 1. Resposta curta

- **Correção:** as rodadas 001 a 003 não encontraram teste **revisado por pares**, mas já registravam dois testes abertos de autores comerciais: P1 (order block, sweep e FVG dentro do acaso em câmbio semanal; rompimentos de estrutura acima, sobretudo antes de 1999) e D6 (sweep seguido de CHoCH, amostra mínima, sem custos). Somam-se agora dois pré-estudos de 2026 (F1 e F2) e um teste de vendedor em quatro futuros do projeto (F3). **Nenhum é revisado por pares.**
- Nenhum demonstra vantagem de um conceito como ensinado.
- F2 relata o sentido **contrário** ao ensinado para sweep e para FVG após CHoCH, em câmbio; o próprio autor relata que tudo falha no teste mais rigoroso.
- Na literatura geral de análise técnica, há resultados positivos antigos, mas com problemas de método recorrentes (F4, F5).

## 2. Buscas

2026-12-26; busca e leitura TinyFish. Termos (em inglês): Park e Irwin; Bajgrowicz e Scaillet; smart money concepts, order block e fair value gap em estudos; Grant, Wolf e Yu; reconhecimento de padrões (Lo, Mamaysky e Wang). O SSRN recusa leitura automática e não foi contornado: F1 é conhecido por trecho de busca; o resumo de F2 foi lido no registro público do DOI (Crossref). Nenhum código foi executado.

## 3. Fontes

| ID | Fonte | Nível e leitura | Sustenta | Não sustenta |
|---|---|---|---|---|
| P1 | FibAlgo, [smart-money-concepts-backtest](https://github.com/FibAlgo/smart-money-concepts-backtest) (rodada 001) | `EDUCACIONAL` (vendedor); README em parte, na rodada 001; não conferido de novo | Comparação com mercados aleatórios: em câmbio semanal, OB, sweep e FVG dentro do acaso; rompimentos acima, sobretudo antes de 1999. | Intradiário, futuros, as nossas definições; resultado revisado. |
| D6 | Pullwave, [sweep → CHoCH](https://pullwave.net/zh/learn/smc-sweep-choch-entry-setup-explained.html) (rodada 002) | `EDUCACIONAL` (vendedor); lida na rodada 002; não conferida de novo | Exemplo em SOL/USDT 1h: 20 de 48 contra 33,3% de equilíbrio. | Eficácia: sem custos, uma amostra. |
| F1 | Tangirala, *Do Smart Money Concepts Predict Returns?*, [SSRN 7483658](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7483658), 2026 | `ESTUDO_EMPIRICO` (pré-publicação); **só trechos, via busca** | 44 detectores no S&P 500 diário, 2010–2026: nenhum significativo nos oito horizontes após correção por teste múltiplo, e nenhum significativamente pior. | Intradiário; futuros; a definição de cada detector (não lida). |
| F2 | Mahadzva, *Smart Money or Costly Folklore?*, [DOI 10.2139/ssrn.7430998](https://doi.org/10.2139/ssrn.7430998), 2026 ([registro lido](https://api.crossref.org/works/10.2139/ssrn.7430998)) | `ESTUDO_EMPIRICO` (pré-publicação independente); **resumo** | Seis regras em quatro pares de câmbio, intradiário: sem evidência de que funcionem como ensinadas; em 65 de 66 escolhas, o sweep favorece continuação; CHoCH+FVG só passa invertido (EURUSD H1, p = 0,019; AUDUSD H1, p = 0,007). | Vantagem: os dois resultados falham no Sharpe deflacionado. |
| F3 | Barot, [Fair Value Gaps Work — Until You Try to Trade Them](https://mpmmarkets.com/research/does-the-fair-value-gap-strategy-work), MPM, 2026 | `EDUCACIONAL` (vendedor); página lida | Método útil: nível aleatório à mesma distância e saídas resolvidas em 1 minuto. Relata em ES, NQ, GC e SI reação cerca de 5 pontos acima do acaso, sem vantagem após custos, e lucro aparente criado pela ordem dentro da barra. | Eficácia ou ineficácia: fonte de vendedor, dados e código não conferidos. |
| F4 | Park e Irwin, *What do we know about the profitability of technical analysis?*, J. of Economic Surveys 21(4), 2007. [Resumo](https://experts.illinois.edu/en/publications/what-do-we-know-about-the-profitability-of-technical-analysis/) | `ESTUDO_EMPIRICO` (revisão); resumo | De 95 estudos modernos, 56 positivos, 20 negativos e 19 mistos; a maioria sofre de data snooping, seleção posterior e dificuldades de risco e custo. | Que conceitos do SMC funcionem. |
| F5 | Bajgrowicz e Scaillet, *Technical trading revisited*, J. of Financial Economics, 2012. [Página](https://www.sciencedirect.com/science/article/pii/S0304405X1200116X) | `ESTUDO_EMPIRICO`; **só trecho, via busca** | No Dow diário (1897–2011), não seria possível escolher antes as regras que viriam a ser as melhores. | Futuros intradiários. |
| F6 | Grant, Wolf e Yu, *Intraday price reversals in the US stock index futures market*, J. of Banking & Finance, 2005. [Página](https://www.sciencedirect.com/science/article/pii/S0378426604000949) | `ESTUDO_EMPIRICO`; **só trecho, via busca** | Reversões intradiárias significativas após grandes variações na abertura, 1987–2002. | Gatilhos do SMC; resultado líquido de custos (não lido); período atual. |
| F7 | Lo, Mamaysky e Wang, *Foundations of Technical Analysis*, 2000. [NBER w7613](https://www.nber.org/papers/w7613) | `ESTUDO_EMPIRICO`; resumo | A leitura visual de padrões é subjetiva; com detecção automática em ações dos EUA, alguns padrões trazem informação incremental. | Lucro; conceitos do SMC. |

## 4. Encontrado e não lido

Corpo de F1, F2, F5 e F6; Lee (SSRN 7546659, mudança para 24/7); teste diário do StatOasis citado por um vendedor.

## 5. Cobertura temática

| Frente | Situação |
|---|---|
| Macro | Sem teste do regime por swings. |
| Micro | P1 e F1 a F3 testam eventos isolados; nenhum com as nossas definições. |
| Relação macro–micro | Lacuna. |
| Reversão | F2 contraria a reversão ensinada em sweep, em câmbio; F6 trata de outro gatilho. |
| Continuação | F2 sugere continuação após sweep; não demonstrada como vantagem. |
| Intraconfluência | CHoCH+FVG (F2) e sweep→CHoCH (D6). |
| Interconfluência | Lacuna. |

## 6. O que isto muda

- O [DOC-SMC-07](../01_METODOLOGIA_WYCKOFF_ICT_SMC_ELLIOTT/02_SMC/SMC_07_LIMITACOES_E_EVIDENCIAS.md) incorpora P1, D6 e F1 a F7.
- A frase “não há estudo” nos documentos DOC-SMC-04 a 06 e nas rodadas 001 a 003 passa a ser lida como **“não há estudo revisado por pares”**. Os documentos homologados não foram alterados.

## 7. Limites

Rodada curta; quase tudo por resumo ou trecho; sem base acadêmica paga. Não encontrar não prova que não exista.
