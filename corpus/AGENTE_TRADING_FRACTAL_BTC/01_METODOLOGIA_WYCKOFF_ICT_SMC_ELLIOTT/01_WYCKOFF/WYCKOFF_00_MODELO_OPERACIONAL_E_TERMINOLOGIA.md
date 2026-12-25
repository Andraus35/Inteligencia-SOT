---
document_id: DOC-WYCKOFF-00
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-02
version: 1.0
created_at: 2026-12-24T19:10:00-04:00
status: READY_FOR_REVIEW
epistemic_status: EXTERNAL
owner: ChatGPT research
purpose: Registrar o modelo operacional e o vocabulário Wyckoff que alteram a leitura de regime, oferta/demanda, esforço/resultado, trading ranges, eventos, sequência, confirmação e invalidação, sem conteúdo histórico ou biográfico.
dependencies: [DOC-COMMON-01, DOC-COMMON-02, DOC-COMMON-03, DOC-COMMON-04]
required_inputs: [PROTOCOLO_DE_PESQUISA_MACRO_MICRO.md v3.0, TEMPLATE_DOSSIE_ESCOLA.md v3.0, TEMPLATE_EVENTO_E_TAXONOMIA.md v3.0, TEMPLATE_SETUP_E_INVALIDACAO.md v3.0]
not_consulted_by_design: [SOT/Bot repositories and internal files, REGISTRO_OFICIAL_REPOSITORIOS_REFERENCIA.md, DOSSIE_INICIAL_CONCILIACAO_WYCKOFF_PO3_ICT_COM_SOT.md, GPT_CLOUD_CODE_RECOMMENDATION_HANDOFF_PROTOCOL_RHP.md]
next_step: PH-02.2 — classificar contexto macro, tendências, trading ranges e subtipos de lateralização; depois PH-02.2A — condições Wyckoff de espera macro.
---

# WYCKOFF 00 — MODELO OPERACIONAL E TERMINOLOGIA

## 1. Pergunta, escopo e conclusão inicial

**Pergunta operacional:** quais princípios e conceitos Wyckoff ajudam a classificar o contexto do BTC, interpretar o equilíbrio entre oferta e demanda, avaliar a qualidade de movimentos dentro e fora de um trading range (TR) e reconhecer quando uma hipótese de acumulação, distribuição ou continuidade ganhou/perdeu sustentação?

**Incluído nesta subetapa:**
- as três leis analíticas: oferta e demanda; causa e efeito; esforço versus resultado;
- a leitura de preço, volume, spread e tempo;
- o papel analítico do Trading Range e do ciclo de preço;
- o uso do Composite Man como heurística;
- as cinco etapas de análise e os nove testes de compra/venda, com as ressalvas para BTC;
- o vocabulário estrutural/eventual mais usado nas esquemáticas de acumulação e distribuição;
- limites de atribuição, não equivalência e implicações preliminares de espera/bloqueio.

**Fora desta subetapa:** classificação completa de cada tipo de lateralização no BTC (PH-02.2), ficha macro de tendência e fase (PH-02.2), inventário de eventos micro e sequências (PH-02.3), ponte macro–micro (PH-02.4), setups de continuação/reversão (PH-02.5/02.6), revisão adversarial integral e validação empírica. Esses trabalhos não são presumidos completos por este documento.

**Conclusão inicial:** Wyckoff oferece uma estrutura de leitura que combina contexto de tendência/TR, posição do preço dentro da faixa, comportamento relativo de preço-volume e testes/eventos sequenciais. O núcleo não é identificar uma forma visual isolada; é avaliar, em contexto, se oferta ou demanda está demonstrando maior eficácia e se a hipótese de preparação/saída de um TR está amadurecendo. As esquemáticas são modelos de referência, não moldes obrigatórios. [FONTE] [INFERÊNCIA]

## 2. Modelo mental e unidades de análise

A unidade de leitura é o comportamento do preço em relação ao contexto anterior, à faixa/estrutura vigente e ao esforço observado no volume. O analista compara:

1. **Resultado de preço:** deslocamento líquido, amplitude/spread das barras, localização do fechamento, progresso ou ausência de progresso e reação posterior.
2. **Esforço:** volume transacionado no mesmo instrumento/venue e intervalo, quando o dado for confiável e comparável.
3. **Tempo e sequência:** duração do movimento, alternância de avanços e reações, testes repetidos e resposta do preço a cada esforço.
4. **Localização:** posição em relação aos limites do TR, aos extremos anteriores, ao centro/faixa intermediária e aos níveis relevantes formados pelo próprio comportamento do preço.
5. **Contexto precedente:** tendência de alta/baixa, movimento de exaustão ou pausa; um TR não é interpretado sem considerar o que o precedeu e como o mercado responde depois.

