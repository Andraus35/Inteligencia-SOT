---
document_id: DOC-WYCKOFF-02
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-02
version: 1.0
created_at: 2026-12-24T22:39:13-04:00
status: READY_FOR_REVIEW
epistemic_status: EXTERNAL_AND_OPERATIONAL_RESEARCH_NOT_EMPIRICALLY_TESTED
owner: ChatGPT research
purpose: Documentar os eventos micro Wyckoff e suas fichas operacionais: pré-condições, observáveis, sequência, confirmação, invalidação, falsos positivos e condições indeterminadas, sem antecipar a ponte macro-micro ou setups.
dependencies: [DOC-WYCKOFF-00 v1.0, DOC-WYCKOFF-01 v1.0, DOC-COMMON-01 v3.0, DOC-COMMON-02 v3.0, DOC-COMMON-03 v3.0, DOC-COMMON-04 v3.0]
required_inputs: [DOC-WYCKOFF-00, DOC-WYCKOFF-01, DOC-COMMON-01, DOC-COMMON-02, DOC-COMMON-03, DOC-COMMON-04]
not_consulted_by_design: [SOT/Bot repositories and internal files, REGISTRO_OFICIAL_REPOSITORIOS_REFERENCIA.md, DOSSIE_INICIAL_CONCILIACAO_WYCKOFF_PO3_ICT_COM_SOT.md, GPT_CLOUD_CODE_RECOMMENDATION_HANDOFF_PROTOCOL_RHP.md]
next_step: PH-02.4 — construir a ponte macro–intermediário–micro, relacionando os contextos de DOC-WYCKOFF-01 com os eventos e estados deste documento.
---

# WYCKOFF 02 — EVENTOS MICRO E FICHAS OPERACIONAIS

## 1. Pergunta, escopo e conclusão operacional

**Pergunta:** quais eventos Wyckoff podem ser identificados em escala micro por evidências observáveis de preço, spread, fechamento, volume e sequência; quais pré-condições precisam existir; e o que confirma, enfraquece, invalida ou mantém cada classificação em aberto?

**Incluído:** PS, SC, BC, PSY, AR de acumulação, AR de distribuição, ST de acumulação, ST de distribuição, Spring, Test, UT, UTAD, SOS, SOW, LPS, LPSY e BU/BUEC. Inclui também as distinções entre Spring, terminal shakeout e ordinary shakeout; e entre `ST` e `Test`.

**Fora:** ponte formal macro→intermediário→micro (PH-02.4); modelos de continuação/reversão e qualquer setup (PH-02.5/02.6); gestão de posição, sizing, risco, alavancagem ou instrução de execução; validação estatística e backtest; conclusão integral do dossiê Wyckoff.

**Conclusão operacional:** os rótulos Wyckoff são classificações contextuais e sequenciais, não padrões de candle isolados. A ficha de cada evento exige: (1) contexto e referência previamente delimitados; (2) observação bruta; (3) comparação de esforço/resultado e reação; (4) evidência posterior quando a definição depende dela; e (5) possibilidade explícita de `NAO_CONFIRMADO`, `INVALIDADO` ou `INDETERMINADO`. Nenhum evento micro isolado determina reversão macro ou autoriza entrada.

**Regra epistemológica:** as fontes descrevem conceitos em esquemáticas e, em alguns casos, atribuem a atuação observada a grandes participantes. A pesquisa retém as descrições de preço/volume como evidência e não trata a identidade, intenção ou coordenação de participantes como fato demonstrado pelo gráfico. As regras de detecção sugeridas abaixo são operacionalizações de pesquisa, não definições universais nem resultados testados.

## 2. Gramática observacional comum

Antes de atribuir qualquer rótulo, registrar os seguintes campos no nível da observação bruta:

| Campo | Registro mínimo | Por que importa |
|---|---|---|
| `underlying_observation_id` | Identificador único da mesma excursão, impulso, reação ou teste observável. | Impede contar a mesma movimentação como várias confirmações. |
| Instrumento e venue | BTC spot/perp, exchange, contrato/par e feed. | O volume é específico do instrumento/venue; spot e perp não são intercambiáveis. |
| Tipo de preço | Last, mark, index ou outro; OHLC e convenção de candle. | Evita classificar um evento com preço não comparável. |
| Janela e granularidade | Fuso, início/fim, duração e escala funcional. | Permite reproduzir a leitura sem timeframe universal. |
| Referência estrutural | Suporte, resistência, extremo de clímax, creek/ice ou zona testada, com método de delimitação e timestamp. | Um Spring/UT/ST não pode ser reconhecido sem nível de referência anterior ao evento. |
| Preço | Máxima, mínima, abertura, fechamento, amplitude/spread, posição do fechamento e progresso líquido. | Diferencia penetração, recuperação, rejeição, aceitação e follow-through. |
| Volume/esforço | Volume absoluto e relativo, unidade, baseline e qualidade do feed. | Alto/baixo volume sem comparador, venue ou unidade não é classificação suficiente. |
| Resposta | Movimento posterior, reteste, reação, progressão ou ausência de continuidade. | Vários rótulos dependem da resposta posterior e não podem ser confirmados no candle inicial. |
| Estado | `CANDIDATO`, `EM_FORMACAO`, `CONFIRMADO`, `NAO_CONFIRMADO`, `INVALIDADO` ou `INDETERMINADO`. | Mantém a incerteza explícita e impede look-ahead. |

### 2.1 Leitura de esforço versus resultado

- Comparar volume com o próprio instrumento, venue, granularidade e uma janela de referência declarada. Não presumir um limiar percentual universal.
- Comparar amplitude/spread e progresso efetivo com o esforço. Volume crescente com pouco progresso pode sugerir oposição/absorção; volume e amplitude crescentes com avanço consistente podem sugerir eficácia direcional. São leituras condicionais, não identificação direta de ordens passivas nem de participantes.
- O fechamento importa: fechar longe do extremo de uma barra de ampla amplitude pode revelar resposta contrária intrabar, mas não comprova sozinho um clímax ou uma reversão.
- O contexto de tendência/TR e a posição na faixa precedem o rótulo. Um mesmo candle pode ser apenas volatilidade, notícia, liquidação ou desequilíbrio temporário.
- Em BTC, divergência entre feeds, venues ou spot/perp pode invalidar a comparação de volume. Sem série comparável, marcar `INDETERMINADO` quanto ao componente de esforço.

### 2.2 Eventos, estados e não equivalências

1. **Evento candidato não é evento confirmado.** A confirmação depende dos critérios listados na ficha; quando há dependência de reação posterior, o estado permanece `EM_FORMACAO` até ela existir.
2. **Spring não é sweep genérico.** Exige uma base/TR ou suporte relevante previamente delimitado e uma excursão abaixo seguida de retorno à faixa; o comportamento da oferta nessa excursão e a reação/teste posterior importam.
3. **UT/UTAD não são sinônimos de qualquer captura de máxima.** UT é uma falha de sustentação acima de resistência previamente identificada; UTAD é uma classificação mais específica de teste tardio em contexto de distribuição.
4. **ST não é sinônimo de todo Test.** ST é o reteste secundário associado a uma referência de clímax (SC ou BC); `Test` é uma família mais ampla de verificações de oferta/demanda em outros pontos e etapas.
5. **SOS e jump/crossing the Creek podem descrever o mesmo impulso.** Não contar ambos como duas evidências independentes. O mesmo vale para SOW e a perda da linha de suporte quando forem a mesma observação.
6. **LPS, BU/BUEC podem se sobrepor.** Se o mesmo recuo pós-SOS testa a antiga resistência/Creek e forma o mínimo da reação, registrar uma observação subjacente e anotar os dois termos apenas como descrições relacionadas quando a fonte adotada permitir; não somar confirmação.
7. **“Last Point” isolado não é ficha de evento autônoma.** Usar o nome completo LPS ou LPSY e especificar o antecedente; não inventar uma terceira classe genérica.

## 3. Mapa da sequência — esquemático, não obrigatório

| Contexto de pesquisa | Eventos que podem aparecer | O que não se deve exigir |
|---|---|---|
| Após movimento de baixa e possível parada | PS, SC, AR (automatic rally), ST, testes adicionais; eventualmente Spring/shakeout e Test; depois SOS, LPS e BU/BUEC em evolução de força. | PS/SC/AR/ST não aparecem sempre em sequência limpa; Spring não é requisito; fase A pode terminar sem clímax evidente. |
| Após movimento de alta e possível parada | PSY, BC, AR (automatic reaction), ST; eventualmente UT/UTAD; depois SOW e LPSY quando a oferta ganha eficácia. | BC/UT/UTAD não são obrigatórios; não se presume que todo topo contenha UTAD; distribuição pode evoluir sem excursão acima da resistência. |
| Dentro de um TR sem viés resolvido | STs, Tests, upthrust-type actions, reações e testes repetidos. | Não classificar todo teste como evento de fase C nem forçar acumulação/distribuição. |
| Após tentativa de rompimento | Retorno/reteste, aceitação, falha e possível confirmação posterior de SOS/SOW ou de outro cenário. | Um pavio fora da faixa não confirma breakout, Spring, UT ou UTAD sem a estrutura e sequência necessárias. |

As sequências são mapas de leitura. A ausência de um evento não deve ser preenchida por inferência retroativa; quando o evento não aparece, registrar `AUSENTE/NAO_APLICAVEL` conforme o caso.

## 4. Fichas individuais de evento — DOC-COMMON-03

Cada ficha a seguir instancia o template `DOC-COMMON-03 v3.0`. As regras de detecção descritas como “operacionalização de pesquisa” não foram testadas em BTC e não são atribuídas à fonte como fórmula universal.

### EV-WYK-MIC-001 — PS (Preliminary Support)

- `underlying_observation_id`: `OBS-WYK-PS-<instrumento>-<janela>`.
- **Família/função:** contexto; primeira evidência de suporte/demanda durante movimento de baixa.
- **Definição da escola:** evidência inicial de compra importante que desacelera ou interrompe temporariamente a queda; pode anteceder ou compor a formação de uma base. Algumas fontes o descrevem como forma preliminar de clímax; outras o separam analiticamente do SC. Essa diferença de enquadramento deve permanecer registrada.
- **Pré-condições/localização:** movimento de baixa anterior identificável; observação próxima a suporte/objetivo/área em que a queda perde eficácia. Sem declínio prévio, o rótulo PS não se sustenta.
- **Observáveis:** reação ascendente significativa em relação às barras anteriores; aumento relativo de volume e/ou amplitude/spread; diminuição do progresso descendente; resposta posterior da mínima. A fonte WSMI assinala que o PS pode ficar obscurecido ou praticamente ausente.
- **Sequência:** tendência de baixa → primeiro sinal de demanda/resposta → continuidade, lateralização ou aprofundamento → eventual SC/AR/ST ou outra configuração. PS não exige que SC venha imediatamente depois.
- **Confirmação/enfraquecimento:** ganha relevância se a pressão vendedora deixa de produzir progresso descendente e o mercado desenvolve uma estrutura de parada. Enfraquece se a reação é breve e a queda prossegue com eficácia igual ou maior.
- **Invalidação/falsos positivos:** qualquer bounce intradiário após queda; candle isolado de volume alto; notícia ou liquidação sem estrutura subsequente. Se a queda continua sem evidência de parada, manter PS como candidato não confirmado ou rejeitar a classificação.
- **Obrigatório/opcional/indeterminado:** não é componente obrigatório de todo TR de acumulação; pode estar ausente/obscurecido. `INDETERMINADO` se não houver antecedente claro ou feed de volume comparável.
- **Anti-double-counting:** não contar a mesma reação como PS e SC confirmado sem evidência de que os conceitos separados se aplicam; se a fonte adotada os sobrepõe, registrar a variante de terminologia.

### EV-WYK-MIC-002 — SC (Selling Climax)

- `underlying_observation_id`: `OBS-WYK-SC-<instrumento>-<janela>`.
- **Família/função:** clímax de oferta/contexto de parada após declínio.
- **Definição da escola:** episódio de intensidade excepcional de oferta/venda especulativa em tendência de baixa já desenvolvida, geralmente com expansão acentuada de spread e volume; pode fechar afastado da mínima quando ocorre reação compradora significativa.
- **Pré-condições/localização:** declínio antecedente com duração/progressão suficientes para que “clímax” faça sentido. A mínima do evento pode servir de referência para testes posteriores; não desenhar essa referência retroativamente sem registrar o critério.
- **Observáveis:** expansão relativa de spread/amplitude e volume; intensa pressão descendente; recuperação/fechamento afastado da mínima é uma característica possível, não um requisito isolado; resposta do preço após a barra ou conjunto de barras.
- **Sequência:** declínio → clímax candidato → reação/AR ou lateralização → eventual ST da região do SC. O evento pode se estender por mais de uma barra.
- **Confirmação/enfraquecimento:** reação subsequente que se afasta da mínima e posterior teste com menor fraqueza, spread e volume reforçam a leitura de parada. A confirmação de que a tendência foi efetivamente interrompida exige comportamento posterior; o SC não prova acumulação.
- **Invalidação/falsos positivos:** candle vermelho muito amplo em meio à tendência; pico de volume de notícia/liquidação; volume alto acompanhado por continuação descendente eficiente; ausência de reação. Se a pressão persistir e novos mínimos forem estabelecidos, a interpretação de clímax/absorção fica negada ou em dúvida.
- **Obrigatório/opcional/indeterminado:** não ocorre em toda queda nem em toda base. A parada pode ser menos dramática. `INDETERMINADO` se não houver comparação de esforço/resultado ou resposta posterior.
- **Anti-double-counting:** não tratar cada barra de uma sequência de capitulação como um SC independente sem critério de segmentação; agrupar o episódio em um único `underlying_observation_id`.

### EV-WYK-MIC-003 — BC (Buying Climax)

- `underlying_observation_id`: `OBS-WYK-BC-<instrumento>-<janela>`.
- **Família/função:** clímax de demanda/contexto de possível parada após alta.
- **Definição da escola:** culminação de uma tendência de alta após avanço já desenvolvido, com demanda urgente/intensa e, frequentemente, expansão do volume e do spread; o avanço pode perder eficiência quando a oferta aparece.
- **Pré-condições/localização:** tendência de alta anterior identificável; evento próximo a extensão/topo ou região em que o avanço deixa de progredir de modo proporcional ao esforço.
- **Observáveis:** amplitude e volume relativos elevados durante subida; fechamento e resposta subsequente; eventual incapacidade de sustentar a máxima e reação para baixo. Um candle verde grande, por si só, não constitui BC.
- **Sequência:** alta antecedente → BC candidato → AR (automatic reaction) ou lateralização → ST da região do BC ou continuação da alta. A reação pode variar em volume e amplitude.
- **Confirmação/enfraquecimento:** reação subsequente e reteste da região alta com demanda menos eficaz ajudam a sustentar a hipótese de clímax. Se a demanda continuar avançando e a alta preservar progresso, o rótulo de BC é enfraquecido/negado.
- **Invalidação/falsos positivos:** barra de rompimento com spread amplo e volume elevado que mantém progresso e aceitação; alta impulsiva em tendência saudável; pico isolado sem evidência de exaustão/resposta.
- **Obrigatório/opcional/indeterminado:** BC é frequente em esquemáticas clássicas, não necessário em toda distribuição. A tendência pode parar por perda gradual de amplitude/volume sem clímax.
- **Anti-double-counting:** se PSY e BC forem descritos por uma mesma perna ascendente ou mesma distribuição de volume, registrar o vínculo/variante da fonte; não computar como confirmações independentes.

