---
document_id: DOC-SMC-07
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03.8
version: 1.0
created_at: 2026-12-26
status: READY_FOR_REVIEW
epistemic_status: EVIDENCE_SUMMARY + LIMITATIONS
purpose: State what the evidence does and does not support for the SMC work of PH-03.
dependencies: [DOC-SMC-00 v1.1, DOC-SMC-01 v2.0, DOC-SMC-02 v1.0, DOC-SMC-03 v1.0, DOC-SMC-04 v1.0, DOC-SMC-05 v1.0, DOC-SMC-06 v1.0, DOC-COMMON-05 v1.1]
next_step: Homologação (rodada própria, DEC-AT-016); só então PH-03.9.
---

# SMC 07 — LIMITAÇÕES E EVIDÊNCIAS

> Síntese do que se sabe e do que não se sabe. Não é setup, sinal de ordem nem evidência de vantagem.

## Pesquisa prévia

[DOC-PESQ-SMC-004](../../02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_004.md) (2026-12-26), sobre as rodadas [001](../../02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_001.md), [002](../../02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_002.md), [003](../../02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_003.md) e [evidências externas](../../02_FONTES_E_EVIDENCIAS/SMC_EVIDENCIAS_EXTERNAS.md).

## 1. Conclusão

**Nenhuma regra SMC do projeto tem vantagem demonstrada.** Os modelos das PH-03.5 e 03.6 são hipóteses `NOT_TESTED`. Os testes abertos encontrados não os testam como definidos aqui e não apoiam a leitura ensinada.

## 2. Matriz de evidência

| Elemento | O que há | Estado |
|---|---|---|
| Regime macro por swings | nada encontrado | `SEM_TESTE` |
| BOS e CHoCH | isolados, nada lido; CHoCH+FVG em câmbio passa só invertido (F2) | `PRELIMINAR_CONTRARIA` |
| Sweep | continuação em vez de reversão, em câmbio (F2) | `PRELIMINAR_CONTRARIA` |
| Order block | entra em regras de F2, sem resultado isolado lido | `SEM_TESTE` |
| FVG | reação pouco acima do acaso, sem vantagem após custos (F3, vendedor) | `SEM_APOIO_A_VANTAGEM` |
| Inducement | nada encontrado | `SEM_TESTE` |
| Conjunto de detectores | nada significativo no S&P 500 diário (F1) | `SEM_APOIO_A_VANTAGEM` |
| Agrupamento de stops e números redondos | mecanismo medido em câmbio (Osler) | `INDIRETA` |
| Fluxo de ordens e preço | relação medida em ações (Cont e outros) | `INDIRETA`; exige dados de book |

`PRELIMINAR_CONTRARIA` significa pré-estudo sem revisão, em outro mercado. **Não** é motivo para inverter regra.

## 3. Limitações

### 3.1 Do método SMC
- Sem fonte original da escola; as definições vêm de material educacional, com variantes.
- A leitura discricionária não é testável; só as versões mecânicas do projeto são.

### 3.2 Da evidência
- Nada revisado por pares sobre os conceitos; quase tudo lido por resumo ou trecho.
- Nenhum teste lido cobre BTC/MBT ou Brent. ES, NQ, GC e SI aparecem só em fonte de vendedor.
- Resultados em outro mercado, época ou barra não se transferem (DOC-SMC-06).

### 3.3 Dos testes futuros
- Ordem dentro da barra: stop e alvo na mesma barra exigem dados mais finos; sem eles, `INDETERMINADO`.
- Muitas variantes por conceito: data snooping e correção por teste múltiplo (DOC-COMMON-05).
- Custos podem consumir uma reação real; o piso de custos é obrigatório.
- Amostras pequenas nos eventos raros; no Bitcoin, o período 24/7 é curto.
- Dados históricos ainda não escolhidos nem adquiridos.

### 3.4 Do processo
- Documentos homologados como `APPROVED_BY_LOOP` não tiveram revisão independente.

## 4. Propostas para o pré-registro

Propostas, não regras; o pré-registro é do usuário.

1. Testes **bilaterais**: a hipótese pode ser refutada também no sentido contrário, declarado antes.
2. Comparar cada evento com **nível aleatório à mesma distância**, além da referência simples.
3. Resolver ordem de eventos com barras de 1 minuto ou negócios.
4. Começar pelos eventos isolados antes das combinações.
5. Separar **reação descritiva** de **vantagem líquida de custos**.

## 5. Hipótese

| ID | Hipótese | Refutada se |
|---|---|---|
| H-SMC-L01 | Após um sweep (DOC-SMC-02), a frequência de continuação difere da de reversão além do acaso, nos futuros do projeto. | Diferença compatível com o acaso, com poder suficiente. |

## 6. Checklist

- [x] Cada elemento com estado de evidência e fonte.
- [x] Fontes contrárias e lacunas declaradas.
- [x] Sem alvo, stop, risco ou execução.
- [x] Pesquisa prévia registrada.
- [ ] Homologação.