A descrição observável vem antes do nome Wyckoff. Exemplo: “preço ultrapassou a mínima delimitada e fechou de volta dentro da faixa” é observação; “Spring” é a classificação hipotética a ser testada. Essa separação evita que o rótulo explique circularmente o mesmo movimento que o gerou. [INFERÊNCIA baseada nos critérios de eventos descritos em SRC-WYK-001 e SRC-WYK-002]

## 3. As três leis analíticas

### 3.1 Lei de Oferta e Demanda

**[FONTE]** A direção do preço é interpretada pela relação entre demanda e oferta: predomínio de demanda tende a pressionar o preço para cima; predomínio de oferta tende a pressioná-lo para baixo. A leitura é inferida a partir da ação do preço e do volume, incluindo a comparação entre avanços e reações ao longo do tempo.

**Uso operacional:** examinar não apenas se houve alta/queda, mas a qualidade e a resposta do movimento: amplitude, fechamento, volume relativo, progresso obtido e o que ocorre no movimento subsequente. Um avanço com maior spread e volume, seguido por reação menor e menos volumosa, pode sustentar a hipótese de demanda mais eficaz; o inverso pode sustentar hipótese de oferta dominante. A confirmação depende da sequência e da localização.

**Limite:** barras de preço e volume não revelam diretamente a identidade do participante, a intenção ou a posição líquida de um agente. “Demanda dominante” e “oferta absorvida” são interpretações do comportamento agregado, não prova de que uma instituição específica acumulou/distribuiu.

### 3.2 Lei de Causa e Efeito

**[FONTE]** O movimento dentro de uma faixa pode representar a “causa”; o movimento subsequente para fora dela, o “efeito”. Na formulação tradicional apresentada pelas fontes consultadas, a causa é estimada por contagem horizontal em gráfico Point-and-Figure (P&F), e a contagem é usada para projetar uma extensão potencial do movimento.

**Uso operacional:** avaliar a duração, amplitude, estrutura e comportamento do TR, além da consistência dos testes de oferta/demanda, antes de estimar o potencial de saída. A projeção P&F é uma estimativa potencial, não garantia, alvo automático ou previsão determinística.

**Limite de adaptação ao BTC:** não substituir a contagem P&F original por altura visual do range, ATR ou múltiplo arbitrário sem declarar que se trata de uma operacionalização nova. Configuração do box size, reversão e escala do gráfico devem ser explícitas e testadas. A aplicabilidade da relação causa–efeito e a calibração dos objetivos em BTC seguem `NÃO VERIFICADO`.

### 3.3 Lei de Esforço versus Resultado

**[FONTE]** Volume representa o esforço; o progresso/amplitude do preço representa o resultado. Quando esforço e resultado deixam de caminhar em proporção — por exemplo, volume elevado com spread estreito e pouco avanço depois de uma tendência — isso pode advertir para absorção, resistência do lado oposto ou possível mudança de comportamento.

**Uso operacional:** comparar esforço e resultado no mesmo feed, instrumento e janela, levando em conta a localização e o antecedente. A divergência não define isoladamente acumulação, distribuição, reversão ou manipulação. Deve ser confrontada com o contexto, testes subsequentes, aceitação/rejeição e resposta do preço.

**Limites:** volume alto com pouco resultado admite explicações alternativas (liquidez, mudança de volatilidade, execução fragmentada, evento externo, estrutura de mercado ou dados incompletos). A interpretação é probabilística e contextual; não há limiar universal estabelecido nesta subetapa.

## 4. Composite Man — uso permitido e limite epistemológico

**[FONTE]** O Composite Man/Composite Operator é um artifício analítico para imaginar o efeito agregado de participantes grandes e persistentes sobre a ação do mercado.

**Uso permitido:** uma lente heurística para perguntar se os padrões de preço, volume e reação são compatíveis com absorção de oferta/demanda, distribuição de inventário ou preparação para uma campanha direcional.

**Uso proibido:** afirmar que um “operador composto”, instituição, baleia ou grupo coordenado executou determinada ação apenas porque o gráfico se parece com a esquemática. O modelo não identifica um agente real, não comprova intenção e não autoriza narrativas de manipulação como fato. Toda leitura deve permanecer no plano observável: comportamento compatível/incompatível com a hipótese.

## 5. Ciclo de preço e regimes principais

O modelo de ciclo organiza quatro condições analíticas: **acumulação → markup → distribuição → markdown**, com possibilidade de TRs intermediários de **reacumulação** durante tendência de alta e **redistribuição** durante tendência de baixa.

