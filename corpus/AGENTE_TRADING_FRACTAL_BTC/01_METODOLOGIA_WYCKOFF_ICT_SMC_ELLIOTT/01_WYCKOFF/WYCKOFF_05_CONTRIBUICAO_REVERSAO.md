---
document_id: DOC-WYCKOFF-05
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-02
subphase_id: PH-02.6
version: 1.0
created_at: 2026-12-25T14:00:00-04:00
status: READY_FOR_REVIEW
epistemic_status: EXTERNAL_WITH_INFERENCES_AND_UNTESTED_HYPOTHESES
owner: ChatGPT research
purpose: Documentar a contribuição própria da metodologia Wyckoff para identificar, sustentar, enfraquecer e reclassificar hipóteses de reversão e transição de regime bullish e bearish, incluindo caminhos com e sem clímax e sem exigir Spring/UTAD, sem definir setup executável ou regras de negociação.
dependencies: [DOC-WYCKOFF-00, DOC-WYCKOFF-01, DOC-WYCKOFF-02, DOC-WYCKOFF-03, DOC-WYCKOFF-04, DOC-COMMON-01, DOC-COMMON-02, DOC-COMMON-03, DOC-COMMON-04]
required_inputs: [WYCKOFF_00_MODELO_OPERACIONAL_E_TERMINOLOGIA.md v1.0, WYCKOFF_01_MACRO.md v1.0, WYCKOFF_02_MICRO.md v1.0, WYCKOFF_03_PONTE_MACRO_MICRO.md v1.0, WYCKOFF_04_CONTRIBUICAO_CONTINUACAO.md v1.0, DOC-COMMON-01 a DOC-COMMON-04 v3.0]
not_consulted_by_design: [SOT/Bot repositories and internal files, REGISTRO_OFICIAL_REPOSITORIOS_REFERENCIA.md, DOSSIE_INICIAL_CONCILIACAO_WYCKOFF_PO3_ICT_COM_SOT.md, GPT_CLOUD_CODE_RECOMMENDATION_HANDOFF_PROTOCOL_RHP.md]
next_step: PH-02.7 — aprofundar limitações e transferibilidade para BTC, venues, spot/perp, volume, dados e microestrutura.
---

# WYCKOFF 05 — CONTRIBUIÇÃO PARA REVERSÃO

## 1. Pergunta, escopo e conclusão executiva

**Pergunta de pesquisa:** que contribuição específica da metodologia Wyckoff permite distinguir uma reação contrária dentro de uma tendência de uma transição que pode evoluir para reversão bullish ou bearish; quais combinações de contexto, comportamento de preço-volume, eventos, respostas e mudanças estruturais sustentam ou enfraquecem essa hipótese; e em quais casos a classificação deve permanecer neutra ou indeterminada?

**Incluído nesta subetapa:**
- reversão bullish após contexto de baixa e reversão bearish após contexto de alta, analisadas separadamente;
- clímax de venda/compra quando efetivamente identificável, mas também enfraquecimento/exaustão gradual sem clímax clássico;
- reação automática, testes secundários, testes de oferta/demanda, Spring, UT/UTAD, SOS/SOW, LPS/LPSY e mudanças de comportamento quando aplicáveis;
- distinção entre reação micro, transição intermediária e reversão de regime macro;
- condições de fortalecimento, enfraquecimento, invalidação, reclassificação e indeterminação;
- explicações alternativas, contraexemplos, dependências e hipóteses falsificáveis;
- limitações de transferência para BTC, sem alegar validação empírica.

**Fora desta subetapa:** setup integrado Wyckoff–SMC–ICT–PO3; instruções de entrada, stop, alvo, sizing, alavancagem, risco financeiro ou execução; classificação de uma ocorrência real do BTC sem uma amostra de dados definida; backtest, replay, teste OOS, resultado estatístico ou afirmação de edge; comparação com arquitetura, código ou repositórios do SOT/Bot.

**Conclusão executiva:** Wyckoff não reduz reversão a um único clímax, Spring, UTAD, rompimento de linha ou candle de grande volume. A contribuição é uma leitura contextual e sequencial: o movimento anterior perde eficácia; uma reação contrária revela mudança possível no equilíbrio entre oferta e demanda; testes e respostas subsequentes avaliam se a pressão antiga foi absorvida ou ainda persiste; e a estrutura começa a comportar-se de modo incompatível com a tendência anterior. A hipótese ganha qualidade quando a mudança local é seguida por progressão estrutural e incapacidade de retomar a direção antiga. Sem essa resposta, pode haver apenas correção, pausa, range ou transição inconclusiva. [FONTE] [INFERÊNCIA]

A metodologia admite caminhos com clímax e caminhos sem clímax. O glossário educacional WSMI afirma que o Selling Climax não ocorre necessariamente no fim de toda queda (SRC-WYK-REV-002); material de Wyckoff Analytics também descreve uma Fase A de distribuição que pode terminar sem ação climática, por esgotamento gradual da demanda e menor progresso nos ralis (SRC-WYK-REV-003). A ausência de SC/BC, portanto, não prova que não possa ocorrer reversão; tampouco autoriza criar rótulos SC/BC para movimentos que não satisfazem suas condições. [FONTE] [EXTERNO]

## 2. Camadas epistemológicas e vocabulário

O documento separa quatro camadas:

1. **Observação:** o que o preço, volume, spread, fechamento, tempo e estrutura efetivamente fizeram, com feed, instrumento e janela identificados.
2. **Conceito Wyckoff:** o nome e o significado atribuíveis a uma fonte, como SC, BC, AR, ST, Spring, UT/UTAD, SOS/SOW e LPS/LPSY.
3. **Operacionalização de pesquisa:** critérios explicitados para reconhecer, datar, comparar e refutar um evento ou uma hipótese. Quando desenvolvido neste dossiê, não é apresentado como regra original universal.
4. **Resultado testado:** somente resultado de procedimento empírico reproduzível, com dados, protocolo, amostra e métricas documentados. Nenhum resultado desta camada foi produzido nesta subetapa.

