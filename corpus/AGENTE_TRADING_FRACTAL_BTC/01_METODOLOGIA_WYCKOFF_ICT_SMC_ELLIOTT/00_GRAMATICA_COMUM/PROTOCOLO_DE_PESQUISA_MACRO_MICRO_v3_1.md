---
document_id: DOC-COMMON-01
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-01
version: 3.1
created_at: 2026-12-24T18:50:00-04:00
revised_at: 2026-12-25
status: APPROVED_BY_USER
approved_at: 2026-12-25
supersedes: PROTOCOLO_DE_PESQUISA_MACRO_MICRO.md (v3.0)
epistemic_status: OPERATIONAL_RESEARCH_PROTOCOL
owner: ChatGPT research
purpose: Standardize operational research of Wyckoff, SMC, ICT and Power of Three, including lateralization regimes, macro waiting states and micro no-entry conditions for BTC.
dependencies: [DOC-GOV-001, DOC-GOV-002, DOC-GOV-003, DOC-GOV-004, DOC-GOV-005, DOC-GOV-006, DOC-GOV-007, DOC-GOV-008]
required_inputs: [MANIFESTO_DOCUMENTAL_E_LEITURA.json, PLANO_DE_TESTES_DE_GOVERNANCA_COMPLETUDE_E_GATES.md]
not_consulted_by_design: [SOT/Bot repositories and internal files, REGISTRO_OFICIAL_REPOSITORIOS_REFERENCIA.md, DOSSIE_INICIAL_CONCILIACAO_WYCKOFF_PO3_ICT_COM_SOT.md, GPT_CLOUD_CODE_RECOMMENDATION_HANDOFF_PROTOCOL_RHP.md]
next_step: PH-02 — map the operational contribution of each school, beginning with Wyckoff.
---

# PROTOCOLO DE PESQUISA OPERACIONAL E CONFLUÊNCIA MACRO–MICRO

> **v3.1 — `APPROVED_BY_USER` em 2026-12-25; versão vigente.** Substitui a [v3.0](PROTOCOLO_DE_PESQUISA_MACRO_MICRO.md), preservada como histórico. Mudanças: categoria `CONFLUÊNCIA CONTEXTUAL` (§8 e §8.1); níveis obrigatórios de fonte (§5); renumeração do segundo “§13” para “§14”; remissão à validação comum (§7).

## 1. Finalidade e limite

Este protocolo orienta uma pesquisa **exclusivamente voltada à utilidade operacional e à confluência** entre Wyckoff, Smart Money Concepts (SMC), Inner Circle Trader Concepts (ICT) e Power of Three (PO3/AMD), aplicada ao Bitcoin.

A pergunta central é: **que informação operacional cada escola acrescenta à leitura do mercado, em qual escala, sob quais condições e com que confirmação ou invalidação?**

Não fazem parte do escopo perfis biográficos, história das escolas, fundadores, cronologias, evolução histórica ou conteúdo conceitual sem consequência operacional demonstrável. A identificação de fontes continua obrigatória apenas para atribuir corretamente definições e critérios usados na pesquisa.

Elliott não é uma quinta trilha desta pesquisa; poderá aparecer somente como referência estrutural/fractal complementar quando necessário. Order Flow, Volume Profile, microestrutura e dados de derivativos são camadas complementares de evidência/validação, não escolas centrais nem autoridades/agentes novos.

Este protocolo não é estratégia validada, recomendação financeira, baseline do SOT nem prova de edge.

## 2. Princípios operacionais obrigatórios

1. **Utilidade primeiro:** incluir um conceito somente quando ele ajude a identificar contexto, localização, liquidez, evento, sequência, confirmação, invalidação, não-trade ou qualidade da evidência.
2. **Escolas separadas antes da confluência:** registrar o que cada escola realmente define, sem importar regras de outra.
3. **Observável antes do rótulo:** descrever primeiro preço, volume, fluxo e tempo; depois registrar o nome atribuído pela escola.
4. **Sem equivalência automática:** semelhança visual não significa mesmo evento, mesma condição ou mesma função operacional.
5. **Sem intenção presumida:** não afirmar manipulação ou atuação institucional como fato sem evidência independente.
6. **Sem double-counting:** uma observação não vira múltiplas confirmações por receber vários nomes ou aparecer em mais de um timeframe.
7. **Sem obrigatoriedade artificial:** não transformar eventos opcionais em requisitos universais.
8. **Sem edge presumido:** coerência operacional não prova vantagem estatística; isso depende de validação empírica.
9. **Escalas funcionais:** Macro, Intermediária e Micro são papéis analíticos. Não fixar timeframes universais nem importar defaults de outros sistemas.
10. **Firewall preservado:** PH-01 a PH-11 continuam independentes do SOT/Bot; não adaptar a pesquisa à arquitetura antes de G1.