### EV-WYK-MIC-004 — PSY (Preliminary Supply)

- `underlying_observation_id`: `OBS-WYK-PSY-<instrumento>-<janela>`.
- **Família/função:** primeiro sinal de oferta/contexto após alta.
- **Definição da escola:** primeira evidência importante de venda/oferta dentro de possível área de distribuição, após avanço pronunciado, que desacelera ou interrompe temporariamente a tendência de alta.
- **Pré-condições/localização:** movimento ascendente prévio; resposta significativa em região de máximas/extensão. Não é simplesmente uma resistência desenhada no gráfico.
- **Observáveis:** reação descendente ou perda de progresso; expansão relativa de spread/volume em barras de oferta; dificuldade de renovar máximas. Algumas fontes tratam PSY como reação de oferta e enquadram BC como elemento próximo ou contido no processo; outras apresentam PSY e BC como eventos sucessivos. Registrar a convenção usada.
- **Sequência:** alta → PSY candidato → BC/reações ou perda gradual de força → possível AR/ST. Não impor ordenação rígida quando a fonte descreve sobreposição.
- **Confirmação/enfraquecimento:** evidencia-se se a oferta passa a limitar avanços e a reação tem consequência estrutural. Enfraquece se a tendência retoma com novos máximos e progressão eficaz.
- **Invalidação/falsos positivos:** pullback normal em tendência de alta; resistência isolada sem resposta; divergência de volume sem alteração de preço/estrutura.
- **Obrigatório/opcional/indeterminado:** pode estar ausente ou obscurecido; não exige BC perfeito. `INDETERMINADO` quando não se consegue separar reação normal de oferta inicial.
- **Anti-double-counting:** PSY e BC podem compartilhar a mesma sequência/evento em determinadas convenções. Não contar automaticamente ambos como duas evidências.

### EV-WYK-MIC-005 — AR (Automatic Rally) na acumulação

- `underlying_observation_id`: `OBS-WYK-AR-UP-<instrumento>-<janela>`.
- **Família/função:** reação de preço após redução da pressão vendedora; ajuda a marcar limite superior inicial do TR.
- **Definição da escola:** rally que sucede SC quando a oferta intensa diminui, apoiado por compra e possível cobertura de posições vendidas; sua máxima contribui para a borda superior inicial da faixa.
- **Pré-condições/localização:** SC candidato e mínima/região de clímax previamente identificada. Sem evento de parada ou queda antecedente, “automatic” não é sustentado.
- **Observáveis:** afastamento ascendente da região do SC; amplitude, duração, fechamento, volume e progresso comparados à queda/clímax; ponto máximo da reação.
- **Sequência:** declínio/SC → redução de pressão de venda → AR → possível ST da região do SC ou lateralização/continuidade da queda.
- **Confirmação/enfraquecimento:** a reação define uma referência provisória quando se afasta de forma legível; um ST posterior mais fraco pode reforçar a delimitação do TR. AR não prova sozinho acumulação.
- **Invalidação/falsos positivos:** bounce curto sem clímax/parada; short covering ou notícia que não leva a estabilização; nova queda imediata com manutenção da pressão vendedora.
- **Obrigatório/opcional/indeterminado:** uma reação pode ser fraca ou substituída por lateralização; não exigir amplitude nem duração universais.
- **Anti-double-counting:** a mesma subida pode ser AR e um impulso de alta descrito genericamente; não contar os dois como sinais independentes.

### EV-WYK-MIC-006 — AR (Automatic Reaction) na distribuição

- `underlying_observation_id`: `OBS-WYK-AR-DOWN-<instrumento>-<janela>`.
- **Família/função:** reação descendente após redução da demanda; ajuda a marcar limite inferior inicial do TR.
- **Definição da escola:** queda após BC à medida que a demanda intensa diminui e a oferta continua; a mínima da reação ajuda a delimitar suporte inicial do TR de distribuição.
- **Pré-condições/localização:** alta antecedente e BC/PSY ou parada de alta candidato. A reação deve ser lida em relação ao pico que a precede.
- **Observáveis:** deslocamento descendente a partir da zona do BC; amplitude/spread, volume, fechamento e progressão comparados com o movimento ascendente.
- **Sequência:** alta/clímax → AR descendente → possível ST na região do BC ou lateralização; a extensão da reação depende da força residual da demanda e da oferta.
- **Confirmação/enfraquecimento:** estabelece uma referência inferior preliminar; a leitura de distribuição depende de testes e comportamento posterior, não da AR isolada. Continuação forte da alta enfraquece a hipótese.
- **Invalidação/falsos positivos:** pullback comum numa tendência de alta; recuo curto sem perda da eficácia da demanda; queda por evento externo que é integralmente recuperada.
- **Obrigatório/opcional/indeterminado:** a reação pode ser pequena ou substituída por lateralização; não exigir proporção fixa de retração.
- **Anti-double-counting:** não contar a mesma perna como AR e SOW se não houver distinção de contexto e função; SOW é uma classificação própria de fraqueza no TR.

### EV-WYK-MIC-007 — ST (Secondary Test) após SC

- `underlying_observation_id`: `OBS-WYK-ST-ACC-<instrumento>-<janela>`.
- **Família/função:** reteste de oferta na região do SC.
- **Definição da escola:** retorno à área do SC para avaliar se a oferta vendedora remanescente é menor que no clímax.
- **Pré-condições/localização:** SC candidato e referência de preço associada; normalmente ocorre após AR ou fase de reação/lateralização. Pode haver vários testes.
- **Observáveis:** aproximação à região do SC; menor fraqueza descendente, spread mais estreito e volume reduzido em relação ao SC são evidências típicas. Examinar profundidade da penetração, fechamento e reação.
- **Sequência:** SC → AR/lateralização → retorno à região do SC → reação ou perda dessa região. Testes repetidos podem ocorrer.
- **Confirmação/enfraquecimento:** menor pressão de venda e incapacidade de continuar abaixo do SC sustentam redução de oferta. Se o ST vai abaixo do SC e continua com oferta eficaz, novas mínimas ou consolidação prolongada permanecem possíveis.
- **Invalidação/falsos positivos:** reteste qualquer de suporte sem SC antecedente; toque na mesma faixa de preço sem comparação de esforço/resultado; queda com spread/volume crescentes.
- **Obrigatório/opcional/indeterminado:** múltiplos STs são possíveis, mas não há número obrigatório. `INDETERMINADO` se o SC não estiver suficientemente definido.
- **Anti-double-counting:** múltiplas barras no mesmo retorno são uma sequência de teste; não cada uma um ST distinto, salvo separação temporal/estrutural demonstrável.

### EV-WYK-MIC-008 — ST (Secondary Test) após BC