Marcadores usados: `[FONTE]`, `[EXTERNO]`, `[INFERÊNCIA]`, `[HIPÓTESE]`, `[NÃO VERIFICADO]` e `[RESULTADO TESTADO]`. Os rótulos `CANDIDATO`, `EM_FORMACAO`, `CONFIRMADO`, `NAO_CONFIRMADO`, `INVALIDADO` e `INDETERMINADO` descrevem estados de classificação de pesquisa, não estados de ordem ou execução.

**Definição funcional de reversão neste dossiê:** hipótese de mudança do regime direcional predominante, sustentada por evidência de perda de eficácia do lado que conduzia a tendência anterior, seguida de comportamento do lado oposto e progressão estrutural compatível com uma nova direção. Uma única reação, quebra intrabar, candle ou evento micro não é suficiente para afirmar reversão macro.

**Transição não é sinônimo de reversão concluída:** a passagem de tendência para equilíbrio/range pode ser classificada como transição ou perda de tendência sem que uma nova tendência contrária esteja confirmada. A classificação deve admitir a sequência `TENDÊNCIA_ANTERIOR → TRANSIÇÃO/RANGE → NOVA_TENDÊNCIA`, mas também `TENDÊNCIA_ANTERIOR → PAUSA → RETOMADA_DA_TENDÊNCIA_ANTERIOR` e `TENDÊNCIA_ANTERIOR → TRANSIÇÃO → INDETERMINADO`.

## 3. Fontes e força da evidência

### 3.1 Fontes metodológicas principais

**SRC-WYK-REV-001 — Richard D. Wyckoff, *The Richard D. Wyckoff Course in Stock Market Science and Technique*.** Foram consultadas seções do curso sobre posição do mercado, clímax/testes e testes de compra/venda, especialmente Section 19M, Section 7M e Section 20M. O texto digital consultado está em espelho de terceiro (StudyLib), com marcas de copyright de 1931/1937. A página institucional do Wyckoff Stock Market Institute confirma que o curso original data de 1931 e que materiais foram posteriormente ampliados por Robert Evans, mas isso não autentica a transcrição específica do espelho. A proveniência editorial deve permanecer como limitação explícita; não afirmar autenticidade de edição crítica.

**SRC-WYK-REV-002 — Wyckoff Stock Market Institute, “Glossary of Terms”.** Material didático especializado que apresenta conceitos como AR, ST, SC e BC. O glossário esclarece que o Selling Climax não ocorre necessariamente ao fim de toda queda e que um SC, quando presente, interrompe o movimento descendente, mas não prova sozinho uma reversão completa. É suporte secundário/educacional; não deve ser elevado a regra universal sem confronto com o curso e outras fontes.

**SRC-WYK-REV-003 — Wyckoff Analytics, “Wyckoff Method: Real Rules of the Game”.** Fonte especializada de método que organiza sequências de acumulação/distribuição, incluindo eventos de força/fraqueza e testes. Descreve Spring e UTAD como eventos não obrigatórios em seus modelos e admite distribuição cuja fase inicial termina sem clímax, por perda progressiva de eficácia da demanda. É material educacional especializado, não evidência estatística da eficácia dos padrões.

**SRC-WYK-REV-004 — Wyckoff Stock Market Institute, “Richard D. Wyckoff Course”.** Página institucional usada para contextualizar a datação geral do curso e a expansão didática posterior; não resolve, isoladamente, autenticidade ou versão da transcrição digital consultada.

### 3.2 Limite de independência

O conteúdo da StockCharts ChartSchool sobre o método Wyckoff tem trechos atribuídos à Wyckoff Analytics e reproduzidos com permissão. Quando a formulação coincide, não contar as duas páginas como corroboração independente. Materiais derivados de um mesmo curso, professor ou cadeia editorial também devem ser agrupados na avaliação de independência.

### 3.3 O que as fontes sustentam — e o que não sustentam

- O curso atribui função a sinais de posição, reações, testes e sequência; em §19M, posições direcionais são probabilidades de movimento menor e a posição pode ser cancelada, alterada ou mantida neutra quando a evidência não sustenta uma direção (SRC-WYK-REV-001, Section 19M).
- O material de testes de compra/venda reúne comportamento preço-volume, estrutura, topos/fundos e formação de base como conjunto cumulativo (SRC-WYK-REV-001, Section 20M). Não transforma cada item em gatilho independente nem prescreve soma mecânica de votos.
- O material educacional de Wyckoff reconhece que a sequência de clímax/teste é contextual; clímax ausente não deve ser inventado e a reação inicial não equivale, por si só, à tendência oposta confirmada.
- As fontes não fornecem limiares universais para BTC — volume, spread, amplitude, duração, penetração, número de testes ou distância de confirmação — nem provam edge no mercado cripto.

## 4. Condições antecedentes e níveis de classificação

Antes de aplicar rótulos de reversão, documentar:

| Dimensão | Pergunta necessária | Consequência se não houver resposta confiável |
|---|---|---|
| Tendência antecedente | Havia progressão reconhecível de topos/fundos e deslocamento na direção anterior? | Não afirmar reversão de tendência; classificar a estrutura local ou `INDETERMINADO`. |
| Localização | A mudança aparece após extensão, em região estrutural relevante, em borda de TR ou no meio de uma faixa? | No centro de faixa/chop, evitar narrativa de reversão sem localização. |
| Comportamento anterior | O esforço da direção antiga ainda produz resultado ou há perda de progresso, falhas e reações contrárias crescentes? | Sem comparação temporal, a afirmação de exaustão fica não sustentada. |
| Estrutura de referência | Há TR/limites válidos, linha de tendência ou sequência de swings anterior? | Não criar Spring/UT/UTAD ou mudança de regime sobre limites retroativamente escolhidos. |
| Dados | Preço, volume, spread e horário têm origem, unidade e sincronização verificáveis? | Evidência preço-volume pode ficar `INDETERMINADA`; não preencher lacuna com inferência. |
| Resposta posterior | O movimento contrário consegue progredir e impedir a retomada da direção antiga? | Manter em `CANDIDATO`, `TRANSICAO` ou `INDETERMINADO`; não antecipar a reversão. |