## 3. Unidade de análise e escalas

| Escala | Pergunta operacional | Elementos relevantes | Limite |
|---|---|---|---|
| **Macro** | Qual é o regime, a direção/contexto dominante e a localização do preço? | Tendência/range, estrutura externa, fase/regime, liquidez externa, zonas de referência, volatilidade e cenário alternativo. | Não define sozinho o instante de entrada. |
| **Intermediária** | Como o contexto macro está se desenvolvendo? | Estrutura subordinada, range interno, correção, reacumulação/redistribuição quando aplicável, deslocamento, aceitação/rejeição e alinhamento com macro. | Não é confirmação independente apenas por repetir a estrutura macro. |
| **Micro** | Qual evento observável está ocorrendo e o que pode confirmar ou invalidar a hipótese? | Sweep/raid, inducement, Spring/Upthrust, displacement, mudança estrutural, FVG, reteste, absorção, falha e reação. | Evento micro isolado não determina reversão macro. |

### 3.1 Escolha das escalas

Registrar horizonte da análise, granularidade, janela de contexto, janela do evento, unidade de amostragem e função de cada timeframe. A proporção entre escalas deve ser justificada pela pergunta e pelos dados; não é constante universal.

## 3A. Taxonomia operacional de lateralizações, pausas e regimes de equilíbrio

A pesquisa deve identificar **como o preço está se comportando quando não apresenta deslocamento direcional limpo**. O objetivo prático é reconhecer, na macro, quando preservar neutralidade/aguardar e, na micro, quando um sinal isolado não deve liberar entrada.

A taxonomia abaixo é um inventário de famílias observáveis para investigação, não uma afirmação de que todas as escolas usam os mesmos nomes ou reconhecem todos os padrões. Registrar primeiro a observação do preço; só depois associar a leitura específica de Wyckoff, SMC, ICT ou PO3.

| Família observável | O que procurar | Leitura operacional inicial | O que não presumir |
|---|---|---|---|
| **Range horizontal / box / trading range** | Limites superior e inferior reconhecíveis, rotações internas e ausência de progressão direcional sustentada. | Equilíbrio/balanço; localizar bordas e zona de equilíbrio antes de escolher direção. | Não chamar automaticamente de acumulação ou distribuição. |
| **Range bounce / bounce entre bordas** | Reações sucessivas próximas aos limites, seguidas de rotação em direção à região oposta. | Comportamento de ida e volta dentro do range; avaliar a qualidade de cada reação e a localização atual. | Um único bounce em suporte/resistência não comprova range nem garante nova rotação. |
| **Rotação no equilíbrio / mid-range** | Cruzamentos repetidos do centro do range, POC/VWAP/área de valor quando houver dado confiável, com pouco avanço líquido. | Região de baixa vantagem direcional; normalmente favorece espera, não perseguição de gatilhos micro. | Não tratar o centro como suporte/resistência infalível ou como alvo universal. |
| **Compressão / contração / coil** | Amplitude e deslocamento dos swings diminuindo, sobreposição crescente, faixa estreitando ou volatilidade contraindo. | Mercado comprimido; aguardar resolução e evidência de aceitação/fracasso. | Não antecipar lado ou horário da expansão. |
| **Triângulo simétrico, ascendente ou descendente** | Limites convergentes, topos/fundos progressivamente aproximados ou um lado relativamente plano. | Subtipo de compressão; mapear pressão e localização, sem assumir direção de rompimento. | A geometria, isoladamente, não confirma breakout nem continuação. |
| **Canal inclinado / range diagonal** | Oscilação entre limites ascendentes/descendentes, com inclinação relativamente estável. | Equilíbrio inclinado ou correção canalizada; distinguir range de tendência com baixa inclinação. | Não classificar automaticamente todo canal como tendência negociável. |
| **Consolidação pós-impulso / flag / pennant** | Pausa ou correção após deslocamento direcional, em faixa curta, canal ou convergência. | Possível pausa de tendência; avaliar se preserva estrutura e se há retomada confirmada. | Não confundir com range neutro nem presumir continuação obrigatória. |
| **Range amplo / expansão / broadening** | Oscilações e extremos progressivamente mais amplos, com limites instáveis e maior amplitude. | Equilíbrio instável/volátil; exigir mais cautela na localização e na confirmação. | Não projetar bordas fixas a partir de poucos extremos. |
| **Ranges aninhados / sobrepostos** | Uma lateralização menor dentro de range maior, ou várias faixas parcialmente sobrepostas. | Classificar a hierarquia macro–intermediário–micro; não contar o mesmo movimento como confirmações independentes. | Não somar cada timeframe como voto independente. |
| **Chop / congestionamento irregular** | Candles sobrepostos, alternância rápida, falsos rompimentos, swings sem limites reproduzíveis ou baixa eficiência direcional. | Condição de baixa clareza; bloquear entradas micro até surgir estrutura e sequência legíveis. | Não forçar um range formal quando as bordas não são estáveis. |
| **Tentativa de rompimento, falso rompimento e reentrada** | Preço ultrapassa uma borda e retorna/fecha novamente dentro da faixa, ou permanece fora sem aceitação definida. | Estado de transição a ser resolvido; observar aceitação, rejeição, displacement e eventual reteste. | Não é, por si só, novo tipo de lateralização nem sinal automático de reversão. |