- `underlying_observation_id`: `OBS-WYK-ST-DIST-<instrumento>-<janela>`.
- **Família/função:** reteste da demanda na região do BC/resistência.
- **Definição da escola:** retorno à região do BC ou de testes relevantes para avaliar se a demanda ainda consegue sustentar/ultrapassar a resistência; a hipótese de topo exige evidência de que a oferta limita o avanço.
- **Pré-condições/localização:** BC ou máxima de referência após movimento de alta; reação/AR precedente ou estrutura de distribuição em formação.
- **Observáveis:** novo teste da resistência; volume e spread relativamente menores na aproximação, incapacidade de progredir ou resposta de venda. Pode assumir a forma de UT quando ultrapassa a resistência e falha rapidamente.
- **Sequência:** BC → AR/lateralização → ST na zona do BC → rejeição, falha ou continuação da alta. Um UT pode ser um tipo/manifestação do teste, não evidência independente automática.
- **Confirmação/enfraquecimento:** falha de demanda e reação descendente; evidência posterior de SOW ou fraqueza reforça a hipótese. Alta aceita acima da resistência com progresso consistente enfraquece/nega a classificação de teste falho.
- **Invalidação/falsos positivos:** simples reteste de topo em tendência de alta; candle com wick sem fechamento/continuação; volume baixo sem contexto ou comparação.
- **Obrigatório/opcional/indeterminado:** ST pode ser ausente ou ocorrer várias vezes; não exige UT.
- **Anti-double-counting:** se a tentativa acima da resistência é classificada como UT, registrar o ST e o UT sob a mesma observação subjacente ou como evento pai/variante; não duplicar confirmação.

### EV-WYK-MIC-009 — Spring / Shakeout terminal

- `underlying_observation_id`: `OBS-WYK-SPRING-<instrumento>-<janela>`.
- **Família/função:** teste de oferta abaixo do suporte de TR/base de acumulação candidata.
- **Definição da escola:** penetração abaixo de suporte previamente estabelecido, seguida por retorno à faixa; o aspecto decisivo é a quantidade/qualidade de oferta que aparece na excursão e como o preço responde a ela. Fontes especializadas distinguem Spring (penetração relativamente curta) de terminal shakeout (mais profundo), mas a fronteira não é uma medida universal transferível ao BTC.
- **Pré-condições/localização:** TR/base e suporte delimitados antes do evento; hipótese de acumulação ou contexto de teste de oferta. Um low isolado sem faixa anterior não atende à pré-condição.
- **Observáveis:** mínima abaixo do suporte, recuperação e fechamento de volta dentro do TR conforme a convenção temporal escolhida; amplitude da excursão; volume relativo; spread; velocidade/qualidade do retorno; resposta/teste subsequente.
- **Sequência:** TR e suporte observáveis → penetração abaixo → retorno para dentro → possível Test/ST de oferta → eventual força posterior (a ser conectada à ponte PH-02.4, não desenvolvida aqui). A presença/ausência de teste deve ser registrada.
- **Confirmação/enfraquecimento:** retorno à faixa caracteriza a excursão como candidata; menor oferta no teste subsequente e preservação da faixa reforçam a hipótese de absorção. Um Spring não é confirmado apenas pelo pavio abaixo do suporte.
- **Invalidação/falsos positivos:** fechamento/aceitação abaixo do suporte e continuidade descendente; ruptura sem recuperação; varredura de mínima sem TR validado; gap/liquidação ou outlier de feed. Se o preço permanece abaixo e faz novo progresso descendente, classificar como falha/rompimento, não Spring confirmado.
- **Obrigatório/opcional/indeterminado:** opcional. As esquemáticas de acumulação incluem variantes sem Spring; teste de oferta pode ocorrer em ponto mais alto do TR. A taxonomia numérica de springs de algumas fontes não é universal e não deve virar regra BTC sem teste.
- **Anti-double-counting:** `Spring`, `shakeout` e “liquidity sweep” podem descrever partes do mesmo movimento, mas não são equivalentes conceituais. Guardar uma observação bruta e registrar os rótulos/semelhanças separadamente.

### EV-WYK-MIC-010 — Test (teste de oferta/demanda)

- `underlying_observation_id`: `OBS-WYK-TEST-<instrumento>-<janela>`.
- **Família/função:** verificação recorrente da oferta/demanda em nível ou ponto estrutural relevante.
- **Definição da escola:** avaliação da quantidade/eficácia de oferta ou demanda que aparece quando o mercado revisita uma área; pode ocorrer ao longo do TR e em pontos importantes de uma tendência. Spring pode ser seguido por um ou mais Tests, mas o termo não é exclusivo do pós-Spring.
- **Pré-condições/localização:** referência testada identificada (SC, suporte, Spring, resistência, impulso/SOS ou nível estrutural); movimento antecedente para comparação. Sem referência, não existe teste definido.
- **Observáveis:** esforço/resultado na aproximação e no contato; volume relativo; amplitude/spread; profundidade; fechamento; duração e resposta subsequente. Um teste bem-sucedido de oferta em contexto de acumulação pode mostrar menor oferta, menor amplitude e volume reduzido; isso não é regra unilateral para todos os contextos.
- **Sequência:** definir o nível/ação testada → aproximação/reteste → observar oferta/demanda → registrar reação/continuidade → classificar sucesso, falha ou dúvida.
- **Confirmação/enfraquecimento:** sucesso é contextual: menor oferta pode sustentar uma hipótese de alta; persistência de oferta ou incapacidade de sustentar a área pode negá-la. Teste em resistência exige leitura correspondente da demanda, não aplicar mecanicamente a mesma direção.
- **Invalidação/falsos positivos:** chamar todo pullback de Test; usar volume menor sem uma referência anterior; atribuir sucesso antes da reação; tomar um teste sem consequência como sinal de direção.
- **Obrigatório/opcional/indeterminado:** função analítica ampla, mas não é evento obrigatório em toda fase. `INDETERMINADO` se a referência ou comparação de esforço for insuficiente.
- **Anti-double-counting:** ST é uma classe de teste secundário com contexto específico. Se um ST também é contado como Test, registrar relação hierárquica, não duas confirmações independentes.

### EV-WYK-MIC-011 — UT (Upthrust)

- `underlying_observation_id`: `OBS-WYK-UT-<instrumento>-<janela>`.
- **Família/função:** falha de sustentação acima de resistência/supply previamente identificada no TR.
- **Definição da escola:** movimento acima de nível de oferta/resistência anterior que não se sustenta e reage prontamente para voltar abaixo; em certas fontes, pode ser uma modalidade de ST na distribuição.
- **Pré-condições/localização:** resistência/limite superior do TR delimitado antes; contexto de teste de demanda. Não basta escolher uma máxima depois da ocorrência.
- **Observáveis:** penetração acima da resistência; fechamento de volta abaixo/na faixa conforme critério adotado; reação rápida; volume e spread comparados com o avanço e a reação. Algumas fontes descrevem spread relativamente estreito diante de volume maior como esforço sem progresso.
- **Sequência:** TR/distribuição candidata → tentativa de ultrapassagem → falha em sustentar → retorno/reação → resposta posterior para confirmar, negar ou manter dúvida.
- **Confirmação/enfraquecimento:** promptidão e qualidade da reação, com oferta/baixa demanda, apoiam o UT; continuação acima e aceitação da antiga resistência enfraquecem/invalidam a hipótese.
- **Invalidação/falsos positivos:** wick acima de qualquer topo; rompimento que permanece aceito acima da faixa; toque sem retorno; ausência de resistência/trading range prévio.
- **Obrigatório/opcional/indeterminado:** não é obrigatório em distribuição; há esquemáticas sem UT/UTAD e a fraqueza pode aparecer por SOW/LPSY. Um UT pode se formar abaixo da máxima do BC se a demanda estiver fraca, segundo variante didática; exige identificação explícita dessa referência.
- **Anti-double-counting:** UT pode coincidir com ST, falha de breakout e sweep de máxima; não somar esses rótulos para a mesma excursão.

### EV-WYK-MIC-012 — UTAD (Upthrust After Distribution)