### 4.1 Três níveis que não podem ser confundidos

- **Evento micro:** clímax candidato, Spring, UT, deslocamento, reação ou teste em uma escala local. Pode falhar sem que o contexto maior tenha revertido.
- **Transição intermediária:** comportamento começa a contrariar a tendência anterior — por exemplo, reação contrária mais expressiva, perda de progresso da direção anterior, falha de continuação, rompimento e reteste de uma estrutura interna.
- **Reversão macro:** a estrutura maior deixa de sustentar a direção anterior e passa a apresentar progressão consistente na direção oposta, com respostas que mantêm a hipótese e invalidam alternativas relevantes.

Um evento micro não é confirmação automática da transição; uma transição não é confirmação automática da reversão macro. Essas confirmações devem ser registradas separadamente no tempo.

## 5. Contribuição bullish — reversão de baixa para alta

### 5.1 Hipótese funcional

Após uma tendência de baixa, a demanda pode começar a obter melhor resultado contra a oferta. A hipótese bullish se fortalece quando o declínio perde eficiência, uma reação ascendente relevante surge, as retrações subsequentes demonstram menor pressão vendedora e a estrutura passa a formar progresso ascendente. A hipótese não depende necessariamente de um SC, Spring ou outro evento clássico isolado.

### 5.2 Caminho com clímax de venda

Uma sequência possível, não obrigatória, é:

1. **Contexto de baixa anterior:** sequência de fundos/topos descendentes e avanço do preço na direção de baixa. Delimitar onde a tendência ainda está funcional.
2. **Preliminary Support (PS), se identificável:** sinais iniciais de absorção/apoio ou perda de progresso vendedor. PS não prova fundo e pode estar ausente ou ser pouco distinguível.
3. **Selling Climax (SC), se os critérios forem atendidos:** episódio de venda intensa, frequentemente com spread/volume elevados e resposta de recuperação. Volume elevado isolado não basta; o resultado e a reação posterior importam.
4. **Automatic Rally (AR), quando ocorrer:** reação que ajuda a formar uma referência para o TR. A magnitude e a resposta devem ser observadas; um movimento curto não delimita automaticamente um TR robusto.
5. **Secondary Test (ST) ou teste posterior:** retorno à área do SC/suporte para avaliar se a oferta continua presente. Menor spread/volume e menor progresso vendedor podem apoiar redução da oferta, mas dependem de comparação justa e qualidade do feed.
6. **Spring e Test, quando aplicáveis:** uma excursão abaixo do suporte com retorno à faixa pode ser classificada como Spring somente quando o suporte/TR anterior está delimitado e a sequência subsequente sustenta essa leitura. O teste posterior, se distinto, precisa ser uma observação separada; Spring não é requisito universal.
7. **SOS ou mudança progressiva do comportamento:** avanço ascendente com resultado e estrutura que mostrem demanda mais eficaz. O simples candle verde ou primeiro rally não é suficiente.
8. **LPS e/ou reteste de referência:** reação subsequente que demonstra menor oferta e preserva a melhoria estrutural. A ocorrência de LPS depende do contexto e não deve ser atribuída a toda correção.
9. **Confirmação da transição/reversão:** sequência de topos/fundos ascendentes e incapacidade de retomar a tendência de baixa anterior. A classificação macro só ocorre quando a estrutura da escala maior também se altera.

A sequência pode ser incompleta, ter eventos ausentes, ou apresentar ordem e profundidade diferentes. Registrar a evidência ausente, sem forçar uma esquemática canônica.

### 5.3 Caminho sem clímax clássico

Uma reversão bullish pode desenvolver-se sem SC claramente identificável. Nessa hipótese, não renomear o último candle de baixa como clímax. Procurar evidência acumulada:

- sucessivos movimentos descendentes conseguem cada vez menos progresso, apesar de esforço comparável ou elevado;
- reações ascendentes tornam-se relativamente mais amplas, sustentadas ou estruturalmente relevantes;
- as retrações seguintes não recuperam a eficácia vendedora anterior;
- a sequência de swings deixa de produzir novos fundos confirmados e passa a desenvolver fundos mais altos/topos mais altos;
- tentativas posteriores de queda falham em recuperar aceitação abaixo da estrutura rompida, enquanto a demanda demonstra continuidade.

O curso contém exemplos em que uma quebra de linha ou sinal inicialmente baixista perde valor por falta de continuidade descendente, enquanto comportamento subsequente de topos/fundos e volume favorece uma interpretação de demanda mais eficaz (SRC-WYK-REV-001, Section 15M). Isso sustenta a cautela contra regras mecânicas, não um padrão universal sem clímax.

**Critério de prudência:** se houver apenas queda mais lenta, candles menores ou divergência isolada, sem reação e sem mudança estrutural posterior, classificar como possível desaceleração/pausa, não como reversão bullish confirmada.

## 6. Contribuição bearish — reversão de alta para baixa

### 6.1 Hipótese funcional

Após uma tendência de alta, a oferta pode começar a obter melhor resultado contra a demanda. A hipótese bearish se fortalece quando os avanços perdem progresso, surgem reações descendentes relevantes, ralis posteriores não conseguem retomar a força anterior e a estrutura passa a produzir topos/fundos descendentes. O processo pode ocorrer com BC ou sem clímax clássico.

### 6.2 Caminho com clímax de compra

