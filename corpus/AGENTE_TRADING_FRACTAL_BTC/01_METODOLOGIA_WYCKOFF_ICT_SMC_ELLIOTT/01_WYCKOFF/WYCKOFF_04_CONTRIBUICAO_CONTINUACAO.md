---
document_id: DOC-WYCKOFF-04
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-02
subphase_id: PH-02.5
version: 1.0
created_at: 2026-12-25T00:48:07-04:00
status: APPROVED_BY_USER
epistemic_status: EXTERNAL_WITH_INFERENCES_AND_UNTESTED_HYPOTHESES
owner: ChatGPT research
purpose: Documentar a contribuição própria da metodologia Wyckoff para formular, sustentar, enfraquecer e reclassificar hipóteses de continuação bullish e bearish após reacumulação e redistribuição, sem criar setup integrado ou instruções de execução.
dependencies: [DOC-WYCKOFF-00, DOC-WYCKOFF-01, DOC-WYCKOFF-02, DOC-WYCKOFF-03, DOC-COMMON-01, DOC-COMMON-02, DOC-COMMON-03, DOC-COMMON-04]
required_inputs: [WYCKOFF_00_MODELO_OPERACIONAL_E_TERMINOLOGIA.md v1.0, WYCKOFF_01_MACRO.md v1.0, WYCKOFF_02_MICRO.md v1.0, WYCKOFF_03_PONTE_MACRO_MICRO.md v1.0, DOC-COMMON-01 a DOC-COMMON-04 v3.0]
not_consulted_by_design: [SOT/Bot repositories and internal files, REGISTRO_OFICIAL_REPOSITORIOS_REFERENCIA.md, DOSSIE_INICIAL_CONCILIACAO_WYCKOFF_PO3_ICT_COM_SOT.md, GPT_CLOUD_CODE_RECOMMENDATION_HANDOFF_PROTOCOL_RHP.md]
next_step: PH-02.6 — contribuição Wyckoff para reversão, mantendo separação entre continuação, reversão e transição.
---

# WYCKOFF 04 — CONTRIBUIÇÃO PARA CONTINUAÇÃO

## 1. Pergunta, escopo e conclusão executiva

**Pergunta:** em que condições a leitura Wyckoff sustenta a hipótese de que uma tendência previamente estabelecida está apenas pausando — por meio de reacumulação em uma tendência maior de alta ou redistribuição em uma tendência maior de baixa — e quais observações posteriores distinguem essa hipótese de distribuição, acumulação, transição, range sem classificação ou simples ruído?

Este documento investiga a contribuição metodológica individual de Wyckoff para continuação. Ele não define um setup executável, não combina escolas, não prescreve entrada, stop, alvo, sizing, alavancagem ou gestão, e não antecipa a PH-02.6 (reversão).

**Conclusão central:** reacumulação e redistribuição são hipóteses estruturais e contextuais, não rótulos automáticos de qualquer lateralização. A hipótese bullish depende de uma tendência de alta antecedente que continue estruturalmente defensável, de uma pausa/range cuja evolução mostre oferta relativamente menos eficaz e de retomada de força acompanhada por reações/testes que preservem a estrutura. A hipótese bearish depende de uma tendência de baixa antecedente ainda defensável, de pausa/range cuja evolução mostre demanda relativamente menos eficaz e de retomada de fraqueza confirmada por rallies posteriores incapazes de recuperar a estrutura.

A forma visual do range, isoladamente, tem baixo poder discriminatório. Em particular, a Fase A de uma reacumulação pode parecer distribuição; a Fase A de uma redistribuição pode parecer acumulação. A distinção emerge — quando emerge — da combinação do contexto anterior, da progressão dos swings, da resposta preço-volume nos testes e do que o preço faz depois deles. A própria literatura especializada recomenda que a resposta subsequente confirme, negue ou deixe em dúvida a leitura candidata. [FONTE] [EXTERNO] [INFERÊNCIA]

**Resultado documental:** o conteúdo sustenta a completude documental da contribuição para continuação (bullish e bearish), mas não demonstra taxa de acerto, vantagem estatística ou eficácia em Bitcoin. Todas as hipóteses empíricas permanecem `NÃO TESTADAS`.

**Registro negativo explícito:** nenhum backtest, replay, validação out-of-sample (OOS), teste estatístico ou experimento com dados BTC foi executado nesta entrega. Não há resultado empírico nem conclusão de edge.

## 2. Fronteiras epistemológicas e convenções

### 2.1 Quatro camadas que não devem ser confundidas

1. **Observação bruta:** o que ocorreu no preço, spread/amplitude, fechamento, volume, tempo, localização e sequência. Exemplo: “o preço recuou até a antiga resistência rompida, com amplitude menor e volume inferior ao avanço anterior”.
2. **Conceito Wyckoff:** nome atribuído por uma fonte/metodologia ao comportamento observado, como reaccumulation, redistribution, SOS, SOW, LPS, LPSY, Test ou BU/BUEC.
3. **Operacionalização de pesquisa:** regra explícita criada aqui para tornar a hipótese reproduzível e falsificável. Não é automaticamente uma regra original de Wyckoff.
4. **Resultado testado:** conclusão obtida somente após aplicação a dados com protocolo, amostra, timestamp de disponibilidade e métricas definidos. Não existe resultado desse tipo neste documento.

### 2.2 Marcadores

- `[FONTE]`: definição ou critério atribuível a uma fonte identificada.
- `[EXTERNO]`: informação de fonte externa usada como apoio, sem adoção automática como regra universal.
- `[INFERÊNCIA]`: interpretação que conecta contexto, evento e possível continuação.
- `[HIPÓTESE]`: proposição falsificável ainda não testada.
- `[NÃO VERIFICADO]`: evidência ou dado insuficiente para concluir.
- `[RESULTADO TESTADO]`: reservado a resultados de teste realmente executados; nenhum é declarado aqui.

### 2.3 Convenções semânticas

- **Reacumulação:** trading range interpretado como pausa dentro de tendência maior de alta, com hipótese de absorção/menor eficácia da oferta e posterior retomada do markup.
- **Redistribuição:** trading range interpretado como pausa dentro de tendência maior de baixa, com hipótese de absorção/menor eficácia da demanda e posterior retomada do markdown.
- **Distribuição:** hipótese de range associada à distribuição após tendência de alta; não é sinônimo de redistribuição.
- **Acumulação:** hipótese de range associada à construção de base antes de uma tendência de alta; não é sinônimo de reacumulação.
- **Continuação bullish/bearish:** descrição da hipótese de manutenção e retomada da tendência antecedente, não recomendação operacional.
- **Teste:** avaliação contextual da oferta ou da demanda numa região relevante. Não é sinônimo de sweep, inducement ou captura de liquidez.

O termo “redistribuição como espelho da reacumulação” aparece em fontes secundárias, mas não deve induzir simetria perfeita dos eventos, das fases ou da evidência. O próprio material especializado de Wyckoff descreve a Fase A de redistribuição como potencialmente semelhante ao começo de uma acumulação, devido ao clímax de venda no contexto de baixa maior; B–E podem então ser analisadas de modo semelhante à distribuição, com a orientação contextual invertida. [FONTE] [INFERÊNCIA]

## 3. Fontes e proveniência metodológica

### 3.1 Hierarquia e independência

A pesquisa inclui o texto do curso original de Richard D. Wyckoff como fonte primária metodológica para a distinção entre preparação de continuação após uma pausa e classificação neutra quando o quadro é duvidoso. A cópia digital localizada está hospedada por terceiro (StudyLib), embora o próprio texto apresente os avisos de copyright de 1931/1937; o Wyckoff Stock Market Institute confirma que o curso original foi escrito em 1931. Portanto, a proveniência textual é primária, mas a integridade/edição da cópia digital não foi autenticada diretamente por um arquivo editorial oficial. Essa limitação fica explícita e a fonte não é tratada como estudo empírico.