- `underlying_observation_id`: `OBS-WYK-UTAD-<instrumento>-<janela>`.
- **Família/função:** teste tardio de demanda acima da resistência em contexto de distribuição.
- **Definição da escola:** teste especial nas etapas tardias do TR de distribuição, com saída acima da resistência e retorno; procura avaliar a demanda nova após a tentativa de breakout. É uma variante específica, não mero nome alternativo para qualquer UT.
- **Pré-condições/localização:** hipótese de distribuição apoiada pelo contexto e desenvolvimento do TR; resistência previamente observável; o teste ocorre em estágio tardio da estrutura, não apenas em qualquer máxima local.
- **Observáveis:** penetração acima da resistência; relação entre volume e progresso/spread; retorno para a faixa; reação e eventual SOW/continuação descendente. Algumas fontes usam comparação do volume e do spread de forma relativa, não limiar absoluto.
- **Sequência:** distribuição em desenvolvimento → teste/estrutura prévia → excursão acima de resistência em estágio tardio → falha/retorno → resposta de oferta. Sem o contexto e a sequência, classificar apenas a observação de breakout falho.
- **Confirmação/enfraquecimento:** retorno e falha da demanda fortalecem a leitura; SOW posterior pode reforçar a interpretação. Aceitação acima da resistência e continuação da tendência de alta negam a hipótese de UTAD.
- **Invalidação/falsos positivos:** todo sweep high, qualquer UT, qualquer fakeout ou rompimento acima de uma máxima sem distribuição contextual. Evitar nomear UTAD retrospectivamente apenas porque o preço caiu depois.
- **Obrigatório/opcional/indeterminado:** explicitamente não obrigatório; as próprias variantes de esquemática de distribuição incluem forma sem UTAD. `INDETERMINADO` se a hipótese de distribuição só existir por hindsight.
- **Anti-double-counting:** UTAD é classificação contextual específica de uma excursão que também pode ser rotulada como UT/falha de rompimento; contar uma observação e documentar a especialização do rótulo.

### EV-WYK-MIC-013 — SOS (Sign of Strength)

- `underlying_observation_id`: `OBS-WYK-SOS-<instrumento>-<janela>`.
- **Família/função:** ação de força que evidencia maior eficácia da demanda.
- **Definição da escola:** avanço de preço com spread/amplitude crescente e volume relativamente elevado, mostrando progresso ascendente; frequentemente ultrapassa a área de resistência/Creek do TR.
- **Pré-condições/localização:** TR ou resistência/supply relevante identificada para a interpretação clássica de rompimento/jump. O termo também exige que a ação seja comparada ao comportamento antecedente.
- **Observáveis:** avanço líquido; spread mais amplo; volume relativamente superior ao das reações/avanços prévios; fechamento e capacidade de manter o progresso; penetração/aceitação acima da resistência quando o rótulo de jump for usado.
- **Sequência:** faixa/pressão de oferta → impulso ascendente → avaliar reação subsequente. Se a reação mantém menor spread/volume e sustenta a área, a hipótese de força ganha apoio; se há oferta intensa e retorno imediato à faixa, o impulso pode não ser SOS válido.
- **Confirmação/enfraquecimento:** reação posterior com menor oferta, LPS e/ou BU que preserva a antiga resistência como suporte podem sustentar a força. A resposta deve ser observada antes de tratar um movimento candidato como mudança de caráter consolidada.
- **Invalidação/falsos positivos:** candle de alta isolado; rompimento por notícia sem follow-through; aumento de volume sem progresso; reação subsequente ampla/volumosa que devolve o movimento ao TR.
- **Obrigatório/opcional/indeterminado:** SOS é evento importante na esquemática de força, mas não implica que toda fase anterior tenha Spring. Não definir limiar fixo de volume ou spread.
- **Anti-double-counting:** “Jump/Crossing the Creek” pode ser outro nome para a mesma ação SOS; compartilhar `underlying_observation_id`. Não somar SOS + JAC como dois confirmadores.

### EV-WYK-MIC-014 — SOW (Sign of Weakness)

- `underlying_observation_id`: `OBS-WYK-SOW-<instrumento>-<janela>`.
- **Família/função:** ação de fraqueza que evidencia maior eficácia da oferta.
- **Definição da escola:** movimento descendente até ou ligeiramente além da borda inferior do TR, normalmente com aumento de spread e volume. Sua leitura pode depender da reação/rally subsequente.
- **Pré-condições/localização:** suporte/base do TR anteriormente delimitado; contexto de distribuição ou enfraquecimento de uma faixa. A observação abaixo do suporte não é suficiente isoladamente.
- **Observáveis:** deslocamento e fechamento descendentes; spread/amplitude e volume relativos; progresso abaixo/até o suporte; aceitação, reentrada e comportamento do rally posterior.
- **Sequência:** TR → movimento de perda de suporte/SOW candidato → rally subsequente → avaliar a qualidade da demanda. Rally com spread/volume reduzidos e topo mais baixo apoia confirmação; rally forte pode negar ou deixar o evento em dúvida.
- **Confirmação/enfraquecimento:** a resposta subsequente é elemento crítico em fontes especializadas: a forma como o preço reage importa mais do que apenas a distância do rally. Demanda fraca no rally posterior confirma melhor a perda de força; demanda forte pode negar ou suspender a leitura.
- **Invalidação/falsos positivos:** wick abaixo do suporte; breakdown rapidamente recuperado com aceitação dentro da faixa; volume alto mas sem progresso; queda por evento singular sem continuidade.
- **Obrigatório/opcional/indeterminado:** pode ocorrer sem UT/UTAD; SOW seguido por LPSY é uma variante descrita. `INDETERMINADO` se a resposta posterior ainda não ocorreu.
- **Anti-double-counting:** SOW e quebra de suporte são geralmente a mesma observação; manter um único ID e usar os termos conforme a definição adotada.

### EV-WYK-MIC-015 — LPS (Last Point of Support)

- `underlying_observation_id`: `OBS-WYK-LPS-<instrumento>-<janela>`.
- **Família/função:** reação/pullback posterior a um SOS, em que a oferta mostra menor eficácia.
- **Definição da escola:** ponto baixo de uma reação após SOS; pode ocorrer junto ao retorno à antiga resistência/área superada, com spread mais estreito e volume menor que no impulso anterior.
- **Pré-condições/localização:** SOS/avanço de força candidato ou confirmado e área de suporte de referência (frequentemente antiga resistência/Creek). Sem o avanço antecedente, não atribuir LPS.
- **Observáveis:** retração; amplitude/spread; volume relativo ao impulso SOS; posição da mínima; qualidade da reação para cima; preservação ou perda da zona que deveria sustentar.
- **Sequência:** SOS → reação/pullback → possível LPS → reação subsequente. Pode haver mais de um LPS em alguns gráficos; não exigir singularidade literal.
- **Confirmação/enfraquecimento:** reação com menor spread/volume e pouca oferta, seguida por recuperação/progresso, sustenta o LPS. Recuo amplo, volumoso e com forte oferta cancela a probabilidade de o impulso anterior ter sido SOS válido segundo a referência WSMI; o mercado pode permanecer no TR e testar mais.
- **Invalidação/falsos positivos:** todo pullback após candle verde; recuo que perde e aceita abaixo da antiga resistência; volume baixo sem reação posterior; mínimo criado sem SOS antecedente.
- **Obrigatório/opcional/indeterminado:** pode haver vários LPS ou nenhum identificado; não há distância fixa de retração.
- **Anti-double-counting:** LPS e BU/BUEC podem ser o mesmo pullback pós-SOS; registrar um evento subjacente, indicando a relação entre os termos.

### EV-WYK-MIC-016 — LPSY (Last Point of Supply)

- `underlying_observation_id`: `OBS-WYK-LPSY-<instrumento>-<janela>`.
- **Família/função:** rally fraco após SOW/teste de suporte, mostrando dificuldade da demanda em avançar.
- **Definição da escola:** reação ascendente de baixa eficácia após SOW; frequentemente estreita, com volume reduzido e topo mais baixo, indicando ausência relativa de demanda e/ou presença de oferta.
- **Pré-condições/localização:** SOW candidato/confirmado e reação posterior; suporte perdido ou zona de resistência/área de oferta relevante. Não classificar rally fraco sem SOW ou referência contextual como LPSY.
- **Observáveis:** amplitude/spread reduzidos e volume menor no rally em relação à queda/SOW; incapacidade de recuperar nível perdido; topo mais baixo quando comparável; posterior retomada da pressão vendedora.
- **Sequência:** distribuição/TR → SOW → rally de teste → LPSY candidato → nova resposta descendente ou permanência em dúvida.
- **Confirmação/enfraquecimento:** rally posterior com demanda relativa fraca (spread e volume diminuindo) e incapacidade de recuperar área importante confirma melhor a hipótese de SOW/LPSY. Rally amplo, volumoso e progressivo pode negar o SOW anterior e deixar o LPSY em dúvida.
- **Invalidação/falsos positivos:** qualquer lower high; pullback curto sem SOW; rally fraco por baixa liquidez/horário sem contexto de distribuição; retomada forte acima da área perdida.
- **Obrigatório/opcional/indeterminado:** pode ser o principal evento de fraqueza quando não há UT/UTAD; não exige UT. `INDETERMINADO` enquanto o rally não tiver sido concluído/avaliado.
- **Anti-double-counting:** se o rally é simultaneamente reteste do suporte rompido e LPSY, é uma observação; separar a função de reteste do rótulo Wyckoff sem dupla contagem.

### EV-WYK-MIC-017 — BU/BUEC (Back-Up / Back-Up to the Edge of the Creek)

- `underlying_observation_id`: `OBS-WYK-BU-<instrumento>-<janela>`.
- **Família/função:** reteste/reação após avanço acima da resistência/Creek.
- **Definição da escola:** recuo que sucede um jump/SOS; pode representar realização de curto prazo e teste de oferta em torno da antiga resistência. O BUEC é uma forma de back-up à borda do Creek; o suporte pode se formar acima da zona, e o movimento pode assumir várias formas, inclusive pullback simples ou novo TR em nível superior.
- **Pré-condições/localização:** avanço/SOS ou jump sobre resistência previamente identificada; zona do Creek/antiga resistência registrada antes do reteste.
- **Observáveis:** recuo em direção à antiga resistência; esforço/volume e spread do pullback; ponto onde a reação para; reação posterior; sustentação acima/na zona ou reentrada no TR antigo.
- **Sequência:** jump/SOS → back-up/reação → teste de oferta na zona superada → suporte/reação ou falha/retorno ao TR. A zona não precisa ser um preço exato nem o recuo tocar uma linha geométrica única.
- **Confirmação/enfraquecimento:** recuo com menor spread/volume e recuperação a partir da antiga resistência apoiam a leitura de teste de oferta reduzida. Retorno e aceitação dentro do antigo TR, ou oferta crescente no pullback, enfraquecem/invalidam a hipótese de suporte pós-jump.
- **Invalidação/falsos positivos:** pullback sem SOS/jump prévio; reteste que perde a zona e não recupera; preço em novo range sem vínculo demonstrável com Creek/resistência anterior.
- **Obrigatório/opcional/indeterminado:** comum em esquemáticas, mas não obrigatório. Pode haver mais de uma reação ou consolidação superior.
- **Anti-double-counting:** quando o mesmo recuo constitui LPS e BU/BUEC, compartilhar `underlying_observation_id`; a coincidência terminológica não prova evidência independente.

## 5. Matriz comparativa de distinções críticas

| Conceitos | Relação operacional | Diferença que preserva a classificação | Erro a evitar |
|---|---|---|---|
| PS × SC | Relacionados na fase de parada após baixa, mas não idênticos em todas as convenções. | PS é sinal inicial de suporte; SC é clímax de venda após declínio desenvolvido, normalmente com expansão extrema de spread/volume. Algumas fontes do instituto usam linguagem mais próxima; registrar a fonte adotada. | Transformar qualquer primeira reação em SC. |
| PSY × BC | Relacionados na parada após alta; algumas fontes descrevem sobreposição/BC dentro da área PSY. | PSY é primeira evidência de oferta; BC é culminação de compra urgente/intensa. | Contar a mesma perna como duas provas independentes. |
| AR-up × AR-down | Mesma abreviação histórica, funções opostas e contextos distintos. | AR-up é rally após SC; AR-down é reação após BC. | Aplicar uma direção única ao rótulo AR sem informar variante. |
| ST × Test | ST é uma espécie/contexto particular de reteste; Test é categoria mais ampla. | ST testa área do SC/BC; Test pode testar oferta/demanda em outros pontos do TR e da tendência. | Chamar todo pullback ou candle de baixo volume de ST. |
| Spring × sweep/raid | Pode haver semelhança observacional, mas não equivalência. | Spring exige suporte de TR identificado, penetração abaixo e retorno à faixa, seguido de leitura da oferta/teste. | Rotular qualquer stop run/wick como Spring. |
| Spring × terminal shakeout × ordinary shakeout | Família relacionada de movimentos abaixo de suporte. | Algumas fontes reservam Spring para penetração curta, terminal shakeout para excursão mais profunda no fim da base e ordinary shakeout para thrust corretivo dentro de tendência de alta. Critérios quantitativos não são universais. | Transferir distâncias em pontos de ações para BTC. |
| UT × UTAD | UT é falha acima da resistência; UTAD é forma específica tardia em distribuição. | UT pode ser ST; UTAD exige contexto/estágio de distribuição e teste de demanda após breakout. | Chamar todo sweep high de UTAD. |
| SOS × Jump the Creek | Frequentemente duas descrições do mesmo movimento. | SOS descreve força/preço-volume; Jump/Crossing descreve a travessia de área de oferta/Creek. | Contar dois eventos independentes. |
| SOW × breakdown | Frequentemente observação compartilhada, mas SOW exige leitura de eficácia da oferta e resposta. | A perda do limite é observável; SOW é rótulo contextual de fraqueza, muitas vezes avaliado pela reação seguinte. | Confirmar SOW só pelo wick abaixo do suporte. |
| LPS × BU/BUEC | Podem se sobrepor no mesmo pullback após SOS. | LPS destaca o mínimo/reação de suporte; BU/BUEC destaca o back-up e teste da antiga resistência/Creek. | Somar os dois como confirmações distintas. |
| LPSY × lower high | Podem ser visualmente parecidos. | LPSY requer SOW/apoio de fraqueza antecedente e rally fraco comparado ao SOW. | Chamar todo topo mais baixo de LPSY. |

## 6. Taxonomia de estados e regras de classificação

| Estado | Critério para eventos deste dossiê |
|---|---|
| `CANDIDATO` | Observação inicial parece compatível, mas pré-condição/contexto ou resposta posterior ainda não foram verificados. |
| `EM_FORMACAO` | Pré-condições existem e o evento está em desenvolvimento; a regra de confirmação ainda não foi satisfeita. |
| `CONFIRMADO` | Todos os critérios necessários descritos na ficha foram observados sem usar informação futura; registre timestamp de confirmação. |
| `NAO_CONFIRMADO` | Janela de avaliação terminou sem confirmação, mas sem ocorrência de invalidante inequívoco; conservar a observação para auditoria. |
| `INVALIDADO` | A observação contradiz critério necessário, por exemplo aceitação e continuação abaixo do suporte para Spring candidato, ou aceitação acima da resistência para UT/UTAD candidato. |
| `INDETERMINADO` | Dados ausentes/incomparáveis, referência instável, fonte/definição divergente ou contexto insuficiente impedem classificação reproduzível. |

**Regra fail-closed:** quando a pré-condição central não existe, não preencher por interpretação retrospectiva. Registrar observação bruta e usar `NAO_CLASSIFICAR`/`INDETERMINADO`. Se a janela de confirmação ainda não ocorreu, manter `EM_FORMACAO` ou `CANDIDATO`.

### 6.1 Estados de espera macro e bloqueio micro — aplicação nesta fase

Este dossiê não reescreve a decisão macro de DOC-WYCKOFF-01. Para leitura de evento micro:

- `AGUARDAR_BORDA`: preço se aproxima de suporte/resistência sem teste/reação legível.
- `AGUARDAR_RESOLUCAO`: tentativa de Spring/UT/breakout ou retorno à faixa ainda não resolvido.
- `AGUARDAR_RETESTE`: a hipótese depende de reação posterior (ST/Test, rally após SOW, LPS/BU) que ainda não ocorreu.
- `BLOQUEAR_MICRO`: o sinal está no centro do TR, em chop, sem nível estrutural anterior ou sem sequência/confirmação mínima definida.
- `NAO_CLASSIFICAR`: evento visualmente parecido, mas sem pré-condições suficientes, dados comparáveis ou definição não ambígua.
- `SEM_LEITURA_OPERACIONAL`: referência ou limites de TR são instáveis, ou feed/volume não permite comparação.

A conclusão desta fase não libera entrada, não determina direção macro, não valida setup e não substitui a futura ponte PH-02.4.

## 7. Aplicabilidade a BTC e protocolo de dados

Os materiais metodológicos centrais utilizados são explicados em gráficos de ações. A transposição a BTC requer validação independente e deve preservar as variáveis que tornam a comparação possível.

1. **Instrumento:** especificar BTC spot ou contrato perpétuo/futuro, par, exchange e contrato. Não misturar sem registrar transformação.
2. **Preço:** declarar last/mark/index, OHLC e política de agregação/resolução temporal. Um wick do index pode diferir do last de uma exchange.
3. **Volume:** definir BTC/base ou quote, contratos, lado/agressor quando disponível, venue e cobertura. Volume de uma exchange não representa automaticamente todo o mercado.
4. **Baseline relativo:** registrar a janela de referência usada para “alto/baixo” volume e spread. Não há limiar universal estabelecido aqui.
5. **Fragmentação:** se duas fontes discordarem materialmente ou tiverem lacunas, separar os resultados por venue ou marcar indeterminado; não tirar média sem metodologia.
6. **Derivativos:** OI, funding, basis, liquidações, delta/CVD e livro podem complementar a hipótese, mas não substituem o esforço/resultado de volume/preço Wyckoff. Cada uma é uma camada adicional com fonte e hipótese próprias.
7. **Tempo:** utilizar timestamp e timezone explícitos. Como BTC negocia 24/7, não transferir automaticamente horários de sessão de ações/FX.
8. **Sem hindsight:** definir referência, janela de confirmação e evento final por timestamp; não mover suporte/resistência para fazer o padrão caber.

## 8. Hipóteses falsificáveis para estudo posterior

As seguintes hipóteses são **propostas de pesquisa**, não resultados nem regras homologadas:

| ID | Hipótese | Variáveis | Evidência que apoiaria | Evidência que enfraqueceria/refutaria | Estado |
|---|---|---|---|---|---|
| H-WYK-MIC-001 | Exigir TR/suporte previamente delimitado reduz a classificação falsa de Spring em relação a rotular qualquer penetração de mínima. | Existência/estabilidade do TR; penetração; retorno; reação/teste. | Melhor concordância entre avaliadores e menor taxa de falsos positivos fora da amostra. | Classificação não melhora ou depende de redesenho retrospectivo. | `HIPÓTESE — NÃO TESTADA` |
| H-WYK-MIC-002 | A reação subsequente adiciona informação para distinguir SC/BC candidatos de barras isoladas de volume elevado. | Spread, volume relativo, fechamento, distância/tempo de reação e testes. | A classificação com resposta posterior supera baseline de candle isolado. | Sem ganho fora da amostra ou instável entre venues. | `HIPÓTESE — NÃO TESTADA` |
| H-WYK-MIC-003 | ST/Test com menor esforço e menor progresso contra a hipótese anterior são mais reprodutíveis quando a referência estrutural é pré-definida. | Nível, spread, volume, penetração, fechamento e reação. | Maior concordância interavaliadores e desempenho robusto por venue. | Divergência persistente entre analistas ou ausência de estabilidade. | `HIPÓTESE — NÃO TESTADA` |
| H-WYK-MIC-004 | Avaliar SOW junto com a qualidade do rally posterior reduz falsos rótulos de breakdown. | Perda do suporte, spread/volume, aceitação, retorno, força do rally e topo. | Menos falsos positivos do que classificar somente pelo candle de quebra. | O rally não adiciona informação ou degrada resultados em amostras distintas. | `HIPÓTESE — NÃO TESTADA` |
| H-WYK-MIC-005 | Agrupar SOS/JAC e LPS/BU por observação subjacente reduz double-counting sem perder informação distinta. | IDs de observação, rótulos, correlações e explicação incremental. | Menos duplicação sem reduzir a capacidade descritiva/explicativa. | A separação agrega informação independente demonstrável. | `HIPÓTESE — NÃO TESTADA` |

**Pré-registro necessário antes de qualquer teste:** venue/instrumento, período, granularidade, referência estrutural, baseline relativa de spread/volume, janela do evento, regra de confirmação/invalidação, regras de missing data, período de treino/validação/OOS e métricas. Nada disso foi executado nesta etapa.

## 9. Limitações e revisão adversarial preliminar

1. **Discricionariedade na delimitação do TR:** suporte, resistência e Creek podem variar entre analistas. O nível deve ser registrado antes do evento, com regra de construção e histórico de revisão.
2. **Terminologia não perfeitamente uniforme:** PS versus SC e PSY versus BC podem ter sobreposição em material de ensino; registrar a proveniência e não forçar taxonomia única.
3. **Clímax exige antecedente:** expansão de volume/spread isolada não define SC/BC sem tendência precedente e resposta compatível.
4. **Reteste exige referência:** toque em preço anterior não é ST/Test sem evento ou zona que esteja sendo avaliada.
5. **Spring/UT têm geometria incompleta:** o retorno à faixa e a resposta são cruciais. O mesmo padrão aparente pode ser ruptura genuína ou excursão falha.
6. **UTAD é rótulo contextual:** sua identificação retrospectiva é risco importante. Registrar estágio e estrutura anteriores à excursão.
7. **Volume BTC por venue:** fragmentação, diferença entre spot/perp, contratos e feeds podem inverter a leitura de esforço/resultado.
8. **Eventos compostos:** SOS/JAC, LPS/BU e ST/Test podem compartilhar a mesma observação; matriz de dependência e IDs são obrigatórios.
9. **Sem simetria universal:** eventos de acumulação e distribuição compartilham estrutura geral, mas critérios e respostas não devem ser simplesmente espelhados.
10. **Sem causalidade comprovada:** os termos “absorção”, “oferta” e “demanda” descrevem interpretação agregada do preço/volume; não comprovam identidade/intenções de instituições.
11. **Sem edge:** nenhum evento foi backtestado, replayado, quantificado em OOS ou validado em BTC nesta entrega.

### 9.1 Casos adversariais mínimos