Uma sequência possível, não obrigatória, é:

1. **Contexto de alta anterior:** sequência de topos/fundos ascendentes e avanço sustentado. Delimitar a estrutura que precisa falhar para sustentar hipótese bearish.
2. **Preliminary Supply (PSY), se identificável:** primeiros sinais de maior oferta, menor progresso ou dificuldade de sustentar novos avanços. PSY não prova topo e pode não ser discernível.
3. **Buying Climax (BC), se os critérios forem atendidos:** episódio de demanda intensa com resposta de oferta, frequentemente associado a volume/spread elevados e dificuldade de sustentar máximas. Volume elevado ou candle de alta amplo, isoladamente, não define BC.
4. **Automatic Reaction (AR), quando ocorrer:** reação descendente que ajuda a delimitar a faixa e revela se a oferta consegue deslocar o preço. AR não confirma sozinha distribuição ou reversão macro.
5. **Secondary Test (ST) ou teste posterior:** retorno à região de máximas/BC para verificar se a demanda continua. Menor progresso ascendente, spread/volume reduzidos ou falha de aceitação podem apoiar enfraquecimento da demanda.
6. **UT/UTAD, se aplicável:** tentativa acima da resistência do TR seguida de retorno e falha em sustentar. UTAD requer contexto de distribuição e desenvolvimento tardio; qualquer pavio acima de um topo não é UTAD. Não é requisito universal.
7. **SOW ou mudança progressiva do comportamento:** movimento descendente com resultado que alcance/rompa suporte relevante e demonstre eficácia da oferta. A quebra deve ser avaliada por aceitação, continuidade e resposta, não por penetração intrabar isolada.
8. **LPSY e/ou reteste de suporte:** rali posterior fraco, com dificuldade para recuperar estrutura ou antiga área de suporte, pode mostrar oferta novamente dominante. LPSY não é todo lower high.
9. **Confirmação da transição/reversão:** sucessão de topos/fundos descendentes e incapacidade de retomar a tendência de alta precedente. A classificação macro exige mudança na estrutura maior, não apenas um SOW micro.

### 6.3 Caminho sem clímax clássico

Uma reversão bearish também pode ocorrer sem BC claramente identificável. A pesquisa deve procurar evidência convergente, sem inventar um clímax:

- ralis sucessivos produzem cada vez menos progresso ou falham antes de superar resistências anteriores;
- reações descendentes tornam-se mais amplas, rápidas ou estruturalmente relevantes;
- tentativas de alta não recuperam os níveis perdidos ou mostram deterioração de resultado preço-volume;
- fundos relevantes são rompidos e os retestes não recuperam a estrutura anterior;
- a sequência de swings passa a formar topos mais baixos e fundos mais baixos, com a oferta mantendo progresso.

Wyckoff Analytics descreve uma distribuição cuja fase inicial pode terminar sem ação climática, por esgotamento da demanda: cada rali demonstra menor spread/volume e menor progresso ascendente (SRC-WYK-REV-003). Essa formulação apoia a possibilidade de transição sem BC, mas não autoriza declarar BC retrospectivamente nem permite concluir que todo topo lento seja distribuição.

**Critério de prudência:** diminuição de volume nos ralis pode ter múltiplas causas; sem reações descendentes eficazes, falha estrutural e incapacidade de retomada da alta, manter a hipótese como enfraquecimento/pausa ou `INDETERMINADO`.

## 7. Papel funcional dos eventos e de suas respostas

| Evento/conceito | Contribuição potencial na reversão | Condição/contexto essencial | Não concluir automaticamente |
|---|---|---|---|
| PS / PSY | Primeira evidência possível de mudança no comportamento do lado oposto. | Movimento antecedente pronunciado e alteração observável de esforço/resultado. | Que o extremo foi formado ou que a reversão está confirmada. |
| SC / BC | Clímax possível, com resposta contrária relevante. | Esforço elevado e resultado/resposta coerentes; contexto extremo. | Que qualquer candle de volume alto é clímax, ou que clímax sempre ocorre. |
| AR | Mostra que o lado oposto conseguiu gerar reação e ajuda a delimitar referência. | Resposta posterior ao evento de stopping action ou à pressão anterior. | Que uma reação isolada encerra a tendência. |
| ST | Testa se a pressão que dominava ainda persiste na região de referência. | Comparação com evento anterior e reação claramente observável. | Que volume menor sozinho prova oferta/demanda absorvida. |
| Spring / Test | Pode revelar falha de oferta abaixo do suporte e retorno à faixa. | TR e suporte previamente delimitados; retorno e resposta subsequente. | Que todo sweep abaixo de mínima é Spring ou que Spring seja obrigatório. |
| UT / UTAD | Pode revelar falha de demanda acima de resistência. | TR/contexto de distribuição e retorno/falha em sustentar. | Que todo wick acima de máxima é UTAD ou que UTAD seja obrigatório. |
| SOS | Pode marcar aumento de eficácia da demanda na transição bullish. | Avanço relevante e progressão frente à resistência/estrutura. | Que todo rally é SOS ou que SOW/SOS são confirmadores universais únicos. |
| SOW | Pode marcar aumento de eficácia da oferta na transição bearish. | Deslocamento descendente relevante, suporte/contexto e resposta. | Que todo rompimento de fundo intrabar é SOW confirmado. |
| LPS | Pode mostrar oferta menor em reação após força bullish. | Contexto SOS/força ou melhoria estrutural; resposta da retração. | Que toda correção é LPS. |
| LPSY | Pode mostrar demanda fraca após fraqueza bearish. | SOW/teste e rally subsequente incapaz de recuperar estrutura. | Que qualquer lower high é LPSY. |
| Mudança de caráter/comportamento | Descreve que o comportamento recente diverge do regime precedente. | Critério explícito de mudança de swing, esforço/resultado e continuidade. | Que a terminologia tem uma única definição universal ou substitui a confirmação macro. |