O tutorial do StockCharts declara que parte substancial do texto foi escrita pela equipe Wyckoff Analytics e reproduzida com permissão. Portanto, StockCharts e Wyckoff Analytics não são tratados como duas confirmações independentes quando sustentam a mesma passagem/linha argumentativa. O glossário do Wyckoff Stock Market Institute fornece uma segunda proveniência institucional para terminologia e relações entre eventos, embora também seja material educacional, não estudo empírico.

As fontes metodológicas consultadas são majoritariamente ilustradas em ações. Elas sustentam a descrição do vocabulário e da lógica Wyckoff, não a transferência automática desses critérios para BTC nem uma alegação de performance.

### 3.2 Fontes principais

**SRC-WYK-CONT-000 — Richard D. Wyckoff, *The Richard D. Wyckoff Course in Stock Market Science and Technique*, Section 19M, “How to Determine the Position of an Individual Stock”, pp. 1–3 (texto original com copyright indicado de 1931/1937).**
- Cópia digital consultada: https://studylib.net/doc/27208971/wyckoff---course (acesso em 2026-12-25; páginas 1–3 da Section 19M, reproduzidas como texto em plataforma de terceiro).
- Corroboração de proveniência: Wyckoff Stock Market Institute, página do curso original, https://wyckoffstockmarketinstitute.com/course/ (acesso em 2026-12-25), que declara que o curso original foi escrito em 1931 e que Robert Evans expandiu conceitos nas décadas de 1950/1960.
- Tipo/proveniência: fonte primária metodológica em cópia digital de terceiro; a página institucional corrobora a identidade/data do curso, mas não autentica especificamente a transcrição hospedada no StudyLib.
- Sustenta: a “Position 2” pode surgir, entre outras situações, num período de descanso após avanço anterior com evidência de absorção/reacumulação para novo avanço; “Position 4” pode surgir num período de descanso após declínio anterior com evidência de nova oferta/redistribuição para novo declínio. O texto também admite posição 2/4 a partir da progressão persistente de topos/fundos mesmo sem preparação prévia claramente visível. Em seguida, admite cancelar/reclassificar 2/4 e passar a “Neutral” quando a ação se torna duvidosa; uma posição neutra também é indicada quando preço/volume são contraditórios ou inconclusivos, ou quando há extrema apatia em faixa estreita sem tendência definida.
- Interpretação usada aqui: a relação “descanso após movimento anterior + evidência de absorção/novo suprimento” sustenta o núcleo condicional de reacumulação/redistribuição. A possibilidade de continuidade via swings persistentes sem um range clássico significa que continuação e “TR de reacumulação/redistribuição” não devem ser confundidos: pode haver continuidade sem classificar uma lateralização como TR Wyckoff.
- Limite: a Section 19M trata posição técnica de ações e conceitos de preparação/posição, não fornece limiares contemporâneos nem um algoritmo de classificação BTC; o espelho digital de terceiro não foi comparado página a página com exemplar físico/editorial autenticado. Não atribuir ao texto original de 1931 toda a terminologia de Creek/Jumping the Creek, associada pela própria página do instituto às expansões pedagógicas posteriores de Robert Evans.

**SRC-WYK-CONT-001 — Wyckoff Analytics, “Wyckoff Method: Real Rules of the Game”.**
- URL: https://www.wyckoffanalytics.com/wyckoff-method/
- Acesso: 2026-12-25.
- Tipo/proveniência: material didático metodológico especializado da Wyckoff Analytics.
- Sustenta: conceito de Trading Range como interrupção da tendência anterior e equilíbrio relativo; função das fases B–E; teste de oferta; SOS, LPS e BU; fases de distribuição; definição de SOW e LPSY; optionalidade de Spring e UTAD; reacumulações em níveis superiores durante a Fase E; Fase A de redistribuição semelhante à acumulação.
- Limite: linguagem do “Composite Man” é heurística do método e não evidencia identidade, coordenação ou intenção real de participantes; exemplos e explicações centrais são de ações.

**SRC-WYK-CONT-002 — Wyckoff Analytics, “Wyckoff Reaccumulation vs Distribution: How to Tell Which One You’re In”, publicado em 2026-09-28.**
- URL: https://www.wyckoffanalytics.com/wyckoff-reaccumulation-vs-distribution-how-to-tell-which-one-youre-in/
- Acesso: 2026-12-25.
- Tipo/proveniência: material educacional especializado da mesma organização de SRC-WYK-CONT-001.
- Sustenta: ambiguidade inicial entre reacumulação e distribuição; valor do contexto maior; comparação de volume nos recuos, evolução dos swings, teste de Fase C e resposta posterior; distinção entre teste candidato e movimento subsequente confirmador; optionalidade de Spring/UTAD.
- Limite: as “pistas” descritas são regras didáticas qualitativas, não limiares quantificados nem resultado de estudo estatístico; mesma organização de SRC-WYK-CONT-001, não contar como confirmação independente.

**SRC-WYK-CONT-003 — Wyckoff Stock Market Institute, glossário de termos, Todd Butterfield, 2022-06-10.**
- URL: https://wyckoffsmi.com/lessons/glossary-3-2/
- Acesso: 2026-12-25.
- Tipo/proveniência: glossário de instituição dedicada ao ensino da metodologia.
- Sustenta: definição de reacumulação como range dentro de tendência ascendente; relação SOS/JAC; LPS como reação com menor oferta relativa; LPSY condicionado ao SOW e à resposta subsequente; SOW como evidência de predomínio de oferta; necessidade de deixar em dúvida uma leitura quando o rally subsequente demonstra demanda forte.
- Limite: glossário de ensino, com formulações prescritivas e exemplos originados em ações; não é teste de resultados em BTC.

**SRC-WYK-CONT-004 — StockCharts ChartSchool, “The Wyckoff Method: A Tutorial”.**
- URL: https://chartschool.stockcharts.com/table-of-contents/market-analysis/wyckoff-analysis-articles/the-wyckoff-method-a-tutorial
- Acesso: 2026-12-25.
- Tipo/proveniência: tutorial de análise técnica; a página declara foco em ações. O material equivalente da Wyckoff Analytics informa que o conteúdo foi originalmente escrito pela equipe Wyckoff Analytics para ChartSchool e reproduzido com permissão.
- Sustenta: reacumulação dentro de tendência maior de alta, aparência de Fase A semelhante à distribuição, fases B–E menores/mais curtas em alguns casos, e critérios qualitativos para SOS, LPS, BU e estrutura de distribuição/redistribuição.
- Limite: não é fonte independente de SRC-WYK-CONT-001 para o conteúdo compartilhado; não valida transferência para BTC.

### 3.3 Fontes de microestrutura e qualidade de dados BTC

**SRC-BTC-CONT-001 — S&P Global, “A dive into liquidity demographics for crypto asset trading”.**
- URL: https://www.spglobal.com/en/research-insights/special-reports/liquidity-demographics-for-crypto-asset-trading
- Acesso: 2026-12-25. A análise de volume por exchange cobre 2023-01-03 a 2025-02-28.
- Tipo: pesquisa de microestrutura/liquidez de mercado cripto.
- Sustenta: fragmentação da liquidez e do volume por exchange, ativo e mercado/par; diferenças de preço em episódios localizados; necessidade de separar volume, spread, profundidade e slippage; profundidade varia entre mercados e venues.
- Limite: não investiga eventos Wyckoff nem testa continuação.

**SRC-BTC-CONT-002 — Jeon, Yoontae; Samarbakhsh, Laleh; Hewitt, Kenji, “Fragmentation in the Bitcoin market: Evidence from multiple coexisting order books”, Finance Research Letters 39, artigo 101654, publicado em 2021-03.**
- DOI: https://doi.org/10.1016/j.frl.2020.101654
- Acesso: 2026-12-25.
- Tipo: estudo acadêmico de microestrutura.
- Sustenta: análise consolidada de livros de ofertas de cinco exchanges, com dados intradiários de janeiro de 2017 a maio de 2019, encontrou fragmentação relevante e custos de mercado associados à execução em livros isolados.
- Limite: amostra histórica e período delimitado; não representa a configuração atual de todas as venues e não testa Wyckoff.

