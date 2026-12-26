---
document_id: DOC-SMC-08
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03.9
version: 1.0
created_at: 2026-12-26
status: APPROVED_BY_LOOP
epistemic_status: DOCUMENTARY_REVIEW
purpose: Final documentary review of the PH-03 SMC chain before any pre-registration.
dependencies: [DOC-SMC-00 v1.1, DOC-SMC-01 v2.0, DOC-SMC-02 v1.0, DOC-SMC-03 v1.0, DOC-SMC-04 v1.0, DOC-SMC-05 v1.0, DOC-SMC-06 v1.0, DOC-SMC-07 v1.1, DOC-COMMON-05 v1.1]
next_step: Decisão do usuário sobre A1 a A3; pesquisa de Wyckoff, ICT e PO3 (DEC-AT-013).
---

# SMC 08 — REVISÃO FINAL E CHECKLIST

> Revisão documental. Não testa mercado, não altera documento homologado e não declara G1.

## Pesquisa prévia

[DOC-PESQ-SMC-005](../../02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_005.md) (2026-12-26).

## 1. Conclusão

A cadeia SMC está completa como **base de pesquisa não testada**, mas **não está pronta para pré-registro**: os achados A1 a A3 mudam o que seria medido ou contado. Nenhuma regra tem vantagem demonstrada ([DOC-SMC-07](SMC_07_LIMITACOES_E_EVIDENCIAS.md)).

## 2. Cadeia

| Documento | Conteúdo | Estado |
|---|---|---|
| DOC-SMC-00 v1.1 | modelo e terminologia | `APPROVED_BY_USER` |
| DOC-SMC-01 v2.0 | macro | `APPROVED_BY_USER` |
| DOC-SMC-02 v1.0 | eventos micro | `APPROVED_BY_USER` |
| DOC-SMC-03 v1.0 | ponte | `APPROVED_BY_USER` |
| DOC-SMC-04 v1.0 | continuação | `APPROVED_BY_USER` |
| DOC-SMC-05 v1.0 | reversão | `APPROVED_BY_USER` |
| DOC-SMC-06 v1.0 | transferibilidade | `APPROVED_BY_USER` |
| DOC-SMC-07 v1.1 | limitações e evidências | `APPROVED_BY_LOOP` |

## 3. Achados

Correções em documentos `APPROVED_BY_USER` são **propostas para o usuário**.

| ID | Peso | Achado | Proposta |
|---|---|---|---|
| A1 | muda a medida | DOC-SMC-03 §3: `PARCIAL` (E02/E03 a favor, depois sweep ou CHoCH contrário) também satisfaz `ALINHADO` (sweep não muda o último E02/E03) ou `CONTRADITORIO` (o CHoCH contrário é o último E03). Não há precedência. Afeta H-SMC-P01. | Avaliar `PARCIAL` primeiro, ou redefinir os três como exclusivos. |
| A2 | muda a contagem | H-SMC-001 (pavio × fechamento) e H-SMC-002 (sweep × rompimento aceito), do DOC-SMC-00 §11, não aparecem em nenhum documento posterior. | Retomar ou registrar como abandonadas, com motivo. H-SMC-002 é próxima de H-SMC-m01, mas não igual. |
| A3 | risco de registro | `H-SMC-M01` a `M03` (macro) e `H-SMC-m01` a `m03` (micro) diferem só pela caixa da letra. | Renomear um dos grupos no pré-registro. |
| A4 | referência | DOC-SMC-01 a 05 citam DOC-COMMON-05 v1.0; a v1.1 está homologada. | O pré-registro cita a v1.1. |
| A5 | completar | H-SMC-L01 não fixa horizonte nem referência; H-SMC-001 diz apenas “determinado horizonte”. | Completar no pré-registro (DOC-COMMON-05 §1). |
| A6 | leitura | “Não há estudo” em DOC-SMC-04 a 06 significa “não há estudo revisado por pares” (PESQUISA_SMC_004 §6). | Nenhuma mudança nos homologados. |
| A7 | cosmético | DOC-SMC-05 §8 mantém “[ ] Homologação do usuário”, já dada (DEC-AT-011); campos `next_step` de documentos antigos estão vencidos. | Ajustar quando o usuário revisar esses arquivos. |

## 4. Inventário de hipóteses

Todas `NÃO TESTADAS`: 26.

| Grupo | IDs | Qtde | Origem |
|---|---|---:|---|
| Terminologia | H-SMC-001 a 006 | 6 | DOC-SMC-00 §11 (003 a 006 retomadas no DOC-SMC-02) |
| Macro | H-SMC-M01 a M04 | 4 | DOC-SMC-01 §10 |
| Micro | H-SMC-m01 a m03 | 3 | DOC-SMC-02 §8 |
| Ponte | H-SMC-P01 a P03 | 3 | DOC-SMC-03 §7 |
| Continuação | H-SMC-C01 a C03 | 3 | DOC-SMC-04 §8 |
| Reversão | H-SMC-R01 a R03 | 3 | DOC-SMC-05 §6 |
| Transferência | H-SMC-T01 a T03 | 3 | DOC-SMC-06 §8 |
| Limitações | H-SMC-L01 | 1 | DOC-SMC-07 §5 |

## 5. Cobertura

| Frente | Situação |
|---|---|
| Macro e micro | Definidos como pesquisa; sem teste. |
| Ponte | Definida; ver A1. |
| Continuação e reversão | Modelos em alta e baixa; sem teste. |
| Intraconfluência | Dependências e observação única definidas; efeito de combinar é lacuna. |
| Interconfluência | `NÃO AVALIADO`; PH-06 a PH-08. |
| Testes | Só documentais. Replay, backtest, fora da amostra e custos `NOT RUN`. |

## 6. Aberto depois desta fase

- Dívida de pesquisa: PH-03.1 a 03.4 foram entregues antes da regra (DEC-AT-009); esta revisão não a paga.
- Fontes originais do SMC: lacuna.
- F1, F5, F6, P1 e D6 sem conferência nova; limites do Brent, primeiro aviso dos metais e página do NQ não lidos.
- Dados históricos não escolhidos; pré-registro e G1 são do usuário.

## 7. Checklist

- [x] Cadeia e estados conferidos.
- [x] Achados com local e proposta; nenhum homologado alterado.
- [x] Hipóteses contadas uma a uma.
- [x] Sem alvo, stop, risco ou execução.
- [x] Pesquisa prévia registrada.
- [x] Homologação pelo loop (DEC-AT-020).