### 7.1 Evento candidato, confirmação e consequência

- **Candidato:** observação apresenta parte das características de um evento, mas pré-condições, localização ou resposta ainda não foram demonstradas.
- **Confirmado no nível do evento:** as condições específicas e a resposta exigida para aquele rótulo estão disponíveis sem usar dados futuros.
- **Transição sustentada:** além do evento, existe mudança intermediária reproduzível que enfraquece a tendência antiga.
- **Reversão macro classificada:** a estrutura maior demonstra progressão contrária e falha persistente de retomada da direção antiga.

A confirmação de um evento não se propaga automaticamente para os níveis seguintes. Se evento e consequência não forem observados, não completar a sequência por hindsight.

## 8. Assimetria bullish/bearish e ausência de simetria presumida

Os caminhos de reversão são comparáveis, mas não espelhados por definição. A velocidade e forma da pressão vendedora/compra, duração de reações, volume e resposta a testes podem diferir por regime, liquidez, horário e instrumento. A tabela é um guia de perguntas, não uma afirmação de assimetrias já medidas.

| Dimensão | Reversão bullish após baixa | Reversão bearish após alta | Estado do conhecimento nesta pesquisa |
|---|---|---|---|
| Pressão antecedente | Oferta vinha produzindo progresso descendente. | Demanda vinha produzindo progresso ascendente. | Descrição estrutural; intensidade deve ser medida. |
| Falha inicial | Vendas deixam de obter progresso equivalente; quedas falham. | Compras deixam de obter progresso equivalente; ralis falham. | Hipótese de perda de eficácia, não prova de absorção por agente específico. |
| Clímax | SC, quando condições estão presentes. | BC, quando condições estão presentes. | Opcional; não inferir por volume isolado. |
| Reação | AR e swings ascendentes. | AR e swings descendentes. | Comparar magnitude/resultado ao antecedente; não impor simetria. |
| Teste | Oferta reexaminada perto do suporte ou após Spring. | Demanda reexaminada perto da resistência ou após UT/UTAD. | Teste pode ocorrer sem Spring/UTAD; definição é contextual. |
| Mudança de estrutura | Fundos e topos ascendentes, rompimento/aceitação e resposta. | Topos e fundos descendentes, perda/aceitação e resposta. | A estrutura maior precisa confirmar; swing micro não basta. |
| Não confirmação | Oferta retoma progresso e novos fundos são aceitos. | Demanda retoma progresso e novos topos são aceitos. | Evidência refutadora deve ser registrada em tempo real. |

## 9. Condições de fortalecimento, enfraquecimento, invalidação e reclassificação

| Estado | Reversão bullish | Reversão bearish |
|---|---|---|
| **Fortalece** | Reações ascendentes ganham resultado; testes mostram menor eficácia vendedora; antigos fundos deixam de ser renovados; estrutura progride em topos/fundos ascendentes; retestes sustentam zonas recuperadas. | Reações descendentes ganham resultado; testes mostram menor eficácia compradora; antigos topos deixam de ser renovados; estrutura progride em topos/fundos descendentes; retestes falham abaixo de zonas perdidas. |
| **Enfraquece** | Rally perde continuidade; retorno profundo à baixa; volume/preço contradiz leitura de teste; estrutura ascendente não se sustenta. | Queda perde continuidade; recuperação forte acima da estrutura; volume/preço contradiz leitura de teste; estrutura descendente não se sustenta. |
| **Invalida** | A tendência de baixa retoma aceitação e progresso estrutural, apagando a alegada mudança; suporte-chave definido antes do evento falha sem recuperação compatível. | A tendência de alta retoma aceitação e progresso estrutural, apagando a alegada mudança; resistência-chave definida antes do evento é superada e sustentada. |
| **Reclassifica** | De reversão para correção/pausa se a alta não evoluir; para range/transição se não houver direção clara; para indeterminado se dados ou estrutura forem insuficientes. | De reversão para correção/pausa se a baixa não evoluir; para range/transição se não houver direção clara; para indeterminado se dados ou estrutura forem insuficientes. |

**Regra temporal:** os níveis, limites e condições de invalidação devem ser registrados antes de observar o resultado posterior. Não reposicionar suporte/resistência ou reinterpretar um evento para preservar a tese após uma falha.

## 10. Estados de espera e casos em que não classificar

A ausência de evidência não deve ser convertida em uma direção por obrigação. Usar estados explícitos:

- `AGUARDAR_MACRO`: a tendência antecedente, o regime ou o cenário maior não estão claros.
- `AGUARDAR_LOCALIZACAO`: existe hipótese de transição, mas o preço está no centro de range ou longe da área em que a leitura poderia ser examinada.
- `AGUARDAR_BORDA`: preço aproxima-se de suporte/resistência/TR, mas o teste e sua resposta ainda não ocorreram.
- `AGUARDAR_RESOLUCAO`: compressão, tentativa de rompimento ou retorno à faixa ainda não resolveu a direção.
- `AGUARDAR_RETESTE`: deslocamento ocorreu, mas falta a reação/aceitação subsequente necessária à hipótese específica.
- `SEM_LEITURA_OPERACIONAL`: limites, dados ou estrutura não permitem classificação reproduzível.
- `BLOQUEAR_MICRO` / `NAO_CLASSIFICAR`: um evento isolado está no centro de faixa, em chop, sem antecedente, com dados insuficientes ou com confirmação dependente de informação futura.

Casos típicos para não classificar como reversão:

1. Um primeiro rally após queda ou uma primeira reação após alta, sem resposta subsequente.
2. Uma única barra de volume elevado, sem relação consistente entre esforço, resultado, localização e reação.
3. Um pavio que atravessa uma máxima/mínima sem TR previamente delimitado nem resposta que satisfaça Spring/UT/UTAD.
4. Uma quebra de linha de tendência sem continuidade; o comportamento posterior pode negar a leitura inicial.
5. Uma sequência lateral que pode ser pausa, reacumulação, redistribuição, distribuição/acumulação primária ou range neutro ainda não resolvido.
6. Perda temporária de progresso por redução de volatilidade/atividade, sem reação contrária eficaz.
7. Divergência entre venues ou instrumentos sem regra de sincronização/seleção anterior.
8. Indicadores derivados do mesmo trade/barra tratados como confluências independentes.
9. Evento significativo no centro de range sem vantagem de localização e sem estrutura superior alinhada.
10. Resultado aparente só identificável retrospectivamente, com critérios de início/confirmador definidos depois do movimento.

## 11. Falhas, falsos positivos e explicações alternativas

| Aparência | Leitura tentadora | Explicação concorrente/controle |
|---|---|---|
| Volume muito alto após longa queda | SC e fundo definitivo | Liquidação, notícia, troca de venue, rollover, evento isolado ou continuação de venda com grande participação; avaliar reação e continuidade. |
| Volume muito alto após longa alta | BC e topo definitivo | Aceleração de demanda/price discovery ou liquidez pontual; avaliar se o preço sustenta novos máximos e como reage depois. |
| Rally grande após baixa | SOS e reversão | Short covering, correção violenta ou squeeze sem mudança estrutural de maior escala. |
| Queda grande após alta | SOW e reversão | Correção, desalavancagem ou evento exógeno; verificar aceitação e falha de recuperação. |
| Pavio abaixo do suporte | Spring | Sweep/stop run descritivo, erro de feed, baixa liquidez ou breakout ainda não resolvido. Spring exige contexto e comportamento posterior. |
| Pavio acima da resistência | UT/UTAD | Excursão isolada, ruído ou continuação acima; verificar contexto de distribuição e retorno. |
| Menor volume nas quedas/rallis | Oferta/demanda desapareceu | Mudança de atividade, sessão, venue ou composição dos participantes; volume menor não identifica sozinho o lado dominante. |
| Linha de tendência rompida | Reversão concluída | Rompimento sem follow-through; observar swings, reação e esforço/resultado posteriores. |
| Topos/fundos locais alterados | Novo regime macro | Estrutura micro/intermediária pode estar inserida em tendência macro ainda intacta. |
| Sinal de livro ou OI | Confirmação independente | Métricas podem derivar de trades/preços correlacionados, mudar de venue e sofrer limitações de snapshot/aggregação. |

**Princípio adversarial:** procurar a melhor explicação alternativa e evidência contrária. A hipótese só se fortalece se sobreviver à possibilidade de correção, pausa, short covering, liquidação, evento externo, mudança de feed ou ruído de baixa liquidez.

## 12. Anti-double-counting e dependência entre evidências

1. **Clímax e barra de maior volume:** SC/BC e volume extremo podem descrever a mesma observação. Volume, spread, fechamento e range dessa barra são atributos correlacionados, não quatro confirmações.
2. **Clímax e reação:** SC/BC e AR são eventos distintos se a reação ocorrer depois; não os fundir, mas registrar dependência temporal e não contar como confirmações independentes sem explicar a relação.
3. **Spring e Test:** quando o teste posterior é uma nova observação temporal e estruturalmente delimitada, registrar como etapa subsequente. Se o nome Test apenas descreve a mesma excursão/retorno, manter um `underlying_observation_id` com atributos relacionados.
4. **UT/UTAD e falso rompimento:** o rótulo Wyckoff é uma classificação contextual do mesmo evento de preço. Não somar o mesmo pavio, falha e retorno como três eventos independentes.
5. **SOS e quebra de resistência; SOW e quebra de suporte:** quando descrevem a mesma perna, são rótulos/atributos relacionados, não evidência independente.
6. **Change of Character e mudança de swing:** se ambos se referem ao mesmo deslocamento que quebra a estrutura anterior, vincular à mesma observação subjacente; só separar quando houver critérios/tempos distintos.
7. **LPS/LPSY e reteste:** podem nomear a mesma reação posterior à força/fraqueza; não duplicar.
8. **Macro, intermediário e micro:** mesma excursão em três timeframes é a mesma ocorrência física com resoluções diferentes; registrar hierarquia, não triplicar confirmação.
9. **Indicadores de fluxo:** delta/CVD, volume, agressão e footprint podem derivar dos mesmos negócios. A informação incremental deve ser demonstrada, não assumida.
10. **Spot, perp e exchanges:** feeds relacionados por arbitragem não são observações independentes automaticamente; diferenças de instrumento, contrato e venue também impedem tratá-los como intercambiáveis.

Usar os campos e ligações já previstos nos documentos predecessores, especialmente `underlying_observation_id`; não criar um segundo mecanismo paralelo de identidade de evento.

## 13. Bitcoin: limites de aplicação nesta subetapa

A metodologia Wyckoff estudada tem origem principal em materiais de mercado de ações. A leitura foi aplicada aqui como pesquisa conceitual, não como regra já validada para BTC.

- BTC negocia 24/7 e tem liquidez distribuída por venues, pares, spot, futuros e perpétuos. Um clímax aparente em uma única exchange não representa automaticamente o mercado agregado.
- Volume de spot, contratos e notional têm unidades diferentes. OI, funding, basis, liquidações e preço mark/index são camadas auxiliares, não substitutos diretos de volume ou resposta de preço no instrumento analisado.
- Estudos de fragmentação de order books, liquidez por exchange, price discovery e wash trading sustentam cautela sobre qualidade e representatividade dos dados. Não demonstram que padrões Wyckoff de reversão funcionem em BTC.
- Spikes de volume podem refletir liquidações, notícia, mudança de sessão, arbitragem, microestrutura, feed incompleto ou atividade local. Atribuição de intenção ou manipulação exige evidência independente.
- Sem feed, instrumento, venue, par, timezone, unidade de volume, granularidade e regra de sincronização, o caso pode ser `INDETERMINADO`.