### 3A.1 Distinções semânticas obrigatórias

- **Lateralização observável** é uma descrição do comportamento do preço; **acumulação/distribuição Wyckoff** são hipóteses classificatórias específicas que exigem seus próprios critérios.
- A fase de **Accumulation** em PO3/AMD não transforma toda lateralização em uma sequência AMD válida.
- **Wyckoff Distribution** e **PO3 Distribution** continuam sendo conceitos diferentes.
- Range bounce, rejeição pontual, sweep/raid, Spring, Upthrust/UTAD e failed breakout podem compartilhar características, mas não são equivalentes automáticos.
- Flag/pennant/canal após impulso deve ser examinado como pausa potencialmente direcional, separado de um range horizontal neutro.
- Os nomes variam entre fontes. Se não houver definição suficientemente clara, usar descrição observável e marcar `NÃO DEFINIDO` ou `INDETERMINADO`.

### 3A.2 Estados de espera na MACRO

Cada leitura macro deve produzir uma decisão explícita de estado, sem converter neutralidade em viés direcional:

| Estado | Quando usar | Conduta analítica esperada |
|---|---|---|
| `AGUARDAR_MACRO` | Regime, direção ou limites do contexto ainda não estão claros; range/chop domina a leitura. | Não escolher direção por antecipação; continuar delimitando estrutura e cenário alternativo. |
| `AGUARDAR_LOCALIZACAO` | O regime está identificado, mas o preço está no centro/equilíbrio ou longe da zona relevante. | Esperar melhor localização; não perseguir microgatilho no meio da faixa. |
| `AGUARDAR_BORDA` | Preço se aproxima de limite relevante, mas ainda não existe reação/aceitação confirmada. | Observar o teste; toque isolado não é confirmação. |
| `AGUARDAR_RESOLUCAO` | Compressão, triângulo, tentativa de rompimento ou retorno ao range ainda sem resolução. | Aguardar evidência de aceitação fora, rejeição/retorno ou sequência validada pela escola. |
| `AGUARDAR_RETESTE` | Houve deslocamento/rompimento inicial, mas o reteste ou a aceitação ainda não foram observados quando forem parte da hipótese. | Não antecipar a confirmação que ainda falta. |
| `SEM_LEITURA_OPERACIONAL` | Dados, limites ou estrutura não permitem classificação reproduzível. | Não inventar range, fase ou direção; manter caso indeterminado. |

### 3A.3 Bloqueios de entrada na MICRO

A ficha de qualquer setup/evento deve declarar o que bloqueia a classificação de uma oportunidade micro, inclusive quando existe um padrão visual isolado:

- preço no centro/equilíbrio do range, sem vantagem de localização;
- bounce/rejeição ocorrendo fora de uma borda validada ou sem sequência de reação;
- chop/overlap sem displacement, aceitação ou mudança estrutural definida;
- compressão ainda sem resolução;
- rompimento apenas por pavio, sem critério de aceitação/continuidade definido para a hipótese;
- breakout ou sweep sem confirmação subsequente, ou com retorno ao range ainda não resolvido;
- microestrutura contradizendo o contexto superior sem regra específica que resolva a divergência;
- limites do range instáveis, invalidados ou excessivamente ambíguos;
- confluência aparente composta pela mesma observação subjacente;
- dados/venue/volume insuficientes para avaliar o evento.

A ausência de entrada é um resultado analítico válido. Usar, conforme o caso, `AGUARDAR_MACRO`, `AGUARDAR_LOCALIZACAO`, `AGUARDAR_RESOLUCAO`, `BLOQUEAR_MICRO` ou `NAO_CLASSIFICAR`. A condição de liberação deve ser descrita em termos verificáveis e específicos da hipótese; não estabelecer limiares ou número de toques universais nesta gramática.

### 3A.4 Variáveis observáveis a investigar

Quando os dados permitirem, examinar: largura do range normalizada por volatilidade/ATR; inclinação dos limites; distância do preço ao centro e às bordas; sequência e sobreposição dos swings; eficiência direcional (avanço líquido versus percurso); duração relativa; comportamento nos testes das bordas; volume/spread; aceitação/rejeição; displacement; e qualidade/fragmentação do feed. Parâmetros devem ser pré-registrados ou justificados; não ajustar retrospectivamente para produzir uma classificação desejada.

## 4. Matriz operacional comum às quatro escolas

Para cada escola, preencher somente dimensões que ela efetivamente oferece. Marcar `NÃO DEFINIDO`, `NÃO APLICÁVEL` ou `INDETERMINADO` quando necessário.

### 4.1 Contexto e regime
- Como identifica tendência, range, equilíbrio, transição ou continuidade?
- Quais tipos de lateralização/pausa a escola reconhece, e quais não define?
- Como distingue range horizontal, range bounce, compressão/coil, triângulo, canal inclinado, consolidação pós-impulso, broadening, ranges aninhados e chop?
- Como determina bordas, centro/equilíbrio e a posição atual do preço?
- Quais condições estruturais precisam estar presentes?
- Que fatos enfraquecem ou invalidam o contexto?
- Em quais condições a leitura macro recomenda aguardar?

### 4.2 Localização e liquidez
- Onde o preço está em relação ao range/estrutura de referência?
- Quais pools, máximas/mínimas, zonas, PD Arrays ou áreas de interesse são relevantes?
- Qual evento de liquidez é esperado, possível ou dispensável?
- Como distinguir sweep, inducement, Spring, Upthrust/UTAD e fenômenos apenas semelhantes?

### 4.3 Sequência e timing
- Qual sequência de eventos é proposta?
- Há dependência de sessão, abertura, janela horária ou ciclo?
- Quais etapas podem faltar sem invalidar o cenário?
- Em BTC 24/7, que convenção temporal e timezone foram usados?

### 4.4 Confirmação, invalidação e bloqueio de entrada
- Qual observação torna a hipótese confirmada em tempo real, sem look-ahead?
- Quais evidências são apenas complementares?
- O que invalida a hipótese em cada escala?
- Quais estados obrigam a aguardar na macro?
- Quais condições bloqueiam uma entrada micro mesmo quando surge um padrão isolado?
- O que libera a espera: teste de borda confirmado, aceitação fora do range, rejeição/retorno, displacement, reteste ou outra condição específica?
- Quando o cenário deve ser suspenso ou marcado como indeterminado?

### 4.5 Continuação e reversão
- Como a escola contribui para identificar continuação?
- Como contribui para identificar reversão ou transição?
- Quais pré-condições, eventos e confirmações diferem?
- As variantes bullish e bearish são realmente simétricas?

## 5. Fontes: rastreabilidade sem pesquisa histórica

Usar fontes para sustentar definições e critérios operacionais; não produzir biografias nem narrativas históricas. Priorizar, quando disponíveis, definições originais ou documentação oficial do conceito/indicador, confrontando-as com fontes independentes e críticas.

### 5.1 Ficha mínima de fonte
- `source_id` estável;
- `nivel` (obrigatório, §5.3);
- autor/organização e título do material, apenas para identificação bibliográfica;
- URL, editora ou identificador persistente;
- mercado/instrumento ao qual se refere;
- data de publicação/atualização e data de acesso;
- página, seção ou timecode efetivamente conferido; sem isso, `[NÃO VERIFICADO]`;
- definição/critério operacional que a fonte sustenta;
- o que a fonte não sustenta;
- limitações, conflito de interesse ou contraponto relevante.

### 5.2 Independência das evidências

Duas fontes só contam como suporte independente quando dados e cadeia argumentativa forem suficientemente independentes. Repetições, cópias da mesma regra e citações circulares devem ser agrupadas, não contadas como múltiplas confirmações.

