---
document_id: DOC-SMC-05
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03.6
version: 1.0
created_at: 2026-12-26
status: APPROVED_BY_USER
decision: DEC-AT-011
epistemic_status: RESEARCH_HYPOTHESES (NOT_TESTED)
purpose: SMC reversal models as falsifiable research hypotheses, bullish and bearish.
dependencies: [DOC-SMC-01 v2.0, DOC-SMC-02 v1.0, DOC-SMC-03 v1.0, DOC-SMC-04 v1.0, DOC-COMMON-04 v3.0, DOC-COMMON-05 v1.0]
next_step: PH-03.7 (pesquisa prévia e documento).
---

# SMC 05 — MODELOS DE REVERSÃO

> Hipóteses de pesquisa com uma única escola. Não são instrução de execução, não definem alvo, stop, risco ou tamanho de posição e não têm evidência de vantagem.

## Pesquisa prévia

[DOC-PESQ-SMC-001](../../02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_001.md) e [DOC-PESQ-SMC-002](../../02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_002.md) (2026-12-26). Não há estudo revisado sobre estes modelos; os testes abertos são de vendedores e não sustentam eficácia. A literatura de reversão intradiária em futuros ainda não foi lida.

## 1. Identificação

| `setup_id` | Ideia | Contexto macro |
|---|---|---|
| M-SMC-R1 | Excursão numa borda de faixa e mudança micro para o interior | `FAIXA`, borda |
| M-SMC-R2 | CHoCH macro que se confirma como nova tendência | `TRANSICAO` (só registro) |
| M-SMC-R3 | Excursão no extremo da tendência e mudança micro contrária | Tendência, borda externa |

Cada um tem variante de alta (`-B`) e de baixa (`-S`), testadas separadamente.

## 2. Gate macro

Os bloqueios do DOC-SMC-01 §8 valem integralmente; a micro não os revoga.

| Modelo | Quando pode ser avaliado | Alinhamento (DOC-SMC-03) |
|---|---|---|
| R1 | Depois do fechamento que mostra a rejeição na borda (sai de `AGUARDAR_BORDA`) | `INDETERMINADO` (faixa) |
| R2 | Nunca na micro durante `TRANSICAO`; é medido na escala macro | Não se aplica |
| R3 | Regime sem estado de espera | `CONTRADITORIO`, marcado como tal |

R3 é contratendência: existe como hipótese a testar, não como leitura preferida.

## 3. Sequência (variante de alta)

### M-SMC-R1-B

| Ordem | Observação | Confirmação | Invalida |
|---:|---|---|---|
| 1 | E07a ou E07b abaixo da âncora inferior da faixa | Fechamento de volta dentro | `k` fechamentos abaixo |
| 2 | E03 (CHoCH micro) para cima | Fechamento além do pivô | Fechamento abaixo do extremo da excursão |

### M-SMC-R2-B

| Ordem | Observação (escala macro) | Confirmação | Invalida |
|---:|---|---|---|
| 1 | CHoCH macro para cima, após tendência de baixa | Fechamento além do pivô | Fechamento abaixo do extremo anterior |
| 2 | Novo BOS macro para cima | Fechamento além do pivô formado após o passo 1 | `N` pivôs contidos: vira faixa |

### M-SMC-R3-B

| Ordem | Observação | Confirmação | Invalida |
|---:|---|---|---|
| 1 | E07 abaixo da âncora inferior, em tendência de baixa | Fechamento de volta | `k` fechamentos abaixo |
| 2 | E03 micro para cima | Fechamento além do pivô | Fechamento abaixo do extremo |
| 3 | Zona E09 ou E10 do movimento e `zone_touched` em `h` | Variante testada à parte | `close_beyond_far_edge` |

- **Primeiro instante sem look-ahead:** fechamento do candle que completa o último passo.
- **Mesma observação:** CHoCH, displacement, FVG e OB do mesmo movimento contam uma vez.
- **Sem equivalência:** `sweep` não é `Spring` nem `UTAD`.

## 4. Invalidação e não classificação

| Situação | Estado |
|---|---|
| Aceitação fora da âncora no sentido anterior | `INVALIDADO` |
| Sequência incompleta ao fim de `h` | `NAO_CONFIRMADO` |
| Ordem intrabarra sem dados de negócios | `INDETERMINADO` |
| Rolagem, gap ou dado ausente | `NAO_CLASSIFICAR` |
| Centro da faixa, chop, compressão | `BLOQUEAR_MICRO` |

A baixa espelha as regras; a simetria é hipótese.

## 5. Avaliação posterior

- **Consequência, R1:** alcançar o meio da faixa antes da invalidação, em `H` barras micro.
- **Consequência, R2:** o próprio passo 2 antes da invalidação, em `H` barras macro.
- **Consequência, R3:** CHoCH **macro** na nova direção antes da invalidação, em `H` barras macro.
- **Resultado:** `SUCESSO`, `FALHA` ou `INDETERMINADO` (nenhum, ou os dois na mesma barra).
- **Referência de acaso:** mesmas distâncias até consequência e invalidação, em mercados embaralhados.
- **Referência simples:** reversão após nova mínima de `n` barras no mesmo contexto.
- **Custos**, menor efeito detectável e teste de look-ahead conforme DOC-COMMON-05 e a proposta v1.1.

## 6. Hipóteses

| ID | Hipótese | Refutada se |
|---|---|---|
| H-SMC-R01 | R1 difere da referência de acaso e da simples. | Dentro da faixa do acaso fora da amostra. |
| H-SMC-R02 | CHoCH macro antecede BOS na nova direção mais que o acaso. | Proporção compatível com o acaso. |
| H-SMC-R03 | R3 difere de R1. | Indistinguíveis, ou R3 abaixo do acaso. |

Cada modelo, direção, instrumento, par de timeframes e parâmetro conta como variante, com correção para teste múltiplo declarada antes.

## 7. Limites

- R3 tende a ter poucos casos; amostra sem poder resulta em `INDETERMINADO`.
- A distância até o meio da faixa é curta perto da borda: sem a referência de acaso, a taxa de acerto engana.
- Testes: `NOT RUN`.

## 8. Checklist

- [x] Alta e baixa separadas; bloqueios e indeterminação definidos.
- [x] Sem alvo, stop, risco ou execução.
- [x] Hipóteses falsificáveis com referência de acaso.
- [x] Pesquisa prévia registrada.
- [ ] Homologação do usuário.