**Especificação mínima para pesquisa futura:** ativo/par; instrumento e multiplicador; venue; tipo de preço (last/mark/index); OHLCV e unidade do volume; timestamp e timezone; trades e correções; livro L2/L3 e frequência; OI/funding/basis/liquidações se utilizados; cobertura, lacunas, duplicatas e revisão de dados; níveis estruturais com timestamp de definição; primeiro momento em que os critérios de classificação estavam disponíveis.

A investigação específica de limitações, transferibilidade, venues e instrumentos BTC é a PH-02.7; esta seção apenas impede extrapolações indevidas enquanto o dossiê de reversão é construído.

## 14. Hipóteses operacionais falsificáveis — não testadas

| ID | Hipótese | Variáveis observáveis | Evidência que apoiaria | Evidência que enfraqueceria/refutaria | Status |
|---|---|---|---|---|---|
| H-WYK-REV-001 | Exigir reação e resposta subsequente após evento de stopping action reduz classificações prematuras de reversão em comparação com classificar pelo extremo/clímax isolado. | Timestamp do clímax candidato, reação, testes, retestes, estrutura posterior e mudanças de rótulo. | Menos falsos positivos sem atraso excessivo ou perda desproporcional de transições. | Falsos positivos não caem ou a confirmação só é possível com hindsight. | HIPÓTESE — NÃO TESTADA |
| H-WYK-REV-002 | Reversões sem SC/BC podem ser classificadas com estabilidade quando há perda progressiva de eficácia do regime anterior e progressão estrutural contrária. | Esforço/resultado por swing, reação, topos/fundos, testes e aceitação/rejeição por timestamp. | Concordância interanalista e estabilidade similares a casos com clímax, usando critérios pré-registrados. | Rótulos dependem de seleção retrospectiva ou não são reproduzíveis entre analistas. | HIPÓTESE — NÃO TESTADA |
| H-WYK-REV-003 | Spring/UT/UTAD não são necessários em todos os casos de reversão; sua presença pode caracterizar apenas subgrupos condicionais a TR e localização. | Existência de TR, evento candidato, critérios de retorno, sequência e resultado posterior. | Casos sem Spring/UTAD ainda satisfazem critérios independentes de transição e reversão. | Todos os casos válidos dependem de tais eventos sob definição pré-registrada; ou sua classificação não é replicável. | HIPÓTESE — NÃO TESTADA |
| H-WYK-REV-004 | Separar confirmação micro, transição intermediária e reversão macro reduz confusão entre correção e mudança de regime. | Rótulos por escala, timestamp de classificação, swings e estado posterior. | Menor reclassificação tardia e melhor concordância por escala. | Separação não melhora estabilidade ou é aplicada retrospectivamente. | HIPÓTESE — NÃO TESTADA |
| H-WYK-REV-005 | Critérios bullish e bearish de reversão têm assimetrias observáveis e não devem ser espelhados sem teste. | Duração, amplitude, spread, volume, resposta a testes, swings e regime por direção. | Diferenças robustas em múltiplas amostras/venues e sensibilidade limitada. | Assimetrias desaparecem em amostras independentes ou são artefatos de limiares ajustados. | HIPÓTESE — NÃO TESTADA |
| H-WYK-REV-006 | Critérios de qualidade de dados e venue alteram a estabilidade da classificação de clímax/testes em BTC. | Classificações por exchange/instrumento, unidade de volume, sincronização e dados ausentes. | Divergências explicáveis por feed/venue e melhora com procedimento pré-registrado. | Divergências são irreplicáveis ou a escolha de feed é feita após conhecer o resultado. | HIPÓTESE — NÃO TESTADA |

### 14.1 Desenho mínimo de teste posterior

1. Registrar previamente definições de tendência antecedente, clímax, evento de reação, teste, Spring/UT/UTAD, SOS/SOW e mudança estrutural; declarar quais são opcionais.
2. Definir separadamente o momento de classificação do evento micro, da transição intermediária e da reversão macro.
3. Escolher instrumentos, venues, pares, períodos, granularidade, timezone e regras de qualidade de dados antes de selecionar exemplos.
4. Construir amostras bullish e bearish separadas, com controles: correções fortes, ranges neutros, continuação após clímax, rompimentos falhos, reversões sem clímax e casos indeterminados.
5. Fazer rotulagem por timestamp, cegando os analistas quanto ao resultado futuro sempre que possível; medir concordância interanalista.
6. Incluir casos sem clímax sem renomeá-los como SC/BC; incluir também casos com clímax que não resultaram em reversão.
7. Agrupar evidências correlacionadas pelo `underlying_observation_id`; testar ablações para verificar se cada dimensão acrescenta informação distinta.
8. Medir falsos positivos, reclassificação, tempo até confirmação, duração da transição, estabilidade entre venues e métricas descritivas de resultado, sem interpretar isso automaticamente como edge.
9. Separar calibração, validação e OOS temporalmente; controlar lookahead, data snooping, múltiplas hipóteses e seleção de exemplos.
10. Só estudar execução líquida em etapa posterior, com custos, spread, slippage, funding, latência e regras financeiras explicitamente delimitadas. Isso está fora desta subetapa.

## 15. Checklist de aceite PH-02.6