| Observação | Classificação inicial segura | O que impede o rótulo mais forte |
|---|---|---|
| BTC imprime grande candle de baixa e volume extremo após movimento curto, sem tendência antecedente ou reação. | Barra de esforço/resultado anômala; evento indeterminado. | Pré-condição e sequência de SC ausentes. |
| Preço toca antiga mínima e sobe alguns ticks. | Reação local. | Sem TR/suporte válido, não há Spring nem ST. |
| Preço rompe suporte com fechamento abaixo e segue produzindo novos mínimos. | Ruptura/continuação de baixa. | Não houve retorno à faixa exigido para Spring candidato. |
| Preço ultrapassa máxima intradiária e volta, mas não existe TR de distribuição delimitado. | Excursão/falha de rompimento observável. | Contexto de UT/UTAD não demonstrado. |
| Rally apresenta spread e volume baixos após queda, mas não houve SOW nem suporte perdido. | Pullback fraco. | Pré-condição para LPSY ausente. |
| Candle de alta amplo rompe resistência com volume e mantém aceitação. | Expansão/jump candidato; direção a avaliar no contexto. | Não chamar UT se não falhou em sustentar. |
| Rally amplo após SOW candidato recupera a antiga faixa com demanda forte. | SOW negado ou em dúvida; reavaliar contexto. | A resposta posterior não confirma fraqueza. |
| Pullback pós-SOS é estreito e de baixo volume, toca antiga resistência e recupera. | Uma reação pode ser descrita como LPS e BU/BUEC relacionado. | Não criar duas confirmações independentes para a mesma perna. |
| Volume spot reduz e perp aumenta, ou feeds discordam. | Evento de preço pode ser descrito; interpretação de esforço fica indeterminada. | Comparabilidade de volume insuficiente. |

## 10. Fontes e rastreabilidade

**SRC-WYK-MIC-001 — Wyckoff Analytics, “Wyckoff Method: Real Rules of the Game”.**
- URL: https://www.wyckoffanalytics.com/wyckoff-method/
- Tipo: fonte especializada de ensino da metodologia.
- Acesso: 2026-12-24.
- Sustenta: definições de PS, SC, AR, ST, Test, Spring/shakeout, SOS, LPS, BU, PSY, BC, SOW, LPSY e UTAD; esquemáticas de acumulação/distribuição; optionalidade de Spring/UTAD e sequências não rígidas.
- Limite: didático, majoritariamente ilustrado com ações; não fornece limiares universais, validação BTC ou resultado estatístico dos eventos.

**SRC-WYK-MIC-002 — Wyckoff Stock Market Institute, “Wyckoff Glossary”.**
- URL: https://wyckoffsmi.com/wyckoff-glossery/
- Tipo: glossário de uma escola especializada em Wyckoff; página inclui definições atribuídas ao seu material educacional. Parte do conteúdo é creditada a Todd Butterfield (10-06-2022) em página de lição correlata: https://wyckoffsmi.com/lessons/glossary-3-2/.
- Acesso: 2026-12-24.
- Sustenta: definições complementares de PS, SC, AR, ST, SOS, SOW e LPSY; ênfase em avaliar o rally subsequente para confirmar/negar SOW; nuances de Spring, terminal shakeout e ordinary shakeout; LPS com diminuição relativa de spread/volume.
- Limite: material didático da própria escola; algumas classificações e subdivisões (por exemplo, Spring #1/#2/#3) são específicas dessa formulação e não devem ser universalizadas.

**SRC-WYK-MIC-003 — StockCharts ChartSchool, “The Wyckoff Method: A Tutorial”.**
- URL: https://chartschool.stockcharts.com/table-of-contents/market-analysis/wyckoff-analysis-articles/the-wyckoff-method-a-tutorial
- Tipo: tutorial especializado de análise técnica. A página atribui parte relevante do conteúdo metodológico à equipe Wyckoff Analytics e informa foco em ações.
- Acesso: 2026-12-24.
- Sustenta: descrições das fases/eventos, relação Spring–Test–SOS, ST, UT, SOW, LPSY e optionalidade de Spring/UTAD.
- Limite: não é confirmação plenamente independente de SRC-WYK-MIC-001, pois o conteúdo é compartilhado/atribuído à mesma equipe em parte relevante. Não é evidência empírica de BTC.

**SRC-BTC-MIC-001 — S&P Global, “A dive into liquidity demographics for crypto asset trading”.**
- URL: https://www.spglobal.com/en/research-insights/special-reports/liquidity-demographics-for-crypto-asset-trading
- Acesso: 2026-12-24.
- Tipo: pesquisa de mercado sobre liquidez/fragmentação cripto.
- Sustenta apenas a cautela de não tratar uma única venue como mercado completo; não valida evento Wyckoff.

**SRC-BTC-MIC-002 — Jeon, Y.; Samarbakhsh, L.; Hewitt, K. “Fragmentation in the Bitcoin market: Evidence from multiple coexisting order books”. Finance Research Letters, 2021, artigo 101654. DOI: 10.1016/j.frl.2020.101654.**
- URL: https://www.sciencedirect.com/science/article/pii/S1544612320301136
- Acesso: 2026-12-24.
- Tipo: estudo acadêmico de microestrutura; dados históricos de múltiplos livros de ofertas.
- Sustenta a cautela metodológica sobre fragmentação entre order books. Período amostral histórico; não representa necessariamente a configuração atual de todas as venues e não testa os eventos deste documento.

### 10.1 Independência das fontes

- SRC-WYK-MIC-001 e SRC-WYK-MIC-003 não são contadas como fontes plenamente independentes, pois o tutorial StockCharts identifica conteúdo metodológico compartilhado/atribuído à equipe Wyckoff Analytics.
- SRC-WYK-MIC-002 é uma apresentação distinta de uma escola especializada, mas continua sendo material didático, não uma validação estatística independente.
- As fontes de liquidez BTC sustentam apenas limitações de dados, não a validade preditiva dos conceitos Wyckoff.

## 11. Checklist documental PH-02.3

- [x] Eventos micro relevantes mapeados em fichas com pré-condições, localização, observáveis e sequência.
- [x] Confirmação, enfraquecimento, invalidação e falsos positivos registrados.
- [x] Eventos opcionais não foram transformados em requisitos obrigatórios.
- [x] ST foi separado da família ampla Test.
- [x] Spring não foi equiparado a sweep/raid; UTAD não foi equiparado a qualquer sweep high.
- [x] PS/SC e PSY/BC com sobreposições terminológicas foram sinalizados.
- [x] SOS/JAC, SOW/breakdown e LPS/BU foram tratados com anti-double-counting.
- [x] Estados indeterminados e bloqueios micro são possíveis sem forçar classificação.
- [x] Aplicabilidade BTC e limitações de volume/venue estão explícitas.
- [x] Hipóteses de pesquisa estão marcadas como não testadas.
- [x] Nenhum setup, ponte macro-micro ou instrução de execução foi antecipado.
- [x] Fontes, dependências, denylist e próximo passo estão registrados.

**Estado da fase:** `DOC-WYCKOFF-02 = READY_FOR_REVIEW`. A subetapa PH-02.3 possui cobertura documental proposta para revisão, mas PH-02 permanece `IN_PROGRESS`, o usuário ainda não homologou este documento, e a ponte PH-02.4 não foi iniciada.

## 12. Próximo passo exato

PH-02.4 — produzir a ponte MACRO → INTERMEDIÁRIO → MICRO: para cada contexto macro já classificado em `DOC-WYCKOFF-01`, identificar eventos micro possíveis/esperados/dispensáveis, pré-condições, sequência mínima, condições que fortalecem/enfraquecem/invalidam a hipótese, estados de espera e bloqueio, e eventos que são apenas ruído local. Preservar diferenças entre acumulação, distribuição, reacumulação, redistribuição, tendência e TR sem rótulo; não introduzir setups.