- **Tendência/markup:** progressão predominante de topos e fundos, com avanços que sustentam a direção. Reações podem ser pausas ou TRs intermediários.
- **Tendência/markdown:** progressão predominante de fundos e topos descendentes, com oferta exercendo maior influência. Ralis podem ser pausas ou TRs intermediários.
- **Trading Range (TR):** região na qual a tendência anterior foi interrompida e há equilíbrio relativo entre oferta e demanda; o preço oscila dentro de limites que podem ser identificados a partir da ação observada.
- **Accumulation TR / Distribution TR:** classificações específicas de Wyckoff que pressupõem mais do que a existência de lateralização. A hipótese depende do antecedente, da estrutura interna, da qualidade dos testes, da relação preço-volume e da evidência posterior de força/fraqueza.
- **Reaccumulation:** TR interpretado como pausa/construção dentro de uma tendência de alta mais ampla; a fase inicial pode não reproduzir o padrão clássico de uma acumulação primária.
- **Redistribution:** TR interpretado como pausa/construção dentro de uma tendência de baixa mais ampla; a fase inicial pode parecer diferente de uma distribuição no topo.

**Distinção obrigatória:** `RANGE OBSERVÁVEL` não é sinônimo de `ACCUMULATION`, `DISTRIBUTION`, `REACCUMULATION` ou `REDISTRIBUTION`. A lateralização é a descrição do regime/comportamento; o rótulo Wyckoff é uma hipótese explicativa que precisa de critérios adicionais. [FONTE] [INFERÊNCIA]

## 6. Cinco etapas de análise — leitura funcional

As fontes de ensino consultadas apresentam um fluxo de cinco etapas: (1) determinar posição e tendência provável do mercado; (2) selecionar ativos em harmonia/força relativa com o mercado; (3) avaliar se há causa suficiente para o objetivo; (4) determinar prontidão por testes de compra/venda; (5) sincronizar o momento da decisão com uma virada do mercado de referência.

| Etapa | Pergunta operacional | Aplicação a BTC nesta pesquisa | Limite |
|---|---|---|---|
| 1. Contexto | O mercado está em tendência, consolidação ou transição? Qual direção é sustentada por estrutura e oferta/demanda? | Prioridade para classificar BTC em escala macro, antes de procurar evento micro. | Não fornece entrada por si só. |
| 2. Força relativa | O ativo se comporta melhor ou pior que o mercado de referência? | Como o objeto é BTC, não importar automaticamente a comparação ação/índice; definir futuramente qual benchmark, par ou proxy é válido e se acrescenta informação. | `NÃO DEFINIDO` como regra universal para BTC; não usar BTC dominance ou outro proxy sem hipótese própria. |
| 3. Causa/objetivo | O TR desenvolveu causa suficiente para o movimento projetado? | Avaliar estrutura e, se adotado, contagem P&F explícita. | Não presumir que duração ou altura da faixa seja alvo confiável. |
| 4. Prontidão | Os testes de compra/venda e a ação preço-volume indicam mudança da linha de menor resistência? | Analisar sequência, força/fraqueza, testes, falhas e retestes no contexto. | Testes são evidências cumulativas, não gatilho isolado obrigatório. |
| 5. Timing/contexto mais amplo | Há alinhamento com o mercado/contexto de referência? | Para BTC, investigar BTC em relação a seu próprio contexto de mercado e a proxies definidos previamente; não presumir que índice de ações seja equivalente. | A sincronização exata e a escolha do benchmark permanecem para investigação posterior. |

**Decisão de escopo:** o fluxo é uma estrutura analítica, não uma lista de condições que todas precisam ser transpostas mecanicamente para BTC. As etapas 2 e 5 exigem uma definição de benchmark compatível com o ativo e não estão validadas nesta fase.

## 7. Nove testes de compra e venda — papel e cautelas

**[FONTE]** As nove verificações tradicionais são apresentadas como conjunto de sinais de que o TR pode estar perto de terminar e a tendência de alta/baixa pode estar começando. Não são nove eventos micro independentes e não devem ser somados como votos independentes sem análise de dependência.

### 7.1 Testes de compra (resumo funcional)
1. Objetivo de preço anterior na direção de baixa atingido (P&F).
2. PS, SC e ST identificáveis.
3. Atividade preço-volume favorável: volume aumenta nos avanços e diminui nas reações.
4. Stride/linha de oferta descendente rompida.
5. Fundos mais altos.
6. Topos mais altos.
7. Força relativa superior ao mercado de referência.
8. Base/TR formada.
9. Potencial de alta estimado suficiente em relação à perda potencial, conforme formulação original das fontes.

### 7.2 Testes de venda (resumo funcional)
1. Objetivo de preço anterior na direção de alta atingido (P&F).
2. Atividade preço-volume desfavorável: volume diminui nos ralis e aumenta nas reações.
3. PSY e BC identificáveis.
4. Fraqueza relativa em relação ao mercado de referência.
5. Stride/linha de demanda ascendente rompida.
6. Topos mais baixos.
7. Fundos mais baixos.
8. Formação de “crown”/movimento lateral no P&F.
9. Potencial de baixa estimado suficiente em relação à perda potencial, conforme formulação original das fontes.

**Cautela para BTC:** alguns testes dependem de comparação relativa com índices/ações e de gráficos P&F parametrizados. A presente pesquisa não os transforma em requisitos universais de trade, nem importa uma relação risco-retorno fixa para um setup. A presença parcial ou ausência de um item deve ser registrada como evidência, não ocultada. A adaptação, independência entre testes e capacidade preditiva serão avaliadas nas fases macro, setups e validação.

## 8. Vocabulário estrutural e de eventos — mapa de referência

As definições abaixo são um mapa inicial de vocabulário. A definição detalhada, os pré-requisitos, a sequência e a forma de confirmação de cada evento serão aprofundados na PH-02.3 em fichas DOC-COMMON-03.

| Termo | Sentido operacional em Wyckoff | O que observar | O que não concluir automaticamente |
|---|---|---|---|
| **PS — Preliminary Support** | Primeira evidência de suporte após movimento de baixa pronunciado. | Aumento de atividade/volume, expansão de spread e menor progresso para baixo. | Que a tendência de baixa terminou ou que já há acumulação confirmada. |
| **SC — Selling Climax** | Episódio em que pressão vendedora se intensifica e pode encontrar absorção; frequentemente seguido por reação. | Spread amplo, volume elevado, fechamento/recuperação em relação à mínima e reação subsequente. | Que todo grande candle de baixa com volume alto é SC. |
| **AR — Automatic Rally** | Reação ascendente posterior à redução da pressão vendedora; ajuda a delimitar o TR de acumulação. | Recuperação após o clímax e extremo que pode funcionar como limite superior inicial. | Que o rally prova sozinho acumulação. |
| **ST — Secondary Test** | Retorno à região do clímax para avaliar a relação oferta/demanda. | Menor spread/volume ou menor pressão na região, comparados ao evento antecedente. | Que qualquer reteste em suporte é ST Wyckoff válido. |
| **Spring / Shakeout** | Movimento abaixo do suporte do TR que retorna rapidamente e fecha dentro da faixa; teste de oferta na hipótese de acumulação. | Limite inferior previamente identificável, penetração, retorno à faixa e resposta/volume no teste. | Que toda varredura de mínima é Spring; que Spring seja obrigatório; que a ocorrência garante alta. |
| **Test** | Verificação de oferta/demanda em ponto relevante; pode ocorrer após Spring ou em outros pontos. | Qualidade da reação, spread e volume comparados ao evento testado. | Que volume menor isolado confirma absorção ou direção. |
| **SOS — Sign of Strength** | Avanço que indica maior eficácia de demanda. | Aumento de spread e volume relativo, progresso e capacidade de avançar contra resistência. | Que qualquer candle de alta é SOS ou que basta para classificar o regime. |
| **LPS — Last Point of Support** | Mínima de reação/pullback após SOS, com menor spread/volume e suporte em região anteriormente resistente. | Retração controlada, redução de esforço vendedor e preservação da estrutura/área de rompimento. | Que toda correção após alta é LPS. |
| **BU / BUEC — Back-up / Back-up to the Edge of the Creek** | Recuo após movimento de força/rompimento de resistência, que também testa a oferta na antiga resistência. | Comportamento do recuo e sua relação com a zona de resistência superada. | Que o reteste ocorrerá em um preço único ou sempre permanecerá fora do TR. |
| **PSY — Preliminary Supply** | Primeira evidência relevante de oferta após movimento de alta pronunciado. | Maior volume/spread, desaceleração e menor progresso ascendente. | Que uma resistência isolada encerra a tendência. |
| **BC — Buying Climax** | Episódio de demanda urgente/forte que pode encontrar oferta, frequentemente seguido por reação. | Expansão de spread e volume, dificuldade de sustentar máximas e reação posterior. | Que volume elevado no topo prova distribuição. |
| **AR — Automatic Reaction (distribuição)** | Reação descendente posterior ao BC que ajuda a marcar a borda inferior do TR. | Recuo após exaustão de compra e continuidade da oferta. | Que o AR sozinho confirma distribuição. |
| **ST — Secondary Test (distribuição)** | Retorno à zona do BC/resistência para testar demanda. | Falta de progresso ascendente, reação e volume/spread relativos. | Que todo reteste de máxima é ST de distribuição. |
| **UT — Upthrust** | Penetração da resistência do TR seguida de retorno/fechamento abaixo dela, indicando teste de demanda. | Resistência previamente delimitada, ultrapassagem e falha em sustentar. | Que qualquer wick acima de um topo seja UT; que implique queda imediata. |
| **UTAD — Upthrust After Distribution** | Teste tardio de nova demanda acima da resistência em hipótese de distribuição; não é componente obrigatório. | Fase/contexto de distribuição, penetração da resistência e falha de sustentação. | Que todo sweep de máximas ou falso rompimento é UTAD. |
| **SOW — Sign of Weakness** | Movimento descendente que alcança/ultrapassa suporte do TR, geralmente com expansão de spread e volume. | Progresso descendente, aceitação/continuidade e resposta em suporte. | Que toda perda intrabar de suporte seja SOW confirmado. |
| **LPSY — Last Point of Supply** | Rali fraco após SOW/teste de suporte, indicando dificuldade de avanço e possível predomínio de oferta. | Rali estreito/fraco e incapacidade de recuperar região relevante. | Que todo lower high seja LPSY. |
| **Creek / Ice** | Metáforas para zonas de resistência/suporte que o preço precisa superar ou perder na leitura do TR. | Série de extremos/referências do range, tratadas como zona e não tick exato. | Que a metáfora substitui delimitação reproduzível de faixa. |

### 8.1 Diferenças que não podem ser apagadas

- **Spring não é sweep genérico:** Spring pressupõe um TR e suporte previamente delimitados; a penetração e retorno à faixa fazem parte da definição. Sweep/raid em outras escolas pode ter condições e função diferentes.
- **UT/UTAD não são todo falso rompimento:** UTAD é uma classificação contextual e tardia em um TR de distribuição; nem é necessário em todos os esquemas de distribuição.
- **Bounce não é Spring:** bounce é reação na borda ou perto dela; Spring exige violação do suporte e retorno para dentro da faixa.
- **ST não é qualquer pullback:** precisa ser retorno para testar a região de referência de um evento/limite anterior.
- **SOS/SOW não são simplesmente BOS/CHoCH/MSS:** podem envolver observáveis semelhantes de deslocamento, mas suas definições e funções devem ser comparadas separadamente.
- **LPS/LPSY não são sinônimos de OB, FVG ou mitigation:** qualquer semelhança deve ser avaliada por critérios, localização, sequência e função, não pela aparência.
- **Wyckoff Distribution não é PO3 Distribution:** manter os conceitos distintos.

## 9. Esquemáticas e fases A–E: modelo de orientação, não checklist rígido

As fases organizam a evolução possível de um TR. A nomenclatura é útil para classificar a hipótese, mas não deve ser usada para obrigar o preço a seguir uma sequência exata.

| Fase | Acumulação — função geral | Distribuição — função geral | Leitura prudente |
|---|---|---|---|
| **A** | Indícios de interrupção da tendência de baixa; PS/SC, AR e ST podem delinear os primeiros limites. | Indícios de interrupção da tendência de alta; PSY/BC, AR e ST podem delinear a faixa. | A tendência precedente deixa de progredir de forma consistente; não declarar reversão completa. |
| **B** | Construção da causa e negociação dentro do TR; testes repetidos e avaliação de oferta residual. | Construção da causa para markdown; testes de demanda e avaliação de oferta crescente. | O range pode ser longo e irregular; não inferir direção por tempo/quantidade de oscilações. |
| **C** | Teste de oferta remanescente; Spring/shakeout pode ocorrer, mas não é obrigatório. | Teste de demanda remanescente; UT/UTAD pode ocorrer, mas não é obrigatório. | Uma violação de borda não confirma a hipótese sem retorno/reação e contexto. |
| **D** | Demanda demonstra maior eficácia: SOS e reações/LPS menos intensas. | Oferta demonstra maior eficácia: SOW e ralis/LPSY fracos. | Procurar sequência e progressão, não um único evento isolado. |
| **E** | Saída do TR e desenvolvimento de markup; recuos e novos TRs podem ocorrer. | Saída do TR e desenvolvimento de markdown; ralis fracos e novos TRs podem ocorrer. | Saída/aceitação e comportamento posterior importam; rompimento visual não é confirmação por si só. |

**Variação estrutural:** as fontes consultadas mostram esquemas que não incluem Spring ou UTAD. A ausência de um evento “clássico” não invalida automaticamente a estrutura; a análise precisa avaliar outros testes de oferta/demanda e a confirmação subsequente. [FONTE]

## 10. O que Wyckoff reconhece — e o que não deve ser importado como rótulo canônico

| Categoria comum de PH-01 | Tratamento na leitura Wyckoff nesta etapa | Estado epistemológico |
|---|---|---|
| Range horizontal / box / TR | Conceito diretamente relevante. A distinção entre TR genérico, acumulação e distribuição depende de critérios próprios. | `[FONTE]` |
| Range bounce / rotação entre bordas | Pode descrever o comportamento de preço dentro de um TR; não encontrei regra que transforme bounce isolado em evento Wyckoff específico. | `[INFERÊNCIA]`; nome formal `NÃO DEFINIDO` nesta subetapa |
| Rotação no equilíbrio / mid-range | Descrição da localização e oscilação interna; pode integrar a leitura de TR, mas não constitui, por si só, fase/evento específico. | `[INFERÊNCIA]`; `NÃO DEFINIDO` como evento canônico |
| Compressão / coil | Pode aparecer na contração de amplitude/volume, mas a taxonomia moderna de coil não deve ser atribuída diretamente a Wyckoff sem critério fonte-específico. | `NÃO DEFINIDO` como rótulo Wyckoff padronizado |
| Triângulo ascendente/descendente/simétrico | Não deve ser usado como sinônimo de esquema Wyckoff nem como sinal automático de direção. Relação com TRs requer análise do contexto e de oferta/demanda. | `NÃO DEFINIDO` como fase/evento canônico |
| Canal inclinado / range diagonal | Pode ser observado em estruturas de tendência/correção; a presente fonte não oferece regra suficiente para uma classificação canônica específica. | `NÃO DEFINIDO` nesta etapa |
| Flag / pennant / consolidação pós-impulso | Pode ser descrito como pausa dentro de tendência; não assumir que o rótulo de padrão clássico seja conceito Wyckoff. | `NÃO DEFINIDO` como rótulo Wyckoff padronizado |
| Broadening / range expansivo | Pode apresentar oscilações de amplitude crescente; falta critério específico suficiente nas fontes centrais consultadas para classificá-lo como esquema Wyckoff. | `NÃO DEFINIDO` nesta etapa |
| Ranges aninhados / sobrepostos | Possível coexistência de TRs de graus diferentes é compatível com a análise multi-escala, mas a regra de hierarquia precisa ser operacionalizada na PH-02.2. | `[INFERÊNCIA]`; regra detalhada pendente |
| Chop / congestionamento irregular | Não forçar classificação como TR formal se não houver limites reproduzíveis e testes que sustentem a hipótese. | `[INFERÊNCIA]`; pode resultar em `SEM_LEITURA_OPERACIONAL` |
| Tentativa de rompimento / falso rompimento / reentrada | Descrever como evento observável e avaliar se preenche critérios de Spring, UT ou UTAD; não igualar automaticamente. | `[FONTE]` + classificação contextual |

## 11. Condições preliminares de espera macro e bloqueio micro

Esta seção traduz o vocabulário Wyckoff para os estados já aprovados em DOC-COMMON. Os critérios completos e por subtipo serão desenvolvidos em PH-02.2/02.2A e fichas de evento na PH-02.3.

| Situação observável | Estado macro preliminar | Bloqueio micro | Motivo Wyckoff / condição de reavaliação |
|---|---|---|---|
| Não há tendência precedente nem limites de TR reproduzíveis | `AGUARDAR_MACRO` ou `SEM_LEITURA_OPERACIONAL` | `NAO_CLASSIFICAR` | Não antecipar acumulação/distribuição; primeiro estabelecer o regime e limites. |
| Preço oscila no centro do TR, sem teste de borda ou progressão | `AGUARDAR_LOCALIZACAO` | `BLOQUEAR_MICRO` | A localização interna não oferece, por si só, a mesma informação que o teste de suporte/resistência. Reavaliar em zona de teste ou após deslocamento aceito. |
| Preço se aproxima da borda, mas não houve teste/reação | `AGUARDAR_BORDA` | `BLOQUEAR_MICRO` | Toque/chegada não comprova absorção, rejeição, Spring ou UT. Reavaliar após reação observável e comparação esforço–resultado. |
| Há ultrapassagem de limite, mas não existe retorno/fechamento/reação definidos | `AGUARDAR_RESOLUCAO` | `BLOQUEAR_MICRO` | Ainda não é possível classificar como Spring/UT/UTAD, nem como breakout sustentado. Aguardar comportamento dentro/fora da faixa. |
| Houve Spring/UT candidato, sem teste ou consequência confirmadora | `AGUARDAR_RESOLUCAO` | `BLOQUEAR_MICRO` ou `NAO_CLASSIFICAR` | A violação/retorno é apenas um candidato; avaliar teste, SOS/SOW e resposta subsequente. |
| Houve SOS/SOW ou salto/perda de resistência/suporte, mas o modelo específico exige BU/reteste ainda ausente | `AGUARDAR_RETESTE` | `BLOQUEAR_MICRO` até cumprir a condição do modelo | A confirmação não pode ser antecipada; verificar se o reteste é exigido pela hipótese adotada. |
| Dados de volume/venue incompatíveis, ausentes ou não comparáveis | `SEM_LEITURA_OPERACIONAL` | `NAO_CLASSIFICAR` | Sem dados comparáveis, esforço–resultado fica não verificável; não preencher ausência como volume zero. |

**Regra:** estados de espera são saídas analíticas válidas. Nenhum evento local isolado deve liberar entrada se o contexto maior estiver indefinido, se o preço estiver no centro sem vantagem de localização, se a sequência estiver incompleta ou se a suposta confluência repetir a mesma observação.

## 12. Aplicabilidade ao BTC — requisitos de dados, não validação

O método consultado foi exposto principalmente por exemplos em ações. A fonte educacional afirma que a estrutura é aplicável a outros mercados livremente negociados; essa alegação de transferibilidade não prova que os mesmos sinais tenham a mesma taxa de acerto, estabilidade ou função no BTC.

Para uma leitura e futura avaliação BTC, registrar no mínimo:

- instrumento exato: BTC spot, BTC perpétuo ou futuro com vencimento;
- venue/exchange e par (ex.: BTC-USDT, BTC-USD), sem agregar volumes incompatíveis;
- fonte de OHLCV e definição do volume (base/quote, contratos, contagem de trades ou notional);
- tipo de preço para derivativos (last, mark, index) e método de agregação;
- timeframe, timezone, janela e cobertura dos dados;
- spread, profundidade, slippage e latência se a hipótese depender de execução/liquidez;
- OI, funding, basis e liquidações apenas como variáveis complementares, nunca como substitutos automáticos de volume ou prova de intenção.

**Risco de fragmentação:** dados e liquidez variam por exchange, par e mercado; diferenças de volume e preço podem criar leituras distintas do mesmo movimento. A pesquisa de liquidez da S&P Global documenta a fragmentação de volume entre plataformas e a diferença de spreads, profundidade e slippage entre mercados. Logo, uma Spring, UT ou divergência de esforço–resultado identificada em um único feed não deve ser tratada como fato global do BTC sem uma política de venue/agregação. [EXTERNO]

**Mercado 24/7:** não presumir abertura/fechamento diário equivalente a ações ou uma sessão única. Qualquer convenção intradiária precisa registrar UTC e timezone local, justificar janelas e ser testada. A estrutura de fases é uma hipótese de leitura do preço, não um relógio fixo.

**Estado de transferibilidade:** `[NÃO VERIFICADO]` para a validade empírica dos eventos e testes no BTC. A presente entrega organiza conceitos; não executa backtest nem valida edge.

## 13. Hipóteses operacionais a testar posteriormente

| ID | Hipótese falsificável | Variáveis observáveis | O que pode refutar | Status |
|---|---|---|---|---|
| H-WYK-001 | A comparação contextual entre volume relativo, spread e progresso do preço discrimina melhor testes de oferta/demanda do que volume isolado. | volume relativo, spread, close location, progresso, janela e venue. | Nenhuma diferença robusta versus classificação por preço isolado; forte dependência de venue. | `[HIPÓTESE]` |
| H-WYK-002 | Uma classificação de TR baseada em limites estáveis, antecedente e testes repetidos reduz falsos positivos em relação a rotular qualquer range como acumulação/distribuição. | limites, duração, swings, antecedente, ST/Spring/UT, SOS/SOW e outcome. | Não melhora consistência ou não reduz falsos positivos em OOS. | `[HIPÓTESE]` |
| H-WYK-003 | A confirmação por sequência posterior (SOS/LPS ou SOW/LPSY) é mais informativa do que Spring/UT candidato isolado. | evento candidato, volume/spread, seguimento, retorno à faixa e deslocamento posterior. | Não aumenta discriminação ou depende de look-ahead. | `[HIPÓTESE]` |
| H-WYK-004 | A classificação de evento e a evidência de esforço–resultado variam materialmente entre venues de BTC. | venue, spot/perp, volume, spread, amplitude, timestamps e divergência do preço. | Feed multi-venue mostra estabilidade robusta, dentro das tolerâncias pré-registradas. | `[HIPÓTESE]` |
| H-WYK-005 | Condicionar eventos à localização macro (borda/centro/fora) reduz entradas micro em localizações sem vantagem estrutural. | distância da borda/centro, classe de regime, sinal micro, resultado subsequente. | Não reduz falsos positivos ou elimina trades válidos sem benefício líquido. | `[HIPÓTESE]` |

Nenhuma dessas hipóteses foi testada nesta entrega.

## 14. Lacunas, ressalvas e próximos passos

1. Completar a taxonomia macro Wyckoff para cada tipo de lateralização da gramática comum, com exemplos/casos e estados de espera por categoria (PH-02.2/02.2A).
2. Criar fichas de evento para PS, SC, AR, ST, Spring, Test, SOS, LPS, BU, PSY, BC, UT, UTAD, SOW e LPSY; separar candidatos de confirmações e invalidadores (PH-02.3).
3. Explicar a relação entre fases A–E e eventos sem exigir todos os elementos da esquemática (PH-02.4).
4. Investigar critérios de teste de oferta/demanda e esforço–resultado adequados a BTC spot/perp e a dados multi-venue (PH-02.7/02.8).
5. Construir os modelos de continuação e reversão somente depois da ponte macro–micro (PH-02.5/02.6).
6. Fazer crítica adversarial com casos que parecem Spring/UTAD mas são apenas rompimento, wick, bounce ou ruído.

**Próximo entregável autorizado:** `WYCKOFF_01_MACRO.md` (PH-02.2), seguido da subetapa específica PH-02.2A sobre estados de espera macro.

## 15. Fontes e proveniência

### SRC-WYK-001 — StockCharts ChartSchool
- Título: *The Wyckoff Method: A Tutorial*.
- Organização: StockCharts ChartSchool.
- URL: https://chartschool.stockcharts.com/table-of-contents/market-analysis/wyckoff-analysis-articles/the-wyckoff-method-a-tutorial
- Tipo: material educacional especializado/compilação operacional.
- Publicação/atualização: não indicada de forma inequívoca na página consultada; consulta em 2026-12-24.
- Sustenta: cinco etapas, três leis, TR, eventos e fases de acumulação/distribuição, testes de compra/venda.
- Limite: foco principal em ações; a página reúne material educacional e esquemáticas, não evidência estatística de edge em BTC.

### SRC-WYK-002 — Wyckoff Analytics
- Título: *Wyckoff Method*.
- Organização: Wyckoff Analytics.
- URL: https://www.wyckoffanalytics.com/wyckoff-method/
- Tipo: material educacional especializado.
- Publicação/atualização: não indicada de forma inequívoca na página consultada; consulta em 2026-12-24.
- Sustenta: três leis, Trading Ranges, eventos, fases, nove testes e projeções P&F.
- Limite de independência: há forte sobreposição textual entre este conteúdo e a versão publicada no ChartSchool; tratar SRC-WYK-001 e SRC-WYK-002 como uma família de proveniência, e não como duas confirmações independentes.

### SRC-WYK-003 — Wyckoff Stock Market Institute
- Título: *Stock Market Buying Tests – Part 1*.
- Organização: Wyckoff Stock Market Institute.
- URL: https://wyckoffsmi.com/how-to-take-a-profitable-position-in-the-stock-market/
- Tipo: material institucional de ensino especializado.
- Publicação/atualização: não indicada de forma inequívoca na página consultada; consulta em 2026-12-24.
- Sustenta: critérios operacionais do Jump across the Creek e Back-up, incluindo spread, fechamento, volume e caráter do recuo.
- Limite: exposição centrada em ações; não valida aplicação automática no BTC.

### SRC-WYK-004 — S&P Global
- Título: *A dive into liquidity demographics for crypto asset trading*.
- Organização: S&P Global Market Intelligence.
- URL: https://www.spglobal.com/en/research-insights/special-reports/liquidity-demographics-for-crypto-asset-trading
- Tipo: pesquisa externa de microestrutura/liquidez de criptoativos.
- Janela de dados descrita: 2023-01-01 a 2025-02-28 para os mercados CEX analisados; consulta em 2026-12-24.
- Sustenta: fragmentação de volume/liquidez entre plataformas, diferenças entre mercados, medidas de spread, profundidade e slippage; mercado cripto 24/7.
- Limite: não testa Wyckoff; serve somente para justificar controle de feed/venue e cautela na leitura BTC.

### SRC-WYK-005 — Binance Academy (referência secundária complementar)
- Título: *The Wyckoff Method Explained*.
- Organização: Binance Academy.
- URL: https://www.binance.com/en/academy/articles/the-wyckoff-method-explained
- Tipo: material educacional secundário com seção de aplicação a cripto.
- Atualização indicada na busca: aproximadamente quatro meses antes da consulta em 2026-12-24; data exata a confirmar na página.
- Sustenta como referência complementar: diferenças operacionais gerais do mercado cripto, negociação 24/7 e cautela com volume agregado.
- Limite: não usar como autoridade primária nem como validação estatística; as afirmações sobre transferência para cripto continuam hipóteses.

## 16. Estado de conclusão desta subetapa

- **PH-02.1:** documento inicial produzido e persistido; pronto para revisão.
- **PH-02 como um todo:** `IN_PROGRESS`; não concluída.
- **T-SCH-001:** `PASS DOCUMENTAL` após conferência pós-gravação de metadados, estrutura, fontes e destino canônico. O resultado não homologa todo o dossiê PH-02.
- **T-SCH-010:** `NOT RUN` em nível de fase; cobertura de todas as categorias laterais e bloqueios será concluída no documento macro e no dossiê completo.
- **Backtest/edge BTC:** não executado; não reivindicado.
- **Próxima entrega:** PH-02.2 — modelo macro Wyckoff e classificação contextual de lateralizações/pausas.