- [x] Reversão foi separada de correção, pausa, transição e continuação.
- [x] Variantes bullish e bearish foram examinadas separadamente, sem presumir simetria.
- [x] Caminhos com SC/BC e sem clímax clássico foram tratados sem renomear eventos incorretamente.
- [x] PS/PSY, SC/BC, AR, ST, Spring, Test, UT/UTAD, SOS/SOW, LPS/LPSY e mudança estrutural foram contextualizados.
- [x] Spring, UT e UTAD permanecem opcionais e condicionais ao contexto; não são requisitos universais.
- [x] Evento micro, transição intermediária e reversão macro possuem critérios separados.
- [x] Fortalecimento, enfraquecimento, invalidação e reclassificação foram explicitados.
- [x] Casos de espera, não classificação, falsos positivos e explicações alternativas foram incluídos.
- [x] Anti-double-counting e dependências por observação subjacente foram explicitados.
- [x] Limitações específicas de BTC e dados foram delimitadas sem alegar transferibilidade validada.
- [x] Hipóteses falsificáveis, variáveis e evidências refutadoras foram listadas como não testadas.
- [x] Não foram definidos setup integrado, entrada, stop, alvo, sizing, alavancagem ou execução.
- [x] Não foi declarado backtest, replay, OOS, resultado estatístico ou edge.

**Resultado documental proposto:** `T-SCH-006 = PASS DOCUMENTAL` para a cobertura metodológica da contribuição Wyckoff para reversão. Este resultado avalia presença, rastreabilidade e coerência documental; não valida taxa de acerto, edge nem aplicabilidade a BTC.

## 16. Relação com os predecessores e próximo passo

- **DOC-WYCKOFF-00:** fornece o modelo de oferta/demanda, causa/efeito, esforço/resultado e vocabulário operacional.
- **DOC-WYCKOFF-01:** fornece contexto macro, tendências, TR, lateralizações e estados de espera; este documento exige que a tendência antecedente seja delimitada antes de afirmar reversão.
- **DOC-WYCKOFF-02:** fornece as fichas dos eventos micro; este documento define a função desses eventos na hipótese de reversão sem duplicar suas definições básicas.
- **DOC-WYCKOFF-03:** separa confirmação micro, desenvolvimento intermediário e hipótese macro; esta distinção foi mantida.
- **DOC-WYCKOFF-04:** trata continuação após reacumulação/redistribuição; a presente entrega trata transição e reversão e não reclassifica retroativamente a continuação.
- **DOC-COMMON-01 a DOC-COMMON-04:** fornecem protocolo, taxonomia, epistemologia e modelo de confirmação/invalidação; aplicados como estrutura de pesquisa, não como regra de execução.

**Próxima subetapa:** PH-02.7 — aprofundar BTC e limitações de transferência: mercado 24/7, venues, spot/perp/futuros, liquidez fragmentada, volume, dados de livro, price discovery, qualidade dos dados e condições em que a leitura Wyckoff não pode ser generalizada. Não iniciar PH-02.8/02.9 nem declarar PH-02 concluída nesta etapa.

## 17. Referências bibliográficas

- Wyckoff, Richard D. *The Richard D. Wyckoff Course in Stock Market Science and Technique*. Section 7M; Section 15M; Section 19M, “How to Determine the Position of an Individual Stock”; Section 20M, “Buying and Selling Tests”. Espelho digital de terceiro: https://studylib.net/doc/27208971/wyckoff---course (acesso em 2026-12-25; marcas de copyright de 1931/1937 no texto consultado; edição/transcrição não autenticada contra exemplar oficial).
- Wyckoff Stock Market Institute. “Richard D. Wyckoff Course”. https://wyckoffstockmarketinstitute.com/course/ (acesso em 2026-12-25; página institucional sobre a data do curso e expansão didática posterior).
- Wyckoff Stock Market Institute; Butterfield, Todd. “Glossary of Terms”. 2022-06-10. https://wyckoffsmi.com/lessons/glossary-3-2/ (acesso em 2026-12-25).
- Wyckoff Analytics. “Wyckoff Method: Real Rules of the Game”. https://www.wyckoffanalytics.com/wyckoff-method/ (acesso em 2026-12-25).
- Wyckoff Analytics. “The Wyckoff Method: A Tutorial”, republicado/atribuído em ChartSchool. https://chartschool.stockcharts.com/table-of-contents/market-analysis/wyckoff-analysis-articles/the-wyckoff-method-a-tutorial (acesso em 2026-12-25; trechos compartilhados com Wyckoff Analytics não contados como fonte independente).
- S&P Global. “A dive into liquidity demographics for crypto asset trading”. https://www.spglobal.com/en/research-insights/special-reports/liquidity-demographics-for-crypto-asset-trading (acesso em 2026-12-25; fonte de limites de liquidez/fragmentação, não de eficácia Wyckoff).
- Jeon, Y.; Samarbakhsh, L.; Hewitt, K. “Fragmentation in the Bitcoin market: Evidence from multiple coexisting order books”. *Finance Research Letters* 39 (2021), 101654. https://doi.org/10.1016/j.frl.2020.101654.
- Brauneis, A.; Mestel, R.; Riordan, R.; Theissen, E. “Bitcoin unchained: Determinants of cryptocurrency exchange liquidity”. *Journal of Empirical Finance* (2022). https://doi.org/10.1016/j.jempfin.2022.08.004.
- Frino, A.; Gaudiosi, R.; Webb, R. I.; Zhou, Z. I. “Price Discovery in Bitcoin Spot or Futures? The Jury Is Out”. *Journal of Futures Markets* 45(4) (2025), 269–288. https://doi.org/10.1002/fut.22560.
- Cong, L. W.; Li, X.; Tang, K.; Yang, Y. “Crypto Wash Trading”. NBER Working Paper 30783 (2022); publicado em *Management Science* 69(11) (2023). https://www.nber.org/papers/w30783.
- Le Pennec, G.; Fiedler, I.; Ante, L. “Wash trading at cryptocurrency exchanges”. *Finance Research Letters* 43 (2021), 101982. https://doi.org/10.1016/j.frl.2021.101982.

---

**Estado final desta entrega:** `READY_FOR_REVIEW`. `DOC-WYCKOFF-05` não foi homologado pelo usuário. `PH-02` permanece `IN_PROGRESS`; próxima subetapa autorizada após esta entrega: PH-02.7.