**SRC-BTC-CONT-003 — Brauneis, Alexander; Mestel, Roland; Riordan, Ryan; Theissen, Erik, “Bitcoin unchained: Determinants of cryptocurrency exchange liquidity”, Journal of Empirical Finance, dezembro de 2022.**
- DOI: https://doi.org/10.1016/j.jempfin.2022.08.004
- Acesso: 2026-12-25.
- Tipo: estudo acadêmico com dados de livro de ofertas BTC/USD em três exchanges.
- Sustenta: liquidez e spreads dependem de condições específicas da exchange, liquidez anterior no próprio venue, volatilidade e fatores ligados à rede; uma medição local não deve ser automaticamente generalizada para o mercado inteiro.
- Limite: período, exchanges e mercado BTC/USD delimitados; não testa Wyckoff.

**SRC-BTC-CONT-004 — Frino, Alex; Gaudiosi, Robert; Webb, Robert I.; Zhou, Z. Ivy, “Price Discovery in Bitcoin Spot or Futures? The Jury Is Out”, Journal of Futures Markets 45(4), pp. 269–288; primeira publicação em 2025-01-09.**
- DOI: https://doi.org/10.1002/fut.22560
- Acesso: 2026-12-25.
- Tipo: estudo acadêmico de descoberta de preços spot/futuros.
- Sustenta: divergências entre estudos anteriores dependem de medida, frequência de amostragem, janela, contratos futuros e exchanges spot; na amostragem de um segundo analisada, futuros geralmente lideraram mercados spot regulados, com variação intradiária.
- Limite: o resultado se refere às venues, instrumentos e período do estudo; não deve ser generalizado para todos os contratos perpétuos, exchanges ou momentos.

**SRC-BTC-CONT-005 — Cong, Lin William; Li, Xi; Tang, Ke; Yang, Yang, “Crypto Wash Trading”, NBER Working Paper 30783, dezembro de 2022; versão publicada em Management Science 69(11), 2023.**
- URL: https://www.nber.org/papers/w30783
- Acesso: 2026-12-25.
- Tipo: estudo quantitativo de integridade de volume.
- Sustenta: testes sistemáticos aplicados a 29 exchanges identificaram padrões consistentes com wash trading em exchanges não reguladas; a estimativa agregada reportada para esse grupo foi superior a 70% do volume declarado, na amostra estudada.
- Limite: não extrapolar a estimativa para todas as exchanges, todos os períodos ou todo o volume BTC; o estudo trata integridade de volume, não padrões Wyckoff.

**SRC-BTC-CONT-006 — Le Pennec, Guénolé; Fiedler, Ingo; Ante, Lennart, “Wash trading at cryptocurrency exchanges”, Finance Research Letters 43, artigo 101982, novembro de 2021.**
- DOI: https://doi.org/10.1016/j.frl.2021.101982
- Acesso: 2026-12-25.
- Tipo: estudo acadêmico sobre volume artificial em exchanges.
- Sustenta: para o conjunto específico de 12 exchanges analisadas, foram encontrados grupos com evidência de volume exagerado por wash trading e grupos mistos.
- Limite: amostra de 12 exchanges e período do estudo; as estimativas não devem ser projetadas para o mercado atual como taxa universal.

As fontes SRC-BTC-CONT-005 e 006 são evidências distintas, mas seus resultados não devem ser somados sem avaliar amostras, períodos e metodologias. Ambas demonstram que volume declarado não é necessariamente comparável nem suficiente como prova de participação/absorção.

## 4. Relação entre tendência precedente, Trading Range e hipótese de continuação

### 4.1 Regra estrutural de partida

[FONTE] Um Trading Range (TR) é analisado em relação à tendência que foi interrompida e à relativa condição de equilíbrio entre oferta e demanda. O range constitui o ambiente em que a escola avalia uma possível causa para o movimento subsequente; sua mera existência não identifica acumulação, distribuição, reacumulação ou redistribuição.

[FONTE PRIMÁRIA — Section 19M] O curso original distingue posição para avanço maior (Position 2) e declínio maior (Position 4). Entre as situações que podem sustentar Position 2 está um período de descanso após avanço anterior, com evidência de absorção/reacumulação; para Position 4, um período de descanso após declínio anterior, com evidência de nova oferta/redistribuição. O texto também admite que sequências persistentes de topos/fundos ascendentes ou descendentes podem sustentar a posição sem evidência clara de preparação prévia. Logo, a presença de um TR clássico é necessária para os rótulos específicos de reacumulação/redistribuição usados aqui, mas não é condição universal para descrever continuidade direcional em sentido mais amplo. [INFERÊNCIA]

[FONTE PRIMÁRIA — posição neutra] O mesmo capítulo admite voltar de Position 2/4 a Neutral quando a leitura se torna duvidosa, quando preço e volume são contraditórios/inconclusivos ou quando um range estreito permanece sem tendência definida. Isso fundamenta a manutenção de `INDETERMINADO`/espera, em vez de forçar a classificação bullish/bearish. [FONTE] [INFERÊNCIA]

[INFERÊNCIA] Para PH-02.5, a palavra **continuação** exige um antecedente direcional demonstrável antes do início do TR candidato:

- **Variante bullish:** markup ou tendência de alta identificável por progressão de swings/contexto maior. O TR surge como pausa dentro dessa trajetória, não como base primária presumida.
- **Variante bearish:** markdown ou tendência de baixa identificável por progressão de swings/contexto maior. O TR surge como pausa dentro dessa trajetória, não como topo de distribuição presumido.

Se não for possível demonstrar o antecedente direcional sem usar o desfecho futuro, a classificação apropriada é `INDETERMINADO`, `RANGE OBSERVÁVEL` ou `SEM_LEITURA_OPERACIONAL`, não reacumulação/redistribuição.

### 4.2 Separação de quatro hipóteses laterais

| Contexto antecedente | Hipótese candidata | Resultado que a hipótese sugere | Alternativas que permanecem abertas |
|---|---|---|---|
| Tendência maior de alta | Reacumulação | Pausa/absorção de oferta e retomada de markup | Distribuição, range neutro, correção mais profunda, transição ou chop |
| Tendência maior de baixa | Redistribuição | Pausa/absorção de demanda e retomada de markdown | Acumulação, range neutro, short-covering, transição ou chop |
| Alta antecedente sem continuidade estrutural comprovável | Distribuição ou indeterminado | Possível mudança de regime, não continuação presumida | Reacumulação ainda possível, mas sem evidência suficiente |
| Baixa antecedente sem continuidade estrutural comprovável | Acumulação ou indeterminado | Possível mudança de regime, não continuação presumida | Redistribuição ainda possível, mas sem evidência suficiente |

### 4.3 A forma do range não decide

[FONTE] A fonte especializada registra que a Fase A de reacumulação pode parecer distribuição e que a Fase A de redistribuição pode parecer acumulação. [INFERÊNCIA] Consequentemente:

- não usar a forma clássica do range como classificador suficiente;
- não converter uma formação de máximas/mínimas visualmente parecida com topo/fundo em conclusão;
- não usar a posição isolada de um extremo do range para decidir o regime;
- não promover a hipótese antes de observar a evolução dos testes e a resposta subsequente;
- manter cenários concorrentes até a evidência posterior tornar uma leitura mais consistente ou até a amostra permanecer ambígua.

### 4.4 Papel da maturação do TR

[FONTE] Materiais de ensino Wyckoff descrevem fases A–E e comparam a evolução da reacumulação e redistribuição às estruturas de acumulação/distribuição primárias. Algumas fontes relatam que fases B–E de reacumulação podem ter menor duração e amplitude do que a primeira base que iniciou a tendência. [INFERÊNCIA] Isso não autoriza criar limites universais de duração, amplitude, número de swings ou toques. Tamanho e duração dependem do instrumento, escala, regime de volatilidade e dados disponíveis.

## 5. Variante bullish — reacumulação e retomada do markup

### 5.1 Hipótese estrutural

**Hipótese:** após uma tendência maior de alta, o mercado entra em uma pausa/TR intermediário; a oferta durante as reações perde eficácia relativa, os testes de oferta deixam de produzir progresso descendente proporcional e a demanda volta a produzir avanços de maior qualidade. Uma sequência posterior de SOS e reações/testes compatíveis com LPS ou BU/BUEC sustenta a leitura de reacumulação e a hipótese de retomada do markup.