### 5.3 Níveis de fonte

Toda fonte declara um nível. O nível limita o que ela pode sustentar; não é uma nota de qualidade somável.

| Nível | Exemplos | Sustenta | Não sustenta |
|---|---|---|---|
| `BOLSA_REGULADOR` | Rulebook, especificação de contrato, documentação de ordens e de dados | Regras da venue, contrato, ordem, sessão e dado | Significado ou eficácia de padrão de preço |
| `ESTUDO_EMPIRICO` | Estudo com dados, amostra e método declarados | O resultado no mercado, período e amostra estudados | Transferência a outro instrumento ou época; a definição de uma escola |
| `ORIGINAL_DA_ESCOLA` | Material do autor ou da linhagem que formula o conceito | O que a escola define, pede como sequência e invalida | Que o conceito funcione |
| `EDUCACIONAL` | Cursos, corretoras, glossários, documentação de indicador | Uso corrente do vocabulário, variantes e parâmetros de uma implementação | Definição canônica; **eficácia, em nenhuma hipótese** |

Cada afirmação cita o trecho localizado e, quando houver risco de extrapolação, o limite do que ele sustenta. Definição apoiada apenas em fonte `EDUCACIONAL` é registrada como variante atribuída, com a ausência de fonte original declarada.

## 6. Separação epistemológica

Usar os marcadores do projeto:
- `[FONTE]`: definição ou critério atribuível a uma fonte identificada.
- `[EXTERNO]`: informação externa ainda não adotada como regra de pesquisa.
- `[INFERÊNCIA]`: ligação interpretativa entre elementos observados.
- `[HIPÓTESE]`: proposição falsificável ainda não testada.
- `[NÃO VERIFICADO]`: evidência insuficiente.
- `[RESULTADO TESTADO]`: resultado de teste documentado.
- `[PENDENTE DE HOMOLOGAÇÃO]` e `[HOMOLOGADO PELO USUÁRIO]`: estados de decisão.

Separar sempre: **observação bruta**, **rótulo/conceito da escola**, **operacionalização de pesquisa** e **resultado empírico**. Uma regra criada para teste não deve ser atribuída à escola como definição original.

## 7. Critério de operacionalização

Para cada conceito relevante à confluência, registrar:
- evento/condição a detectar e unidade de análise;
- variáveis e dados necessários;
- pré-condições e janela;
- início, confirmação, conclusão e invalidação;
- tolerâncias/parâmetros e justificativa;
- casos de borda e dados ausentes;
- estado `CONFIRMADO`, `NÃO CONFIRMADO`, `INVALIDADO` ou `INDETERMINADO`;
- observação que refutaria a hipótese;
- procedimento para reprodução independente sem informação futura.

Se depender excessivamente de julgamento visual, classificar como discricionário; não criar precisão artificial.

Qualquer teste segue a [validação comum](DOC_COMMON_05_VALIDACAO.md).

## 8. Matriz de relação entre conceitos

Classificar cada par de conceitos como:
- `EQUIVALÊNCIA ESTRITA` — mesma definição observável, condições e função operacional;
- `SEMELHANÇA PARCIAL` — propriedades em comum, mas diferenças materiais;
- `COMPLEMENTARIDADE` — conceitos distintos que acrescentam dimensões diferentes;
- `CONFLUÊNCIA CONTEXTUAL` — em um caso específico, observações distintas convergem sobre o mesmo contexto (§8.1);
- `NÃO EQUIVALENTE` — sem base para tratá-los como o mesmo fenômeno;
- `CONTRADIÇÃO/INCOMPATIBILIDADE` — critérios incompatíveis sob as definições adotadas;
- `INDETERMINADO` — evidência insuficiente.

Registrar elementos em comum, diferenças, dependências e evidência necessária. Não equiparar automaticamente Spring, UTAD, sweep e inducement. Wyckoff Distribution e PO3 Distribution têm significados distintos e devem permanecer separados.

### 8.1 Critério de confluência contextual

As demais categorias comparam definições; esta descreve um caso datado. Só se aplica quando **todas** as condições valem:
1. observações subjacentes distintas (`underlying_observation_id` diferentes, sem uma derivar da outra);
2. mesmo contrato e venue, no mesmo horizonte de decisão;
3. cada observação confirmada e disponível antes do instante de decisão;
4. ambas informam regime, direção ou localização do mesmo contexto;
5. declaração do que cada uma acrescenta. Ela não torna os conceitos equivalentes nem prova efeito.

