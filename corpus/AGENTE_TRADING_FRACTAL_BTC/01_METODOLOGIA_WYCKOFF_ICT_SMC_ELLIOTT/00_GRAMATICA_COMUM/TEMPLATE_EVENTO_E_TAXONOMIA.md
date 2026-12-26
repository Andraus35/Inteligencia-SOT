---
document_id: DOC-COMMON-03
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-01
version: 3.0
created_at: 2026-12-24T18:50:00-04:00
status: APPROVED_BY_USER
epistemic_status: OPERATIONAL_EVENT_TAXONOMY_TEMPLATE
owner: ChatGPT research
purpose: Define observable market events and lateralization states, compare school labels, and record macro waiting and micro entry-block implications.
dependencies: [DOC-COMMON-01, DOC-COMMON-02]
required_inputs: [PROTOCOLO_DE_PESQUISA_MACRO_MICRO.md, TEMPLATE_DOSSIE_ESCOLA.md]
not_consulted_by_design: [SOT/Bot repositories and internal files, REGISTRO_OFICIAL_REPOSITORIOS_REFERENCIA.md, DOSSIE_INICIAL_CONCILIACAO_WYCKOFF_PO3_ICT_COM_SOT.md]
next_step: Use for operationally relevant events in PH-02 to PH-05; compare relations in PH-07.
---

# TEMPLATE — FICHA DE EVENTO E TAXONOMIA OPERACIONAL

> Uma ficha por evento ou família claramente delimitada. Priorizar o comportamento observável; registrar em separado o nome usado por cada escola e o critério de detecção. Não inferir equivalência pela aparência.

## 0. Identificação
- `event_id`:
- `underlying_observation_id`:
- Escola(s) relacionada(s):
- Nome/rótulo do evento em cada escola:
- Escala: `MACRO | INTERMEDIÁRIA | MICRO | MULTIESCALA`
- Família: `ESTRUTURAL | LIQUIDEZ | FLUXO/VOLUME | TEMPORAL | CONTEXTO | LATERALIZACAO/REGIME | OUTRA`
- Função operacional: `CONTEXTO | LOCALIZAÇÃO | INDUÇÃO/LIQUIDEZ | CONFIRMAÇÃO | INVALIDAÇÃO | ESPERA/BLOQUEIO_MICRO | OUTRA`
- Status: `DRAFT | READY_FOR_REVIEW | TESTED | INDETERMINATE`

### 0A. Classificação de lateralização/pausa (quando aplicável)
- Subtipo observável: `RANGE_HORIZONTAL | RANGE_BOUNCE | ROTACAO_NO_EQUILIBRIO | COMPRESSAO/COIL | TRIANGULO | CANAL_INCLINADO | CONSOLIDACAO_POS_IMPULSO | BROADENING/RANGE_EXPANSIVO | RANGE_ANINHADO | CHOP/CONGESTIONAMENTO | ROMPIMENTO/REENTRADA | NAO_APLICAVEL | INDETERMINADO`
- É regime, comportamento dentro de regime ou evento de transição?
- Limites e critério de delimitação:
- Centro/equilíbrio e critério, se usado:
- Preço localizado em: `BORDA_SUPERIOR | CENTRO | BORDA_INFERIOR | FORA | INDETERMINADO`
- Estado macro associado: `AGUARDAR_MACRO | AGUARDAR_LOCALIZACAO | AGUARDAR_BORDA | AGUARDAR_RESOLUCAO | AGUARDAR_RETESTE | SEM_LEITURA_OPERACIONAL`
- Implicação micro: `PERMITIR_AVALIACAO | BLOQUEAR_MICRO | NAO_CLASSIFICAR | NAO_APLICAVEL`
- Condição verificável para retirar a espera/bloqueio:

## 1. Observação bruta
- Instrumento/venue/feed:
- Tipo de dado:
- Escala/granularidade/timezone:
- Estrutura anterior:
- O que preço/volume/fluxo efetivamente fez:
- Sequência observada:
- Dados ausentes ou não confiáveis:

## 2. Definição operacional por escola
| Escola | Termo utilizado | Definição sustentada pela fonte | Pré-condições | Papel no modelo | Diferenças relevantes |
|---|---|---|---|---|---|
| Wyckoff | | | | | |
| SMC | | | | | |
| ICT | | | | | |
| PO3/AMD | | | | | |

## 3. Operacionalização para pesquisa
- `operationalization_id`:
- Regra de detecção:
- Variáveis/unidades:
- Pré-condições:
- Regra de início:
- Regra de confirmação:
- Regra de conclusão:
- Regra de invalidação:
- Janela temporal:
- Tolerâncias/parâmetros e justificativa:
- Tratamento de gap, spread, outlier e dado ausente:
- Condição `INDETERMINADO`:
- Proteção contra look-ahead:

## 4. Sequência do evento
| Ordem | Etapa/estado | Observação necessária | Entrada | Saída/confirmador | Falhas/alternativas |
|---:|---|---|---|---|---|
| 1 | Antecedente/contexto | | | | |
| 2 | Formação | | | | |
| 3 | Confirmação | | | | |
| 4 | Consequência/reteste | | | | |

Estados: `CANDIDATO`, `EM_FORMACAO`, `CONFIRMADO`, `NAO_CONFIRMADO`, `INVALIDADO`, `INDETERMINADO`. Definir transições sem usar informação futura.

## 5. Relação com o contexto e com outras escalas
- Contexto macro em que é relevante:
- Estado intermediário necessário:
- Função micro:
- Quando é apenas reação local:
- Quando reforça a hipótese superior:
- Quando contradiz/invalida:
- Se a observação é um bounce pontual ou parte de uma rotação de range:
- Se o preço está no meio da faixa e, portanto, sem localização favorável:
- Condição que mantém `BLOQUEAR_MICRO` mesmo que outro sinal apareça:

## 6. Resultado esperado e falsificabilidade
- Consequência esperada e horizonte:
- O que confirma:
- O que enfraquece:
- O que refuta:
- Cenários em que a consequência pode não ocorrer sem invalidar a definição:

## 7. Relações semânticas entre escolas
| Par de conceitos | Relação | Elementos comuns | Diferenças | São evidências independentes? | Justificativa |
|---|---|---|---|---|---|
| | `EQUIVALÊNCIA ESTRITA / SEMELHANÇA PARCIAL / COMPLEMENTARIDADE / NÃO EQUIVALENTE / CONTRADIÇÃO / INDETERMINADO` | | | | |

## 8. Anti-double-counting e dependências
- Observação subjacente:
- Indicadores/rótulos derivados da mesma observação:
- Timeframes em que reaparece:
- Dependências entre dados/indicadores:
- Evidência independente adicional:
- Regra de agrupamento:

## 9. Dados e validação
| Campo | Valor |
|---|---|
| Venue/instrumento/par | |
| Tipo de preço/volume | |
| Fonte do dado | |
| Granularidade/timezone | |
| Cobertura/lacunas/latência | |
| Agregação | |
| Parâmetros pré-registrados | |

## 10. Proveniência e status epistemológico
- `source_id`:
- Fonte/material e trecho/página/timecode:
- `[FONTE]`:
- `[EXTERNO]`:
- `[INFERÊNCIA]`:
- `[HIPÓTESE]`:
- `[RESULTADO TESTADO]`:
- `[NÃO VERIFICADO]`:
- Fonte que contradiz:

## 11. Checklist
- [ ] Observação bruta está separada dos rótulos das escolas.
- [ ] Definição e operacionalização estão separadas.
- [ ] Pré-condições, início, confirmação, conclusão e invalidação estão definidos.
- [ ] Macro, intermediário e micro estão relacionados.
- [ ] Lateralização/pausa foi classificada ou marcada como indeterminada, sem rótulo presumido.
- [ ] Estado de espera macro e implicação de bloqueio micro foram registrados.
- [ ] Bounce pontual não foi confundido com range bounce/rotação estabelecida.
- [ ] Relações semânticas não forçam equivalência.
- [ ] Dependência/double-counting foi analisado.
- [ ] Dados, janela e parâmetros são reproduzíveis.
- [ ] Casos falsos, ausentes e ambíguos podem ser `INDETERMINADO`.
- [ ] Resultado esperado e critério de refutação foram definidos.