A formulação acima é uma síntese inferencial de critérios Wyckoff, não uma definição original única nem uma garantia de resultado.

### 5.2 Pré-condições necessárias para classificar a hipótese

1. **Tendência precedente:** markup/alta maior identificável por comportamento anterior ao TR, com estrutura de alta ainda não invalidada.
2. **TR delimitável:** suporte, resistência e zona de equilíbrio definidos por observações disponíveis naquele momento; limites não podem ser escolhidos retrospectivamente para encaixar o evento.
3. **Localização contextual:** o preço deve ser descrito em relação às bordas, centro e estrutura maior. Permanecer no centro do TR mantém a hipótese direcional em espera.
4. **Evolução da oferta:** comparar reações e testes em termos relativos de amplitude/spread, progresso, volume, tempo e resposta; não usar volume baixo isolado como prova de absorção.
5. **Continuidade macro ainda plausível:** recuos não devem demonstrar aceitação sustentada abaixo de níveis que invalidam a estrutura maior de alta.
6. **Dados comparáveis:** série de volume e preço deve referir-se a instrumento/venue/feed claramente identificados; diferenças entre exchanges não podem ser tratadas como observação única sem procedimento de agregação.

Se uma pré-condição essencial não estiver demonstrada, a hipótese permanece candidata ou indeterminada.

### 5.3 Evidências a favor durante o desenvolvimento do TR

**A. Relação preço-volume nas reações**

- Reações descendentes sucessivas podem apresentar menor volume e/ou menor spread, menor progresso para baixo e duração maior, em comparação com reações anteriores.
- Movimentos de alta podem mostrar maior facilidade de progresso e respostas mais efetivas do que as quedas.
- Um teste de oferta pode ocorrer em nível superior ao suporte extremo do TR, sem Spring.
- Várias reações podem fornecer evidência comparativa; a repetição de uma mesma observação em escalas diferentes não é evidência independente.

**B. Teste de oferta**

- A pergunta não é apenas “o preço tocou suporte?”, mas “qual foi a oferta apresentada nesse teste e qual resultado ela produziu?”
- Menor volume/spread e ausência de progresso descendente, em contexto previamente definido, são compatíveis com menor oferta relativa.
- Teste de oferta bem-sucedido pode fortalecer a hipótese de reacumulação, mas não demonstra que toda oferta foi absorvida nem que o markup necessariamente começará.
- Spring/shakeout é uma variante possível: exige suporte previamente estabelecido, penetração abaixo e retorno à faixa; não é sinônimo de sweep ou inducement e não é requisito universal.

**C. Teste posterior ao teste**

- Se houver Spring, um teste posterior com oferta ainda menor e sem novo progresso descendente adiciona evidência contextual.
- Sem Spring, um teste de oferta em nível superior pode cumprir função analítica de avaliação da oferta remanescente, desde que os critérios sejam observáveis e o nome clássico não seja imposto sem sustentação.
- A reação seguinte é necessária para saber se o teste candidato foi confirmado, negado ou permaneceu inconclusivo.

### 5.4 Retomada bullish: relações entre SOS, LPS, BU e BUEC

**SOS — Sign of Strength**

[FONTE] É uma ação de força em que a demanda mostra eficácia: avanço com spread/amplitude maior e volume relativamente elevado, com progresso claro contra resistência. A fonte especializada aponta que um SOS após Spring pode validar a leitura anterior, mas também admite teste de oferta sem Spring. [INFERÊNCIA] Para continuação, SOS deve ser lido como evidência de mudança de eficácia da demanda, não como qualquer candle verde, rompimento intrabar ou salto de preço isolado.

**LPS — Last Point of Support**

[FONTE] É a reação/pullback posterior a um SOS em que a oferta aparece relativamente menor: spread menor e volume reduzido comparados ao avanço de força anterior. O preço pode encontrar suporte em área que antes funcionava como resistência. [INFERÊNCIA] LPS fortalece a hipótese quando a reação não desfaz o avanço de força nem devolve preço com aceitação para dentro do TR de origem.

**BU/BUEC — Back-Up / Back-Up to the Edge of the Creek**

[FONTE] O BU é a “retomada para testar” a área de resistência superada; pode ocorrer como pullback simples ou como formação de um novo TR em nível superior. BUEC/BEC refere-se à reação que retorna à região da “Creek” e encontra suporte acima dela; em material do Wyckoff SMI, esse comportamento é tratado como potencial LPS. [INFERÊNCIA] BU/BUEC e LPS podem descrever a mesma reação sob perspectivas diferentes. Não somar ambos como confirmações independentes.

**Retomada estrutural observável**

A hipótese bullish ganha coerência quando, depois do teste e da reação:
- o preço sustenta a região recuperada/rompida segundo critérios previamente definidos;
- a reação não demonstra oferta maior do que o avanço anterior;
- o mercado volta a produzir progressão de topos/fundos compatível com o markup maior;
- o TR deixa de funcionar como equilíbrio e a continuação se torna observável fora de seus limites.

Não se exige uma sequência única Spring → SOS → LPS → BU. Algumas partes podem estar ausentes, sobrepostas ou ocorrer em ordem/forma distinta, desde que a definição adotada para cada rótulo seja respeitada e a hipótese permaneça verificável.

### 5.5 Enfraquecimento, invalidação e reclassificação bullish

| Evidência | Interpretação admissível | Tratamento da hipótese |
|---|---|---|
| Testes sucessivos não reduzem a oferta; novas reações caem com spread/volume crescentes | A oferta continua eficaz | Enfraquecer reacumulação; manter indeterminação ou considerar distribuição/transição conforme contexto |
| SOS candidato tem pullback com spread amplo e volume forte | Oferta refuta a leitura de baixa oferta no LPS | SOS anterior pode não estar confirmado; aguardar novos testes ou reclassificar |
| Preço rompe suporte, aceita abaixo e a estrutura maior de alta deixa de se sustentar | Evidência incompatível com simples pausa bullish | Invalidar reacumulação segundo o nível/critério de estrutura previamente estabelecido; avaliar PH-02.6 apenas em sua etapa própria |
| Rally posterior ao teste mostra demanda forte e recupera áreas relevantes | A leitura de que o teste anterior confirmou fraqueza não é sustentada | Não insistir em distribuição/redistribuição contrária; classificar a evidência como negada ou indeterminada |
| Volume/feeds divergem significativamente entre venues | O esforço não é comparável | Não confirmar absorção; separar venues ou marcar componente como `INDETERMINADO` |

A invalidação deve referir-se a níveis/zones definidos antes do desfecho. Não redefinir suporte, borda ou grau depois para manter a hipótese viva.

## 6. Variante bearish — redistribuição e retomada do markdown

### 6.1 Hipótese estrutural

**Hipótese:** após uma tendência maior de baixa, o mercado forma um TR/pausa intermediário; os rallies/testes de demanda perdem eficácia relativa, as reações descendentes produzem progresso e/ou oferta mais eficaz, e um SOW demonstra deterioração da estrutura do TR. Um rally posterior fraco que não recupera a região perdida — potencial LPSY — sustenta a hipótese de redistribuição e continuação do markdown.

A variante bearish não é uma cópia mecânica invertida da reacumulação. A aparência da Fase A, a função do teste, os rótulos disponíveis e o contexto de formação podem diferir.

### 6.2 Pré-condições necessárias

1. **Tendência precedente:** markdown/baixa maior identificável antes da pausa.
2. **TR delimitável:** suporte, resistência e zona de equilíbrio estabelecidos antes de classificar SOW, UT ou LPSY.
3. **Demanda sob avaliação:** comparar rallies quanto a amplitude, progresso, volume, tempo e capacidade de recuperar níveis.
4. **Oferta efetiva:** as quedas devem mostrar resultado observável; não basta um pavio abaixo do suporte.
5. **Continuidade macro plausível:** a estrutura maior de baixa permanece válida e não há aceitação sustentada acima de níveis que a invalidem.
6. **Dados comparáveis:** volume, preço e contrato precisam ser definidos; não comparar diretamente volume em BTC spot com volume em contratos perpétuos sem normalização e justificativa.