**Exemplo que atende:** um limite de range semanal confirmado antes da sessão (localização) e um deslocamento posterior em H1 a partir dessa região (estado do preço), registrados como observações separadas.

**Contraexemplo:** o mesmo candle H4 que excede uma mínima e fecha de volta é rotulado `Spring` (Wyckoff) e `sweep` (SMC), e o mesmo movimento reaparece em M5. Há uma única observação: classificar o par como `SEMELHANÇA PARCIAL` ou `INDETERMINADO`, nunca como confluência.

## 9. Evidência complementar para BTC

Quando relevante, usar OHLCV, volume por venue, trades, delta/CVD, absorção, livro/profundidade, Volume Profile, OI, funding, basis e liquidações. Registrar exchange, instrumento, tipo de preço/volume, granularidade, timezone, cobertura, lacunas e método de agregação. Dados ausentes ou não comparáveis resultam em `INDETERMINADO`, nunca em zero automático.

## 10. Confluência: regra de contagem

Uma confluência só pode ser considerada adicional quando acrescenta informação distinta e demonstrável. Para cada confirmação, identificar o dado subjacente, a escola que o interpreta, a escala e a dependência com as demais evidências. Repetir a mesma observação em quatro rótulos ou timeframes não cria quatro confirmações.

Registrar separadamente:
- confluência contextual (regime/direção/localização);
- confluência estrutural (estrutura e estado do preço);
- confluência de liquidez (pool, raid, sweep, inducement e reação);
- confluência sequencial/temporal (ordem e janela dos eventos);
- confluência de confirmação (deslocamento, aceitação, reteste, fluxo);
- conflitos e ausência de confirmação.

Não criar score ou pesos arbitrários. Usar estados `ALINHADO`, `PARCIAL`, `COMPLEMENTAR`, `DIVERGENTE` e `INDETERMINADO`, sempre com justificativa observável.

## 11. Revisão adversarial operacional

Testar exemplos válidos e inválidos; sequências incompletas; eventos sem consequência; cenários em que a escola diverge das demais; casos em que a confluência aparente deriva da mesma observação; dependência de sessão; mudanças de escala/venue; falsos positivos; look-ahead/repaint; e condições nas quais a melhor classificação é `NÃO OPERAR / NÃO CLASSIFICAR`.

## 12. Critério de qualidade dos dossiês operacionais

Cada escola deve entregar somente o que for necessário para:
- definir seu contexto/regime e sua leitura de estrutura;
- delimitar localização e liquidez;
- identificar eventos e sequências observáveis;
- explicitar ponte macro–intermediário–micro;
- indicar contribuições para continuação e reversão;
- estabelecer confirmação, invalidação, ausência de trade e indeterminação;
- identificar dados necessários no BTC;
- explicitar ambiguidades, contraexemplos e limites;
- mapear sua contribuição e suas divergências frente às outras escolas, sem antecipar equivalências.

## 13. Gate PH-01

PH-01 permanece `READY FOR REVIEW` até aprovação explícita do usuário. Os quatro artefatos devem estar completos, interligados e focados na finalidade operacional de confluência, incluindo taxonomia de lateralizações/pausas, estados de espera macro e bloqueios de entrada micro. A revisão atual substitui qualquer expectativa de incluir conteúdo histórico ou biográfico. A aprovação dos templates continua distinta da aprovação de regras de mercado ou de edge.

### 12A. Critério adicional de qualidade — lateralização e espera

Cada dossiê e cada hipótese integrada devem responder, no mínimo:
- Que regime lateral/pausa está presente, ou por que não é possível classificá-lo?
- Quais são os limites e o equilíbrio observáveis?
- O preço está em borda, centro ou fora da faixa?
- A macro deve aguardar, aguardar localização, aguardar resolução ou considerar a leitura indeterminada?
- Que condição impede a entrada micro?
- Que evidência objetiva encerra a espera ou invalida o cenário?
- A classificação é realmente sustentada pela escola ou é apenas uma operacionalização de pesquisa?

## 14. Artefatos do gate PH-01

- `DOC-COMMON-02` — `TEMPLATE_DOSSIE_ESCOLA.md`, template de dossiê operacional por escola.
- `DOC-COMMON-03` — `TEMPLATE_EVENTO_E_TAXONOMIA.md`, ficha de evento observável e taxonomia.
- `DOC-COMMON-04` — `TEMPLATE_SETUP_E_INVALIDACAO.md`, ficha de modelo operacional, confirmação e invalidação.