---
document_id: DOC-PESQ-ESC-001
project: AGENTE_TRADING_FRACTAL_BTC
version: 1.0
created_at: 2026-12-26
status: READY_FOR_REVIEW
rule: DOC-GOV-PESQ-01
decision: DEC-AT-013
scope: Wyckoff, ICT e Power of Three antes das PH-04 e PH-05; rodada curta, não sistemática
---

# PESQUISA ESCOLAS 001 — WYCKOFF, ICT E POWER OF THREE

**Pergunta:** há teste aberto dos conceitos de Wyckoff, ICT e PO3/AMD, e o que ele muda para os dossiês?

**Inclusão:** trata de uma das três escolas e teve resumo ou página acessível. **Exclusão como evidência:** só título ou trecho de busca; material promocional sem método. Vendedor entra como `EDUCACIONAL` e não sustenta eficácia.

## 1. Resposta curta

- **Não encontrei** estudo revisado por pares que teste a rentabilidade de Wyckoff, ICT ou PO3.
- **PO3/AMD:** há um pré-estudo em NQ (E1): não achou informação direcional além do regime de tendência diária, e o alvo costuma ser atingido antes da janela de entrada ensinada.
- **ICT:** dois testes de vendedores (E2, E3) e o pré-estudo F2 da rodada SMC 004 não mostram vantagem das regras mecânicas.
- **Wyckoff:** só achei trabalhos sobre **reconhecer ou gerar** os padrões (E4, E5), não sobre lucro. Isso não valida nem refuta o método.

## 2. Buscas

2026-12-26. Ferramentas: busca e leitura TinyFish; busca de repositórios da API do GitHub. Termos: `Wyckoff method empirical test accumulation distribution profitability study`; `ICT Inner Circle Trader concepts kill zone silver bullet judas swing backtest results statistical test 2026`; `"power of three" accumulation manipulation distribution AMD candle backtest study futures`; termos de abertura intradiária e liquidez de Londres em artigos (sem resultado útil); `github Wyckoff phase detection spring upthrust`; GitHub: `wyckoff`, `ict concepts`.

## 3. Fontes

| ID | Fonte | Nível e leitura | Sustenta | Não sustenta |
|---|---|---|---|---|
| E1 | V. Taylor, *Evaluating the Predictive Validity of ICT's AMD Model on CME E-Mini NASDAQ-100 Futures*, [arXiv 2610.35887](https://arxiv.org/abs/2610.35887), 2026 | `ESTUDO_EMPIRICO` (pré-publicação); **só o resumo** | NQ, 15 min, jan/2022 a jul/2026, 484 dias com sinal: a favor da tendência acerta 62–71%, contra 25–30%; o autor não observa informação direcional além do regime; 57% dos sinais atingem o alvo antes das 9h40 de Nova York. | Lucro líquido; outras regras de AMD; outros contratos. Como o regime diário foi definido **não foi lido**: risco de look-ahead não conferido. |
| E2 | Upright Trades, [Does ICT Work?](https://uprighttrades.com/does-ict-work/) | `EDUCACIONAL` (vendedor); página lida | 2010–2019, ouro, três pares de câmbio, S&P 500 e Nasdaq 100: FVG, sweep e silver bullet sem resultado antes de custos e negativos depois; kill zones indistinguíveis das outras horas. | Contratos futuros (instrumento não declarado); anos após 2019; leitura discricionária. |
| E3 | 1nTest, [ICT concepts backtest](https://1ntest.com/en/research/ict-concepts-backtest), atualizado em 22/12/2026 | `EDUCACIONAL` (vendedor de backtest); página lida | Ouro, Nasdaq e EURUSD, dez/2021 a nov/2026, 6.322 operações: nenhuma combinação com lucro acima da margem de erro; judas swing +0,01 R ± 0,26. | Vantagem ou ausência dela: uma corretora, um conjunto de regras, alvo 2R. |
| E4 | [Long Short-Term Memory Pattern Recognition in Currency Trading](https://arxiv.org/abs/2403.18839), 2024 | `ESTUDO_EMPIRICO` (pré-publicação); **só o resumo** | Redes neurais detectam o padrão de acumulação em dados de treino construídos a partir de pontos de swing. | Que o padrão preveja preço. |
| E5 | [Emergence of Wyckoff Patterns through Agent-Based Modelling](https://www.researchsquare.com/article/rs-11706698/v1), 2026 | pré-publicação; **só título e trecho** (não conta como evidência) | — | — |
| F2 | Mahadzva, [DOI 10.2139/ssrn.7430998](https://doi.org/10.2139/ssrn.7430998) (rodada SMC 004) | `ESTUDO_EMPIRICO` (pré-publicação); resumo | Em câmbio intradiário, sweep de faixa asiática favorece continuação, não a reversão ensinada. | Vantagem: falha no Sharpe deflacionado. |

### Repositórios (só metadados, 2026-12-26; nenhum lido nem executado)

| Repositório | Estrelas | Licença | Último push |
|---|---:|---|---|
| YoungCan-Wang/WyckoffTradingAgent | 804 | AGPL-3.0 | 2026-12-26 |
| srlcarlg/srl-ctrader-indicators | 100 | Apache-2.0 | 2026-12-13 |
| srlcarlg/srl-python-indicators | 70 | Apache-2.0 | 2026-01-01 |

Popularidade não é evidência. Antes de usar qualquer um: ler a lógica e verificar look-ahead e repaint.

## 4. Encontrado e não lido

Corpo de E1, E4 e E5; SSRN 5529501 (Wyckoff, exploratório); testes do perpmath.com e do backtrex.com; estudo 446 do repositório Open-Alpha-Lab (regra mecânica de Wyckoff); LSE/tese sobre regras técnicas (Loughborough, 2005).

## 5. Cobertura temática

| Frente | Wyckoff | ICT | PO3/AMD |
|---|---|---|---|
| Macro | lacuna | lacuna | E1 (regime diário, não lido em detalhe) |
| Micro | E4 (detecção) | E2, E3 | E1 |
| Macro–micro | lacuna | lacuna | E1 sugere que o regime domina |
| Reversão | lacuna | E2, E3, F2 sem apoio | E1: contra a tendência acerta 25–30% |
| Continuação | lacuna | F2 (após sweep) | E1: a favor acerta 62–71%, sem ganho sobre o regime |
| Intraconfluência | lacuna | E3 (sweep + FVG, order block + sweep): sem apoio | lacuna |
| Interconfluência | lacuna | lacuna | lacuna |

## 6. O que isto muda

Nenhum documento homologado foi alterado. **Propostas para os dossiês PH-04 (ICT) e PH-05 (PO3):**

1. Toda hipótese direcional compara com o **regime de tendência sozinho**, definido só com dados passados (E1).
2. Medir **quando** o alvo ocorre em relação à janela ensinada; sinal que se resolve antes da janela não é operável nela (E1).
3. Kill zone e horário são hipóteses a testar, não filtros presumidos (E2, E3).
4. AMD/PO3 em NQ já tem uma operacionalização publicada: pré-registrar a nossa antes de ler o corpo de E1, ou declarar o que foi herdado.
5. Para o DOC-SMC-07: E2 e E3 também tratam de FVG, sweep e order block; incluir na próxima revisão da matriz.

## 7. Limites

Rodada curta; estudos conhecidos por resumo; páginas de vendedores não auditadas; sem base acadêmica paga; sem fontes originais das escolas. Não encontrar não prova que não exista.