### 6.3 Evidências a favor durante a redistribuição

**A. Qualidade dos rallies/testes de demanda**

- Rallies podem tornar-se mais fracos, lentos, estreitos e de menor progresso.
- O aumento de volume em um rally sem progresso correspondente pode indicar esforço sem resultado, mas não basta, isoladamente, para afirmar distribuição, absorção ou identidade de vendedores.
- Retestes de resistência que não sustentam o avanço e retornam à faixa são evidência contextual de demanda incapaz de produzir aceitação superior.
- A Fase A de redistribuição pode começar com venda climática e reação forte, parecendo uma acumulação primária; esse traço não é suficiente para classificar o range.

**B. Teste de demanda**

A leitura bearish pergunta se a demanda remanescente consegue sustentar preços mais altos. Um UT/UTAD pode ser uma forma de teste de demanda, mas não é obrigatório. Também podem existir testes em resistência/níveis internos sem penetração acima da borda do TR.

- Um UT exige resistência previamente delimitada, movimento acima dela e falha/retorno; não é sinônimo de qualquer varredura de máxima.
- UTAD é uma variante tardia da distribuição; não é requisito universal de redistribuição.
- Um rally fraco depois da tentativa de alta pode sustentar a hipótese de falta de demanda, mas ainda precisa ser relacionado à tendência de baixa precedente e ao desenvolvimento subsequente.

**C. SOW — Sign of Weakness**

[FONTE] SOW é um movimento descendente até ou ligeiramente além do limite inferior do TR, normalmente com aumento de spread e volume, que demonstra maior eficácia da oferta. [INFERÊNCIA] Em redistribuição, SOW é evidência de resolução bearish do range, mas não deve ser confirmado apenas por uma excursão intrabar ou uma queda de um candle.

**D. LPSY — Last Point of Supply**

[FONTE] Após o SOW e um teste da região de suporte, um rally fraco, com spread estreito e volume reduzido, evidencia dificuldade de avanço e pode confirmar o LPSY. O glossário do Wyckoff SMI recomenda tratar a alta subsequente como elemento que confirma, nega ou deixa em dúvida um SOW candidato; se a demanda reaparece com amplitude e volume, a leitura bearish perde sustentação.

[INFERÊNCIA] A sequência SOW → teste/rally fraco → LPSY é uma relação contextual útil, não uma obrigação rígida para toda redistribuição. O SOW pode surgir antes de um evento UT/UTAD, sem UT/UTAD ou como uma quebra gradual; o que importa é a evidência sequencial e a estrutura precedente.

### 6.4 Retomada bearish e a ausência de um BU bearish universal

- SOW e quebra/aceitação abaixo do suporte podem ser duas descrições do mesmo deslocamento, não duas confirmações independentes.
- O reteste da área perdida pode produzir LPSY quando o rally demonstra demanda fraca e não recupera a estrutura anterior.
- LPSY não é qualquer lower high; depende de SOW/teste antecedente e resposta posterior.
- BU/BUEC é terminologia normalmente associada à subida SOS e ao reteste bullish da Creek. Não criar automaticamente um “BU bearish” como espelho conceitual. No lado bearish, descrever o rally de reteste e usar LPSY quando seus critérios estiverem presentes.
- A retomada do markdown é mais sustentada quando o preço volta a fazer progressão descendente e as reações permanecem relativamente fracas, sem recuperação sustentada do nível rompido.

### 6.5 Enfraquecimento, invalidação e reclassificação bearish

| Evidência | Interpretação admissível | Tratamento da hipótese |
|---|---|---|
| SOW candidato é seguido por rally amplo, com spread/volume fortes e recuperação de níveis | Demanda negou ou colocou em dúvida a leitura de fraqueza | Não confirmar LPSY; manter indeterminação ou reclassificar |
| Rally retesta suporte rompido e encontra aceitação sustentada acima | O breakdown perdeu eficácia | Enfraquecer ou invalidar redistribuição conforme estrutura macro predefinida |
| As quedas não produzem progresso e os rallies tornam-se mais fortes | Oferta não demonstra domínio consistente | Reclassificar como range neutro, acumulação/transição ou indeterminado; não insistir em redistribuição |
| Estrutura maior de baixa é recuperada e passa a progredir para cima | A premissa de continuação bearish falha | Invalidar a hipótese de redistribuição; eventual estudo de reversão pertence à PH-02.6 |
| Feed de volume ou preço é divergente entre venues/instrumentos | Evidência de esforço não é robusta | Não confirmar SOW/LPSY com agregação não auditada |

## 7. Testes, reações e retomada — matriz funcional

| Elemento | Função na continuação bullish | Função na continuação bearish | Limite obrigatório |
|---|---|---|---|
| Tendência precedente | Estabelece markup ainda defensável | Estabelece markdown ainda defensável | Sem tendência identificável, não classificar continuação |
| Trading Range | Pausa candidata a reacumulação | Pausa candidata a redistribuição | Range genérico não define a hipótese |
| Reação/teste de oferta | Compara se a oferta está menos eficaz | Não é evidência primária para a hipótese; no lado bearish, investigar sobretudo rallies/testes de demanda | Identificar qual lado está sendo testado e a referência comparativa |
| Teste de demanda | Pode aparecer na região de resistência; sua falha pode enfraquecer reacumulação | Avalia se há demanda capaz de sustentar a recuperação; falha pode apoiar redistribuição | UT/UTAD opcionais; não usar sweep como substituto automático |
| SOS | Avanço com evidência de demanda dominante | Rally forte pode negar um SOW anterior | Não é sinônimo de candle de alta ou rompimento por pavio |
| SOW | Queda forte dentro do TR pode enfraquecer a hipótese bullish | Mostra oferta mais eficaz e pode resolver o TR para baixo | Não é sinônimo de qualquer perda intrabar de suporte |
| LPS | Reação após SOS com oferta relativamente menor | Não há espelhamento automático | Depende de SOS antecedente e comparação com o esforço do avanço |
| LPSY | Não é rótulo de correção bullish | Rally após SOW/teste com demanda fraca | Não é qualquer lower high; resposta subsequente pode negar o candidato |
| BU/BUEC | Reteste da Creek rompida, potencialmente sobreposto ao LPS | Sem equivalente universal assumido | Não contar BU e LPS como dois eventos independentes |
| Retomada | Progressão de markup fora/acima do TR, sustentada por reação controlada | Progressão de markdown fora/abaixo do TR, sem recuperação sustentada | A hipótese precisa ser rastreável no tempo, sem olhar para frente |

## 8. Confirmação por camadas: evento micro, estrutura intermediária e contexto macro

A confirmação não ocorre toda no mesmo instante nem pode ser reduzida a um evento micro isolado.

### 8.1 Camada 1 — evento micro

Registra o evento e o estado temporal da sua ficha, usando `DOC-WYCKOFF-02`:
- teste de oferta/demanda: candidato, confirmado, negado ou indeterminado conforme a definição aplicada;
- SOS/SOW: avaliar preço, spread, volume, progresso, fechamento e localização;
- LPS/LPSY: exigir o evento antecedente e a reação comparativa previstos na ficha;
- Spring/UT/UTAD: exigir os critérios próprios e não importar terminologia de outra escola.

Um evento micro pode ser confirmado como evento e, ainda assim, não confirmar a hipótese de reacumulação/redistribuição. **Confirmação de evento ≠ confirmação de estrutura ≠ confirmação macro.**

### 8.2 Camada 2 — estrutura intermediária

Verifica se o desenvolvimento dentro/fora do TR é compatível com a hipótese:
- **Bullish:** teste de oferta seguido por SOS/avanço, deslocamento através de resistência e reação/LPS ou BU/BUEC que não devolve o movimento de forma incompatível; o TR deixa de conter a progressão.
- **Bearish:** falha de demanda/testes fracos, SOW com quebra/aceitação para baixo, teste de suporte rompido e rally/LPSY incapaz de recuperar a área.

A estrutura intermediária não pode contar a mesma perna de preço como confirmação extra em cada timeframe. Ela organiza a relação entre eventos, não cria independência estatística.

### 8.3 Camada 3 — contexto macro

Confere se a hipótese de continuação permanece compatível com a tendência maior:
- **Bullish:** estrutura de alta anterior permanece defensável e volta a progredir; o TR é classificado como pausa dentro do markup, não como prova automática de reacumulação.
- **Bearish:** estrutura de baixa anterior permanece defensável e volta a progredir; o TR é classificado como pausa dentro do markdown, não como prova automática de redistribuição.

Se a macro não sustenta o antecedente ou a continuidade, um microevento favorável permanece apenas uma reação local.

### 8.4 Estados de espera e não classificação

Herdar os estados e bloqueios de DOC-WYCKOFF-01 e DOC-WYCKOFF-03; não criar taxonomia paralela.

| Situação | Estado macro indicativo | Estado micro indicativo | Razão |
|---|---|---|---|
| Não há tendência antecedente nem TR delimitado | `SEM_LEITURA_OPERACIONAL` | `NAO_CLASSIFICAR` | Não há base para reacumulação/redistribuição |
| Tendência existe, mas range ainda não tem bordas estáveis | `AGUARDAR_MACRO` | `NAO_CLASSIFICAR` | A estrutura candidata não é reproduzível |
| Preço no centro/rotação interna do TR | `AGUARDAR_LOCALIZACAO` | `BLOQUEAR_MICRO` | Um candle direcional no equilíbrio não resolve a hipótese |
| Preço na borda sem teste e resposta | `AGUARDAR_BORDA` | `BLOQUEAR_MICRO` | Toque isolado não confirma oferta/demanda |
| Spring/UT/UTAD ou falsa saída ainda sem resposta | `AGUARDAR_RESOLUCAO` | `CANDIDATO`/`EM_FORMACAO` conforme ficha | A sequência não terminou |
| SOS/SOW ocorreu mas aceitação/reteste relevante ainda falta | `AGUARDAR_RETESTE` quando previsto pela hipótese | `AGUARDAR_RETESTE` | Não antecipar a confirmação ausente |
| Dados spot, perp ou venues contraditórios | `SEM_LEITURA_OPERACIONAL` para a dimensão não confiável | `NAO_CLASSIFICAR` | Não inferir volume/absorção agregada sem qualidade de dados |
| Micro bullish contra macro bearish, ou vice-versa | `AGUARDAR_MACRO` | `BLOQUEAR_MICRO` | Reação local não é continuação macro |

A liberação de qualquer estado de espera apenas autoriza reavaliar a próxima camada. Não constitui autorização de entrada ou execução.

## 9. Casos de falha, falsos positivos e contraexemplos

| Caso observado | Rótulo que pode ser considerado | Classificação a bloquear / motivo |
|---|---|---|
| Lateralização depois de alta, sem teste posterior ou retomada observável | Range após alta; hipótese de reacumulação em aberto | Reacumulação confirmada: ainda pode ser distribuição ou range neutro |
| Lateralização depois de baixa, com clímax vendedor e AR forte | Range após baixa; hipótese de redistribuição em aberto | Acumulação automática pela aparência de SC/AR; Fase A pode ser ambígua |
| Candle de alta grande durante a pausa bullish | Avanço/impulso local | SOS confirmado sem comparação com contexto e resistência |
| Candle de baixa grande durante pausa bearish | Queda/impulso local | SOW confirmado sem suporte previamente delimitado e resposta |
| Volume baixo em uma queda | Menor atividade no feed observado | Absorção/ausência de oferta provada: volume baixo também pode refletir falta de participação, horário ou falha de feed |
| Volume alto sem avanço de preço | Esforço elevado com pouco resultado | Acumulação/distribuição ou operador institucional identificado sem reação posterior |
| Spring candidato sem retorno/aceitação e sem teste | Penetração de suporte observada | Spring confirmado; qualquer sweep não satisfaz a definição |
| UT/UTAD candidato sem falha clara de sustentação | Penetração de resistência observada | UTAD confirmado; qualquer wick de máxima não basta |
| SOS seguido por reação larga e volumosa | Rally de força candidato e falha do teste posterior | LPS confirmado; a própria fonte do SMI descreve isso como negação da leitura de SOS/LPS |
| SOW seguido por rally largo e volumoso que recupera níveis | Quebra candidata de suporte | LPSY confirmado; a resposta pode negar ou deixar em dúvida o SOW |
| Preço rompe o range e retorna rapidamente, sem aceitação | Tentativa de rompimento/reentrada | Continuação confirmada; retorno pode sinalizar falha/indeterminação |
| Série de máximas/fundos menores sem contexto macro confiável | Estrutura local descendente | Redistribuição automática; pode ser correção, chop ou range de outro grau |
| Vários nomes atribuídos à mesma excursão | Uma observação com atributos/descrições relacionados | Várias confirmações independentes por soma de Spring + Test + SOS ou SOW + breakdown |
| Spot sobe enquanto um perp/venue cai, ou volumes têm escalas incompatíveis | Divergência entre feeds/instrumentos | Agregar como uma só leitura de oferta/demanda sem especificação e sincronização |

**Princípio adversarial:** uma hipótese de continuação deve sobreviver a explicações concorrentes. O analista deve tentar refutá-la com a melhor evidência contrária disponível, não apenas colecionar elementos que a favoreçam.

## 10. Anti-double-counting e dependências

1. **SOS e JAC/Crossing the Creek:** fontes especializadas descrevem-nos frequentemente como duas leituras da mesma ação de rompimento/força. Vincular ao mesmo `underlying_observation_id` quando descrevem o mesmo movimento.
2. **BU/BUEC e LPS:** a reação após o SOS pode ser simultaneamente o back-up à Creek e o LPS. São atributos relacionados de uma mesma reação, não dois eventos independentes.
3. **SOW e quebra do suporte:** a perna que cruza/aceita abaixo do suporte pode ser a mesma observação usada para descrever o SOW. Não contar duas vezes.
4. **LPSY e reteste fraco:** se ambos descrevem o mesmo rally posterior ao SOW/teste, manter um evento subjacente e relacionar os rótulos.
5. **Volume, spread, range e fechamento da mesma barra:** são atributos do mesmo registro de mercado; não devem ser tratados como quatro observações independentes.
6. **Mesma excursão em macro/intermediário/micro:** mudança de escala muda a resolução da observação, não cria uma nova ocorrência física.
7. **Spot, perp e múltiplas exchanges:** observações em venues diferentes não são automaticamente independentes; os preços podem estar ligados por arbitragem e descoberta de preços. Também não são intercambiáveis, pois os contratos, participantes e métricas de volume diferem.
8. **Indicadores derivados:** CVD, delta, footprint, volume profile e métricas de livro podem derivar dos mesmos trades/quotes. Só contam como nova evidência se sua origem, transformação e informação incremental forem demonstradas.

A adoção de `underlying_observation_id` e a vinculação de registros seguem DOC-WYCKOFF-02/DOC-WYCKOFF-03; esta subetapa não cria novo mecanismo ou pipeline.

## 11. Aplicabilidade e limites específicos ao Bitcoin

### 11.1 Mercado 24/7, venues e fragmentação

BTC negocia 24/7 em múltiplas exchanges, pares, moedas de cotação e instrumentos. A liquidez e o volume estão distribuídos entre livros separados; um print, volume ou quebra de nível numa venue não representa necessariamente o conjunto do mercado. A S&P Global documenta variações importantes por exchange e mercado/par e descreve episódios locais de divergência de preço. Estudos acadêmicos de order books também encontraram fragmentação entre exchanges.

**Implicação para Wyckoff:** qualquer afirmação sobre teste, absorção ou domínio de oferta/demanda deve declarar o feed e o venue que sustentam a leitura. Não dizer “o BTC absorveu oferta” com base em uma única série sem qualificação.

### 11.2 Spot, futuros e perpétuos

Spot, futuros com vencimento e perpetual swaps têm estruturas distintas. Volume de contratos não é igual a volume spot de BTC; contratos podem ser cotados em moeda, stablecoin ou unidades contratuais, e o volume reportado pode ser quantidade de contratos, quantidade-base ou notional. OI, funding, basis, liquidações e preço mark/index são dimensões complementares, não substitutos diretos do volume/preço do instrumento analisado.

