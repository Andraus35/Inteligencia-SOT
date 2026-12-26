---
document_id: DOC-COMMON-02
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-01
version: 3.0
created_at: 2026-12-24T18:50:00-04:00
status: APPROVED_BY_USER
epistemic_status: OPERATIONAL_SCHOOL_DOSSIER_TEMPLATE
owner: ChatGPT research
purpose: Capture each school’s operational reading of directional and lateral regimes, macro waiting states, micro no-entry conditions and interschool confluence.
dependencies: [DOC-COMMON-01]
required_inputs: [PROTOCOLO_DE_PESQUISA_MACRO_MICRO.md]
not_consulted_by_design: [SOT/Bot repositories and internal files, REGISTRO_OFICIAL_REPOSITORIOS_REFERENCIA.md, DOSSIE_INICIAL_CONCILIACAO_WYCKOFF_PO3_ICT_COM_SOT.md]
next_step: Duplicate for each core school when its phase is authorized.
---

# TEMPLATE — DOSSIÊ OPERACIONAL DA ESCOLA

> Duplicar somente quando a fase estiver autorizada. O dossiê deve responder como a escola ajuda a ler e classificar o mercado. Não incluir conteúdo histórico, biográfico ou cronológico. Fontes devem ser citadas apenas para sustentar definições, regras e critérios operacionais.

## 0. Identificação e escopo
- `school_id`: `WYCKOFF | SMC | ICT | PO3`
- `document_id`, `phase_id`, versão e data:
- Status e estado epistemológico:
- Pergunta operacional central:
- Escopo incluído e excluído:
- Dependências (`document_id` + versão):
- Próximo passo autorizado:

## 1. Resumo operacional
- Qual problema de leitura de mercado esta escola ajuda a resolver?
- Quais são suas contribuições operacionais principais?
- Em quais condições cada contribuição é útil?
- O que a escola não permite concluir isoladamente?
- Quais conceitos/eventos serão levados à matriz de confluência?

## 2. Vocabulário e critérios operacionais
| Conceito/evento | Definição usada | Fonte/trecho | Pré-condições | Observáveis | Papel operacional | Ambiguidades |
|---|---|---|---|---|---|---|
| | | | | | | |

Não criar uma seção de história, biografia ou linhagem. Se houver variações de definição entre fontes, registrar somente a diferença que altere identificação, sequência, confirmação ou invalidação.

## 3. Contexto MACRO
- Regime identificado: tendência, range, transição ou indeterminado.
- Estrutura e direção de referência:
- Localização atual dentro da estrutura:
- Liquidez/objetivo/zona de interesse relevante:
- Condições que sustentam a leitura:
- Cenário alternativo:
- Confirmação, enfraquecimento e invalidação:

| Estado/contexto | Critério objetivo | Evidência exigida | Alternativa | Invalidação |
|---|---|---|---|---|
| | | | | |

### 3A. Taxonomia de lateralização e decisão de espera na MACRO

| Campo | Classificação/evidência |
|---|---|
| Tipo observável | `RANGE_HORIZONTAL | RANGE_BOUNCE | ROTACAO_NO_EQUILIBRIO | COMPRESSAO/COIL | TRIANGULO | CANAL_INCLINADO | CONSOLIDACAO_POS_IMPULSO | BROADENING/RANGE_EXPANSIVO | RANGE_ANINHADO | CHOP/CONGESTIONAMENTO | ROMPIMENTO/REENTRADA | NAO_CLASSIFICAVEL` |
| Rótulo específico da escola (se houver) | |
| Limite superior/inferior e critério | |
| Centro/equilíbrio e método de cálculo (se aplicável) | |
| Posição atual do preço | `BORDA_SUPERIOR | CENTRO | BORDA_INFERIOR | FORA_DA_FAIXA | INDETERMINADO` |
| Qualidade dos limites e número/sequência de testes | |
| Evidência que sustenta a classificação | |
| Evidência que enfraquece/invalida | |
| Estado macro | `AGUARDAR_MACRO | AGUARDAR_LOCALIZACAO | AGUARDAR_BORDA | AGUARDAR_RESOLUCAO | AGUARDAR_RETESTE | SEM_LEITURA_OPERACIONAL` |
| Condição verificável para sair da espera | |

Responder obrigatoriamente:
- A escola reconhece esse regime/pausa? Qual critério sustenta o nome usado?
- O que é apenas lateralização observável e o que seria uma classificação de acumulação/distribuição ou fase equivalente da escola?
- O preço está em uma borda ou no centro do range? Por que isso altera a decisão de aguardar?
- Um bounce é apenas uma reação pontual ou parte de uma rotação repetida entre limites?
- O que a escola considera necessário antes de assumir direção ou expansão?

Não presumir que range significa acumulação/distribuição; não presumir direção em triângulos ou compressões; não tratar uma única rejeição como bounce confirmado.

## 4. Contexto INTERMEDIÁRIO
- Estrutura subordinada relevante:
- Range, correção, expansão ou fase interna:
- Relação com macro: `ALINHADO | PARCIAL | CONTRADITÓRIO | INDETERMINADO`.
- Eventos esperados, opcionais ou incompatíveis:
- O que altera a leitura intermediária:
- O que não altera a leitura macro:

### 4A. Relação entre pausa macro e condição micro
- O que o contexto macro impede ou permite observar na micro?
- Quais sinais micro devem ser ignorados no centro/equilíbrio?
- Que condição impede entrada durante chop, compressão ou rompimento não resolvido?
- Que evento/aceitação/reteste poderia encerrar a espera, segundo a escola?
- Quando a micro pode ser apenas oscilação interna sem alterar a hipótese macro?

## 5. MICRO e eventos operacionais
| event_id | Evento/conceito | Definição da escola | Observação objetiva | Pré-condição | Sequência | Confirmação | Invalidação |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Criar fichas individuais em `DOC-COMMON-03` para os eventos relevantes. Separar observação bruta, rótulo da escola, regra operacional de detecção e resultado observado.

## 6. Ponte MACRO → INTERMEDIÁRIO → MICRO
| Contexto macro | Estado intermediário | Evento micro esperado/possível | Condição prévia | Confirma | Enfraquece | Invalida | Indeterminado quando |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Responder:
1. Qual é a menor sequência operacional coerente com esta escola?
2. Quais eventos são obrigatórios, opcionais ou contextuais?
3. Quando um evento micro é apenas reação local?
4. Qual condição autoriza atualizar a hipótese de escala superior?
5. Que observação refutaria a ponte?

### 6A. Regras explícitas de espera e não entrada
| Situação | Estado/decisão | Evidência que mantém o bloqueio | Condição verificável para reavaliar |
|---|---|---|---|
| Preço no centro do range/equilíbrio | `AGUARDAR_LOCALIZACAO` ou `BLOQUEAR_MICRO` | | |
| Bounce sem teste/rejeição confirmada na borda | `AGUARDAR_BORDA` | | |
| Compressão/triângulo sem resolução | `AGUARDAR_RESOLUCAO` | | |
| Rompimento sem aceitação/reteste quando exigido | `AGUARDAR_RETESTE` | | |
| Chop/limites instáveis | `SEM_LEITURA_OPERACIONAL` ou `BLOQUEAR_MICRO` | | |
| Conflito macro/intermediário/micro não resolvido | `AGUARDAR_MACRO` | | |

A escola não precisa reconhecer todos esses nomes; a ficha deve registrar `NÃO DEFINIDO` quando aplicável, sem importar conceitos de outra escola. Ausência de entrada é resultado válido, não lacuna a ser preenchida por suposição.

## 7. Contribuição para CONTINUAÇÃO
- Condições macro/intermediárias:
- Localização e objetivo:
- Eventos relevantes e sequência:
- Confirmação mínima:
- Confirmações adicionais não independentes:
- Invalidação e não-classificação:
- Variante bullish:
- Variante bearish:
- Assimetria entre direções:

## 8. Contribuição para REVERSÃO
- Condições macro/intermediárias:
- Sinais de exaustão/falha/transição:
- Localização e liquidez:
- Eventos relevantes e sequência:
- Confirmação mínima:
- Invalidação e não-classificação:
- Variante bullish:
- Variante bearish:
- Assimetria entre direções:

## 9. Aplicação ao BTC e dados necessários
- Spot/perp/futuro e venue de referência:
- OHLCV, trades, book, volume, OI, funding, basis ou liquidações necessários:
- Tipo de preço e volume:
- Granularidade, timezone e janelas:
- Fragmentação de liquidez e limitações do feed:
- Dados indisponíveis que levam a `INDETERMINADO`:

## 10. Hipóteses operacionais falsificáveis
| hypothesis_id | Hipótese | Variáveis observáveis | Janela/unidade | Critério de confirmação | Critério de refutação | Dados | Status |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Pré-registrar parâmetros; não ajustá-los retrospectivamente para favorecer o cenário.

## 11. Limitações e revisão adversarial
- Definições subjetivas ou variáveis:
- Falsos positivos conhecidos:
- Eventos sem consequência esperada:
- Cenários semelhantes que não atendem ao critério:
- Dependência de sessão/venue/indicador:
- Risco de look-ahead/repaint:
- Contraexemplos:
- Casos que devem permanecer `INDETERMINADO`:

## 12. Síntese para confluência interescolas
- O que esta escola detecta melhor operacionalmente:
- O que acrescenta além das demais:
- O que pode ser a mesma observação com outro rótulo:
- O que complementa, mas não confirma de forma independente:
- Onde diverge das demais:
- Eventos que precisam de comparação na PH-06/PH-07:

## 13. Checklist de saída
- [ ] Conteúdo limitado a critérios operacionais relevantes.
- [ ] Fontes sustentam definições/critério, sem biografia ou história.
- [ ] Macro, intermediário e micro estão separados por função.
- [ ] Ponte macro–micro está explícita.
- [ ] Eventos têm observáveis, sequência, confirmação e invalidação.
- [ ] Lateralizações, range bounce, compressões, pausas e chop foram avaliados sem equivalência forçada.
- [ ] A decisão macro de aguardar e os bloqueios de entrada micro estão explícitos.
- [ ] Continuação e reversão foram avaliadas separadamente.
- [ ] Bullish e bearish foram examinados sem simetria presumida.
- [ ] Contribuição para confluência está identificada.
- [ ] Double-counting, limites e indeterminações estão documentados.
- [ ] Dados e hipóteses são reproduzíveis/falsificáveis.
- [ ] Referências cruzadas e testes foram verificados.

## 14. Referências cruzadas
- Protocolo: `DOC-COMMON-01`.
- Ficha de evento: `DOC-COMMON-03`.
- Ficha de setup: `DOC-COMMON-04`.
- Fontes operacionais citadas: