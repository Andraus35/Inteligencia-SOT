---
document_id: DOC-COMMON-05
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-01
version: 1.1
created_at: 2026-12-25
status: READY_FOR_REVIEW
supersedes_on_approval: DOC_COMMON_05_VALIDACAO.md (v1.0)
epistemic_status: RESEARCH_VALIDATION_RULES
dependencies: [DOC-COMMON-01, DOC-COMMON-03, DOC-COMMON-04]
---

# VALIDAÇÃO COMUM DE HIPÓTESES

> **v1.1 — `READY_FOR_REVIEW`.** A [v1.0](DOC_COMMON_05_VALIDACAO.md) continua vigente até homologação. Acrescenta §8 a §11 e completa o §6, com base em [DOC-PESQ-SMC-002](../../02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_002.md).

Regras mínimas para qualquer teste das quatro escolas e de suas relações. Este documento não executa backtest, não escolhe fornecedor de dados nem fixa limiar de aprovação.

## 1. Pré-registro

Antes de olhar o resultado, registrar com versão e data: hipótese e condição de refutação; regras de detecção e todos os parâmetros; instrumentos, período e timeframes; métrica, horizonte e comparação de referência; tratamento de ausentes e de `INDETERMINADO`. Mudança posterior cria nova versão e conta como nova variante.

## 2. Dados por contrato

- Identificar venue, contrato e vencimento; contrato cheio e micro não se somam.
- Guardar o instante do evento e o **instante em que o dado ficou disponível**. A decisão usa somente o que estava disponível.
- Somente candles fechados; pivôs valem a partir da confirmação; correções posteriores do feed não são retroagidas.
- Registrar timezone, sessão, construção do candle e lacunas.

## 3. Rolagem

Pré-registrar o critério e o instante da rolagem, calculados só com informação disponível. Série contínua ajustada pode apoiar contexto, mas níveis, preenchimentos e custos são avaliados no contrato negociável.

## 4. Custos

Incluir taxas, spread, slippage, custo de rolagem e, apenas em perpétuos, funding. Declarar premissas e a sensibilidade a elas. Resultado sem custos é rotulado como bruto.

## 5. Período fora da amostra

Reservar, antes do desenvolvimento, um período intocado e posterior ao de ajuste. Avaliá-lo uma vez, com regras congeladas. Se ele influenciar qualquer escolha, passa a ser amostra de desenvolvimento e exige outro período.

## 6. Contagem de variantes

Registrar **todas** as variantes testadas, inclusive descartadas e interrompidas: parâmetros, instrumentos, timeframes, filtros e rótulos. Informar o total junto do resultado e publicar também o resultado nulo ou contrário.

Declarar **antes** o tratamento de teste múltiplo (por exemplo, Reality Check de White, probabilidade de sobreajuste por CSCV ou Sharpe deflacionado) e aplicá-lo ao total de variantes. Um t = 2 isolado não basta quando houve busca; nenhum corte único é adotado como universal. A reserva fora da amostra (§5) é necessária e **não suficiente**.

## 7. Leitura do resultado

O resultado vale para a regra, a amostra e os custos declarados. Não transfere para outro instrumento ou período sem novo teste, não homologa o conceito da escola e não autoriza execução. Amostra ou dados insuficientes resultam em `INDETERMINADO`.

## 8. Referência de acaso

Comparar cada modelo com mercados embaralhados que preservem a geometria: mesmos pontos de decisão, distâncias até a consequência e até a invalidação e horizonte. Só conta o que ficar fora dessa faixa. Vale também para “preenchimento” de zonas. A referência simples de estratégia continua obrigatória.

## 9. Poder estatístico

Pré-registrar o menor efeito que importa e o menor efeito detectável com a amostra prevista. Se a amostra não puder detectá-lo, o resultado é `INDETERMINADO`, não ausência nem presença de efeito.

## 10. Look-ahead

Antes de qualquer resultado, testar que nenhum evento é visível antes do seu `confirmation_ts`, inclusive no alinhamento entre timeframes. Implementação de terceiros é auditada pela mesma regra.

## 11. Custos como piso

Informar primeiro se o efeito bruto supera o custo total por operação (§4). Abaixo dele, não há resultado líquido a discutir.