Estudos de price discovery mostram que a liderança entre futuros e spot depende da escolha do contrato, venue, frequência amostral, janela e medida usada; um estudo de 2025 encontrou liderança média dos futuros regulados sobre certos mercados spot na amostragem de um segundo, mas com variação intradiária. Isso impede tratar spot ou derivativos como fonte universalmente dominante.

**Regra de pesquisa:** a análise principal deve ser mantida por instrumento/venue; qualquer consolidação deve documentar conversão de unidade, sincronização temporal, preços (last/mark/index), cobertura e regra de agregação. Não somar contratos e spot como se fossem o mesmo volume.

### 11.3 Qualidade de volume e integridade dos dados

Estudos sobre wash trading encontraram estimativas elevadas em conjuntos específicos de exchanges, mas suas amostras não permitem generalizar percentuais a todo o mercado atual. Em consequência:
- não tomar volume reportado como verdade incontestável;
- documentar fonte, metodologia, instrumento, unidade, timezone, cobertura e qualidade do feed;
- avaliar anomalias de volume e consistência com trades, atividade, spread, profundidade e fontes independentes;
- registrar lacunas, revisões, agregação, dados sintéticos ou campos não verificáveis;
- quando a evidência de esforço for essencial e a qualidade não for suficiente, marcar `INDETERMINADO` em vez de usar volume zero ou volume aparente como confirmação.

### 11.4 Livro de ofertas e microestrutura

Snapshots de livro podem ser agregados/batcheados; nem todo feed disponibiliza eventos individuais de alteração de ordens (Level 3). Profundidade exibida pode ser cancelada ou alterada antes da execução e, portanto, não é prova de liquidez executável nem de intenção. O livro é camada auxiliar de evidência; a leitura de oferta/demanda Wyckoff não deve ser reescrita como análise de spoofing ou intenção sem dados apropriados.

### 11.5 Especificação mínima de dados para estudo futuro

Para cada caso/evento a ser estudado, registrar:

| Campo | Especificação necessária |
|---|---|
| Ativo e par | BTC e par exato (ex.: BTC-USDT, BTC-USD, BTC-BRL) |
| Instrumento | Spot, futuro com vencimento ou perpétuo; símbolo e multiplicador/contract size |
| Venue | Exchange e endpoint/fonte; mercado local ou global |
| Preço | Last, index ou mark; regra de OHLC e correção de trades/outliers |
| Volume | Base, quote/notional ou contratos; moeda e conversão aplicada |
| Tempo | Timestamp original, timezone, granularidade, tratamento de atraso e sincronização entre venues |
| Livro | Snapshot/frequência, profundidade, L2/L3, agregação e lacunas |
| Derivativos | OI, funding, basis, liquidações; metodologia e unidade |
| Integridade | Cobertura, missing data, duplicatas, trades anulados, filtros de qualidade, origem e versão do fornecedor |
| Estrutura | Limites de TR, Creek/Ice ou zona relevante, definidos com timestamp anterior à classificação |
| Evento | Primeiro timestamp em que pré-condições e critério de confirmação ficaram disponíveis; não usar informação futura |

A existência desses campos não demonstra que uma classificação funcione. Eles apenas tornam o estudo auditável e repetível.

## 12. Hipóteses operacionais falsificáveis e plano de teste

As hipóteses abaixo foram propostas para pesquisa posterior. Nenhuma foi submetida a backtest, replay, validação OOS ou teste estatístico nesta entrega.

| ID | Hipótese | Variáveis observáveis | Evidência que apoiaria | Evidência que enfraqueceria/refutaria | Status |
|---|---|---|---|---|---|
| H-WYK-CONT-001 | Contexto de tendência precedente + TR previamente delimitado + evolução de testes discrimina reacumulação/redistribuição melhor que a forma do range isolada. | Tendência precedente, limites do TR, localização, evolução dos swings, volume/spread relativo, sequência B–D e continuação posterior. | Maior concordância interanalista e menor taxa de reclassificação tardia do que abordagem só geométrica, em dados sem look-ahead. | Nenhuma melhora de concordância ou estabilidade; classificação depende da informação futura. | HIPÓTESE — NÃO TESTADA |
| H-WYK-CONT-002 | Exigir resposta subsequente para classificar Test, SOS/SOW, LPS/LPSY reduz confirmações prematuras. | Timestamp do evento candidato, resposta posterior, aceitação/rejeição, reversões da classificação e atraso de confirmação. | Redução de falsos positivos sem atraso desproporcional ou perda da maior parte dos eventos válidos. | Nenhuma redução de falsos positivos ou confirmação só ocorre com hindsight. | HIPÓTESE — NÃO TESTADA |
| H-WYK-CONT-003 | Os critérios bullish e bearish apresentam assimetrias mensuráveis e não devem ser tratados como espelhos. | Duração, amplitude, volatilidade, volume relativo nos rallies/reactions, distância do reteste, frequência de Spring/UTAD e sequência de retomada por lado. | Diferenças estáveis por direção/regime/venue que justifiquem modelos de classificação separados. | Diferenças não se mantêm em amostras/venues ou derivam de limiares ajustados retrospectivamente. | HIPÓTESE — NÃO TESTADA |
| H-WYK-CONT-004 | A estabilidade da classificação entre venues depende da qualidade e da agregação dos dados; um único feed pode gerar divergência de leitura. | Classificação por venue, preço/volume, profundidade, spreads, sincronização e regra de agregação. | Maior estabilidade com critérios de qualidade/agregação pré-registrados, e divergências explicadas por diferenças de mercado/feed. | Divergência não pode ser explicada nem reproduzida; a hipótese depende do feed escolhido a posteriori. | HIPÓTESE — NÃO TESTADA |
| H-WYK-CONT-005 | Sinais preço-volume adicionais só acrescentam evidência se explicarem informação incremental além do próprio evento subjacente. | Identificadores de trades/barras, features correlacionadas, eventos e dependência temporal. | Ablação demonstra contribuição incremental fora da amostra, sem duplicar os mesmos trades. | O ganho desaparece ao agrupar observações correlacionadas ou após controle de seleção. | HIPÓTESE — NÃO TESTADA |

### 12.1 Desenho mínimo para reprodução futura

1. Pré-registrar definições, regras de início/fim, hipóteses, parâmetros e dados antes de inspecionar os resultados.
2. Fixar instrumento, venue(s), períodos, granularidade, fonte de volume e timezone.
3. Definir tendência antecedente e bordas do TR somente com informação disponível no timestamp.
4. Congelar critérios de Test, SOS, SOW, LPS, LPSY e opcionalidade; registrar `CANDIDATO`, `CONFIRMADO`, `NAO_CONFIRMADO`, `INVALIDADO` ou `INDETERMINADO` por timestamp conforme o esquema existente.
5. Construir amostra de reacumulações e redistribuições candidatas e casos de controle: ranges neutros, continuações sem TR, distribuições primárias, acumulações primárias, falsos rompimentos e chop.
6. Separar analistas/rotulagem para medir concordância, cegando o resultado posterior sempre que possível.
7. Avaliar falsos positivos, tempo até confirmação, duração, MFE/MAE descritivos, progressão de swings e estabilidade entre venues. Nenhuma destas métricas, isoladamente, estabelece edge.
8. Comparar critérios de preço/volume, com e sem indicadores auxiliares; aplicar ablação e agrupamento por `underlying_observation_id`.
9. Separar temporalmente calibração, validação e OOS; controlar look-ahead, data snooping, múltiplas hipóteses e sensibilidade.
10. Incluir taxas, spread, funding, slippage e latência somente se a investigação posterior medir execução; isso não é parte da presente definição metodológica.
11. Publicar resultados negativos, inconclusivos e dados ausentes sem escolher somente exemplos favoráveis.

## 13. Limitações e divergências entre fontes

1. **Fase A é ambígua:** Wyckoff Analytics e ChartSchool descrevem Fase A de reacumulação como semelhante à distribuição; redistribuição pode começar como acumulação. A divergência inicial não se resolve pelo nome, mas pelo desenvolvimento posterior.
2. **Spring e UTAD são opcionais:** as fontes de ensino mostram esquemáticas com e sem esses eventos. Não exigir Spring para reacumulação nem UT/UTAD para redistribuição.
3. **Definições didáticas diferem em rigidez:** o glossário WSMI usa formulações mais prescritivas para sequências de SOW/LPSY e enfatiza a resposta subsequente; a Wyckoff Analytics descreve SOW e LPSY com função contextual e admite variantes do TR. Não converter uma sequência ilustrativa em condição universal.
4. **Volume não é intenção:** esforço/resultado descreve relações observáveis e inferências sobre oferta/demanda. Não identifica automaticamente instituições, “baleias”, Composite Operator ou manipulação.
5. **Sem limiares universais:** não há, nestas fontes, valores universais de spread, volume, duração, amplitude, número de toques ou tolerância de penetração que definam continuação em BTC.
6. **A transferência para BTC não foi validada:** as definições metodológicas e os casos de origem são majoritariamente de ações. Estudos de microestrutura BTC justificam cautelas sobre venue/spot/perp/volume, mas não demonstram que reacumulação ou redistribuição tenham poder preditivo em BTC.
7. **Risco de hindsight:** a narrativa de reacumulação é fácil de construir após o preço subir; a de redistribuição, após cair. A classificação deve ser registrada por timestamp e admitir `INDETERMINADO` antes da resolução.
8. **Sem evidência suficiente:** quando tendência antecedente, TR, comparação de testes, dados ou resposta posterior não forem demonstráveis, não forçar a hipótese; manter `INDETERMINADO`, `RANGE OBSERVÁVEL` ou estado de espera aplicável.

## 14. Checklist de aceite PH-02.5

- [x] Reacumulação e redistribuição foram tratadas como hipóteses condicionais de continuidade.
- [x] Tendência precedente e Trading Range foram relacionados; lateralização genérica não foi convertida automaticamente em hipótese Wyckoff.
- [x] Variantes bullish e bearish foram analisadas separadamente, sem simetria presumida.
- [x] Testes de oferta e demanda foram definidos contextualmente e separados de sweep/inducement/captura de liquidez.
- [x] Retomada após teste/reação foi examinada com SOS, SOW, LPS, LPSY e BU/BUEC, incluindo sobreposições sem double-counting.
- [x] Spring e UTAD permaneceram opcionais; não foram exigidos como condição universal.
- [x] Evento micro, estrutura intermediária e contexto macro foram separados.
- [x] Condições de fortalecimento, enfraquecimento, invalidação, reclassificação e indeterminação foram explicitadas.
- [x] Casos de falha, contraexemplos e falsos positivos foram incluídos.
- [x] BTC: fragmentação de exchanges, spot/derivativos, volume, profundidade, qualidade dos dados e livro de ofertas foram discutidos com fontes específicas.
- [x] Hipóteses operacionais são falsificáveis, com variáveis e evidência refutadora.
- [x] Não foram definidos setups integrados, entradas, stops, alvos, sizing ou execução.
- [x] Não foi declarado backtest, replay, OOS, resultado estatístico ou edge.

**Resultado documental proposto:** `T-SCH-005 = PASS DOCUMENTAL` para cobertura da contribuição de continuação bullish/bearish, pré-condições, variantes, confirmação e invalidação. Esse resultado mede completude documental, não validade empírica.

## 15. Relações com os predecessores e próximo passo

- **DOC-WYCKOFF-00:** fornece o vocabulário/modelo operacional e as três leis; este documento aplica os conceitos à pergunta específica de continuação.
- **DOC-WYCKOFF-01:** fornece contexto macro, TRs, hipóteses condicionais e estados de espera; este documento não reclassifica automaticamente os ranges já descritos.
- **DOC-WYCKOFF-02:** fornece as 17 fichas de eventos micro; este documento usa seus termos e pré-condições, sem duplicar as fichas.
- **DOC-WYCKOFF-03:** fornece a ponte macro–intermediário–micro e anti-double-counting; este documento acrescenta os critérios de continuação dentro do escopo autorizado.
- **DOC-COMMON-01 a DOC-COMMON-04:** fornecem gramática de pesquisa, epistemologia, ficha de evento e template de validação/invalidação; aplicados sem criar uma integração entre escolas.

**Próxima subetapa:** PH-02.6 — contribuição Wyckoff para reversão. Deve permanecer separada de PH-02.5 e não deve reescrever retroativamente hipóteses de continuação já documentadas.

## 16. Referências bibliográficas resumidas

- Wyckoff, Richard D. *The Richard D. Wyckoff Course in Stock Market Science and Technique*, Section 19M, “How to Determine the Position of an Individual Stock”, pp. 1–3 (texto com copyright indicado de 1931/1937; cópia digital em https://studylib.net/doc/27208971/wyckoff---course, acesso em 2026-12-25; proveniência/limite do espelho descritos em SRC-WYK-CONT-000).
- Wyckoff Stock Market Institute. “Richard D. Wyckoff Course” (página institucional que indica texto original de 1931 e expansão posterior por Robert Evans). https://wyckoffstockmarketinstitute.com/course/ (acesso em 2026-12-25).
- Wyckoff Analytics. “Wyckoff Method: Real Rules of the Game”. https://www.wyckoffanalytics.com/wyckoff-method/ (acesso em 2026-12-25).
- Wyckoff Analytics. “Wyckoff Reaccumulation vs Distribution: How to Tell Which One You’re In”. 2026-09-28. https://www.wyckoffanalytics.com/wyckoff-reaccumulation-vs-distribution-how-to-tell-which-one-youre-in/ (acesso em 2026-12-25).
- Wyckoff Stock Market Institute; Butterfield, Todd. “Glossary of Terms”. 2022-06-10. https://wyckoffsmi.com/lessons/glossary-3-2/ (acesso em 2026-12-25).
- StockCharts ChartSchool. “The Wyckoff Method: A Tutorial”. https://chartschool.stockcharts.com/table-of-contents/market-analysis/wyckoff-analysis-articles/the-wyckoff-method-a-tutorial (acesso em 2026-12-25; material compartilhado/atribuído à Wyckoff Analytics, não independente para trechos comuns).
- S&P Global. “A dive into liquidity demographics for crypto asset trading”. https://www.spglobal.com/en/research-insights/special-reports/liquidity-demographics-for-crypto-asset-trading (acesso em 2026-12-25; volume observado até 2025-02-28).
- Jeon, Y.; Samarbakhsh, L.; Hewitt, K. “Fragmentation in the Bitcoin market: Evidence from multiple coexisting order books”. Finance Research Letters 39 (2021), 101654. https://doi.org/10.1016/j.frl.2020.101654.
- Brauneis, A.; Mestel, R.; Riordan, R.; Theissen, E. “Bitcoin unchained: Determinants of cryptocurrency exchange liquidity”. Journal of Empirical Finance (2022). https://doi.org/10.1016/j.jempfin.2022.08.004.
- Frino, A.; Gaudiosi, R.; Webb, R. I.; Zhou, Z. I. “Price Discovery in Bitcoin Spot or Futures? The Jury Is Out”. Journal of Futures Markets 45(4) (2025), 269–288. https://doi.org/10.1002/fut.22560.
- Cong, L. W.; Li, X.; Tang, K.; Yang, Y. “Crypto Wash Trading”. NBER Working Paper 30783 (2022); publicado em Management Science 69(11) (2023). https://www.nber.org/papers/w30783.
- Le Pennec, G.; Fiedler, I.; Ante, L. “Wash trading at cryptocurrency exchanges”. Finance Research Letters 43 (2021), 101982. https://doi.org/10.1016/j.frl.2021.101982.

---

**Registro de homologação:** em 2026-12-25, o usuário declarou expressamente “Homologo. Avançar”. A versão 1.0 deste documento passa a `APPROVED_BY_USER`. A homologação é documental/metodológica; não constitui evidência empírica, autorização de execução ou aprovação de qualquer setup.