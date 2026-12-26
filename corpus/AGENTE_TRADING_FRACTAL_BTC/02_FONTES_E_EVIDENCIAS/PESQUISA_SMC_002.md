---
document_id: DOC-PESQ-SMC-002
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03
version: 1.0
created_at: 2026-12-26
status: READY_FOR_REVIEW
rule: DOC-GOV-PESQ-01
scope: data snooping, validação e reversão; segunda rodada, não sistemática
---

# PESQUISA SMC 002 — DATA SNOOPING E REVERSÃO

## 1. Resposta curta

- Procurar entre muitas regras produz “vencedoras” que não se confirmam: num estudo clássico, a melhor regra da amostra não se sustentou fora dela nem no futuro de S&P 500.
- Um período reservado, sozinho, não protege quando muitas variantes foram testadas.
- **Não encontrei** estudo revisado sobre os modelos de reversão do SMC. Os testes abertos são de vendedores, pequenos e sem custos.
- Fontes em português e chinês repetem o vocabulário; não achei nelas estudo acadêmico sobre SMC.

## 2. Buscas

Data: 2026-12-26. Ferramenta: busca e leitura TinyFish. Termos: Sullivan/Timmermann/White e bootstrap; Harvey/Liu/Zhu e teste múltiplo; reversão após rompimento em futuros; SMC com estudo acadêmico (português); order block, FVG e backtest (chinês).

## 3. Fontes lidas

| ID | Fonte | Nível e leitura | Sustenta | Não sustenta |
|---|---|---|---|---|
| D1 | Sullivan, Timmermann e White, *Data-Snooping, Technical Trading Rule Performance, and the Bootstrap*, J. of Finance 54, 1999. [PDF](https://repec.udesa.edu.ar/pub/Finanzas/Journals/Journal%20of%20Finance/54/5/222500.pdf) | `ESTUDO_EMPIRICO`; resumo, introdução e conclusões em parte | Reality Check corrige a escolha da melhor regra entre 7.846; em 100 anos de Dow diário houve desempenho dentro da amostra, sem confirmação fora dela nem no futuro de S&P 500. | Intradiário; SMC. |
| D2 | Hsu e Kuan, re-exame com Reality Check. [PDF](https://homepage.ntu.edu.tw/~ckuan/pdf/snoop01.pdf) | `ESTUDO_EMPIRICO`; resumo e conclusões | Regras lucrativas significativas em índices “jovens” (NASDAQ Composite, Russell 2000), não em DJIA e S&P 500. | Futuros intradiários; validade atual. |
| D3 | Harvey, Liu e Zhu, *…and the Cross-Section of Expected Returns*. [PDF](https://people.duke.edu/~charvey/Research/Published_Papers/P118_and_the_cross.PDF) | `ESTUDO_EMPIRICO`; resumo e trechos finais | Com teste múltiplo, o corte usual de t = 2 é insuficiente; os autores propõem t > 3 para novos fatores. | Um corte universal para regras de negociação: o estudo é sobre fatores de retorno de ações. |
| D4 | Bailey, Borwein, López de Prado e Zhu, *The Probability of Backtest Overfitting*. [PDF](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf) | `ESTUDO_EMPIRICO` (método); resumo e trechos | Reserva simples de amostra é pouco confiável quando se ignora o número de tentativas; propõem estimar a probabilidade de sobreajuste (CSCV). | Que um valor baixo dessa probabilidade prove vantagem. |
| D5 | Estudo MNQ (P2 da rodada 001), agora com a seção de limites. [PDF](https://arxiv.org/pdf/2605.04004) | `ESTUDO_EMPIRICO` (pré-publicação); partes | O sinal “de confluência” apresentado como controle positivo foi escolhido após 53 ou mais combinações, exposição que o autor declara não corrigível na mesma amostra. | Que confluência funcione. |
| D6 | Pullwave, [modelo sweep → CHoCH → entrada](https://pullwave.net/zh/learn/smc-sweep-choch-entry-setup-explained.html) (chinês) | `EDUCACIONAL` (vendedor); lida | Exemplo com regras explícitas em SOL/USDT 1h: 20 de 48 (41,7%) contra 33,3% de equilíbrio. O próprio texto diz que não prova vantagem. | Qualquer eficácia: sem custos, uma amostra, um mercado, parâmetros arbitrários. |
| D7 | RawEdge, [backtest de SMC](https://rawedge.io/pt/blog/smc-ict-backtesting) (português) | `EDUCACIONAL` (vendedor); parte | Muitos parâmetros tornam estratégias SMC fáceis de sobreajustar. | Os resultados próprios citados, cuja página não foi lida. |

## 4. Encontrado e não lido

- Grant, Wolf e Yu, *Intraday price reversals in the US stock index futures market*, J. of Banking & Finance, 2005: só dados bibliográficos; acesso ao texto recusado. É o estudo mais próximo de reversão em futuros e **deve ser obtido**.
- Fung, Mok e Lam, reversões intradiárias em futuros de índice, 2000; Costa (SSRN 6592020) e Howard (SSRN 6350238): acesso recusado ou página ausente.
- Marshall, Cahan e Cahan, 2008: acesso recusado.

## 5. Cobertura temática

| Frente | Situação |
|---|---|
| Reversão | Lacuna de estudo revisado sobre SMC; há literatura de reversão intradiária ainda não lida. |
| Continuação | Sem novidade sobre a rodada 001. |
| Método | D1, D3 e D4 fundamentam contagem de variantes e correção por teste múltiplo. |
| Macro, micro, intra e interconfluência | Sem novidade; continuam lacunas. |

## 6. O que isto muda

- Proposta de [validação comum v1.1](../01_METODOLOGIA_WYCKOFF_ICT_SMC_ELLIOTT/00_GRAMATICA_COMUM/DOC_COMMON_05_VALIDACAO_v1_1.md), em revisão.
- O [DOC-SMC-05](../01_METODOLOGIA_WYCKOFF_ICT_SMC_ELLIOTT/02_SMC/SMC_05_REVERSAO.md) (reversão) nasce com essas comparações.
- Nenhum documento homologado foi alterado.

## 7. Limites

Rodada curta; várias leituras parciais; sem base acadêmica paga. Não encontrar não prova que não exista.
