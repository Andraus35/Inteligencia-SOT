---
document_id: DOC-WYCKOFF-03
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-02
version: 1.0
created_at: 2026-12-25T00:06:00-04:00
status: READY_FOR_REVIEW
epistemic_status: SOURCE_PLUS_OPERATIONAL_RESEARCH_INFERENCE
owner: ChatGPT research
purpose: Ligar os contextos Wyckoff macro aos estados intermediários e aos eventos micro, explicitando sequências coerentes, eventos possíveis/opcionais, confirmações, enfraquecimentos, invalidações, espera e bloqueio sem criar setups.
dependencies: [DOC-WYCKOFF-00, DOC-WYCKOFF-01, DOC-WYCKOFF-02, DOC-COMMON-01, DOC-COMMON-02, DOC-COMMON-03, DOC-COMMON-04]
required_inputs: [WYCKOFF_00_MODELO_OPERACIONAL_E_TERMINOLOGIA.md v1.0, WYCKOFF_01_MACRO.md v1.0, WYCKOFF_02_MICRO.md v1.0, DOC-COMMON-01..04 v3.0]
not_consulted_by_design: [SOT/Bot repositories and internal files, REGISTRO_OFICIAL_REPOSITORIOS_REFERENCIA.md, DOSSIE_INICIAL_CONCILIACAO_WYCKOFF_PO3_ICT_COM_SOT.md, GPT_CLOUD_CODE_RECOMMENDATION_HANDOFF_PROTOCOL_RHP.md]
next_step: PH-02.5 — contribution of Wyckoff to continuation; do not merge it with PH-02.6 reversal.
---

# WYCKOFF 03 — PONTE MACRO–INTERMEDIÁRIO–MICRO

## 1. Pergunta e conclusão executiva

**Pergunta:** dado um contexto macro Wyckoff (tendência, transição ou Trading Range e sua hipótese de regime), quais desenvolvimentos intermediários e eventos micro são compatíveis, quais são apenas possíveis, o que reforça/enfraquece/invalida a leitura e quando a análise deve continuar aguardando ou bloquear a classificação micro?

**Conclusão operacional:** a ponte não é uma sequência fixa de candles nem um checklist em que todos os rótulos precisam aparecer. Ela é uma cadeia condicional de evidências:

1. **Macro:** estabelece o antecedente, o regime, os limites do TR quando houver e a hipótese contextual (ou `INDETERMINADO`).
2. **Intermediário:** acompanha como a estrutura se desenvolve dentro desse contexto — testes, rotações, progressão, aceitação/rejeição, mudança de eficácia de oferta/demanda e possível fase A–E, sem preencher fases à força.
3. **Micro:** classifica somente eventos cujas pré-condições e localização existem; evento candidato permanece candidato até sua confirmação própria, que pode depender da resposta posterior.
4. **Retorno à hipótese superior:** a evidência micro pode fortalecer/enfraquecer a hipótese intermediária; só uma sequência coerente e compatível com a escala maior justifica atualizar a leitura macro. Um evento micro isolado não determina reversão ou continuação macro.

A ponte foi construída para acumulação, distribuição, reacumulação e redistribuição, além de tendências sem TR e casos indeterminados. Ela **não** define entradas, stops, alvos, sizing, gestão de posição nem setups de continuação/reversão.

## 2. Escopo, dependências e limites

**Incluído:** relação entre regimes/contextos e eventos; papéis funcionais das fases A–E; sequências mínimas coerentes e variantes; distinção de eventos essenciais ao rótulo versus eventos opcionais; passagem de estados de espera macro para avaliação intermediária/micro; condições de bloqueio, confirmação, enfraquecimento e invalidação; anti-double-counting.

**Excluído nesta etapa:** setup de continuação (PH-02.5), setup de reversão (PH-02.6), avaliação empírica/estatística e revisão adversarial integral (PH-02.8/02.9), comparação com SOT/Bot e qualquer instrução de execução.

**Documentos-base efetivamente usados:**
- `DOC-WYCKOFF-00` v1.0 — modelo operacional, leis e terminologia.
- `DOC-WYCKOFF-01` v1.0 — regime macro, TR, fases condicionais, hipóteses de regime e estados `AGUARDAR_*`.
- `DOC-WYCKOFF-02` v1.0 — 17 fichas micro, pré-condições, eventos candidatos/confirmados e não equivalências.
- `DOC-COMMON-01` a `DOC-COMMON-04` v3.0 — escalas funcionais, taxonomia, estados, fichas de evento e gates de não entrada.

**Limite epistemológico:** conteúdo de fonte é marcado `[FONTE]`; a organização da cadeia entre escalas é `[INFERÊNCIA]` ou `[OPERACIONALIZAÇÃO DE PESQUISA]`. Nenhum critério abaixo foi backtestado ou validado fora da amostra em BTC.

## 3. Gramática da ponte: macro, intermediário e micro

As escalas são **funções analíticas**, não timeframes universais.

| Camada | Pergunta | O que deve ser registrado | O que não pode fazer |
|---|---|---|---|
| **Macro** | Qual regime precedeu o movimento atual e qual hipótese contextual é sustentável? | Tendência maior; interrupção/transição; TR observável e seus limites/centro; localização; hipótese de acumulação, distribuição, reacumulação, redistribuição ou indeterminação; estado de espera principal. | Não antecipar a micro, não declarar fase por semelhança visual e não usar um evento isolado para mudar a direção maior. |
| **Intermediária** | Como a estrutura interna está evoluindo dentro do contexto maior? | TR interno ou tendência subordinada; posição em borda/centro/fora; sequência de testes e swings; esforço/resultado relativo; aceitação/rejeição; estado de fase A–E apenas quando houver evidência funcional suficiente. | Não criar confirmação independente repetindo a mesma observação macro em outra escala; não converter cada pausa em reacumulação/redistribuição. |
| **Micro** | Qual evento específico está se formando e o que falta para confirmá-lo ou invalidá-lo? | `event_id`, `underlying_observation_id`, pré-condição, nível anterior, localização, observáveis de preço/volume/spread/fechamento, sequência, estado do evento e resposta posterior. | Não reclassificar macro por um candle; não chamar wick de Spring/UTAD; não chamar qualquer pullback de ST/LPS/LPSY. |

### 3.1 Hierarquia de decisão

1. Primeiro identificar tendência/possível parada/transição/indeterminação (DOC-WYCKOFF-01 §4).
2. Depois decidir se existe TR observável com antecedente, limites, rotação/equilíbrio relativo e coerência temporal (DOC-WYCKOFF-01 §5).
3. Só então considerar hipótese Wyckoff específica (DOC-WYCKOFF-01 §6). `TR_OBSERVAVEL` é descrição mais fraca e não deve ser promovida automaticamente a acumulação/distribuição.
4. Dentro da hipótese, mapear desenvolvimento intermediário e fase funcional possível. A fase é uma leitura contextual, não um cronômetro nem uma sequência obrigatória.
5. Classificar microevento somente quando suas pré-condições próprias estão presentes (DOC-WYCKOFF-02). Preservar `CANDIDATO`, `EM_FORMACAO`, `CONFIRMADO`, `NAO_CONFIRMADO`, `INVALIDADO` ou `INDETERMINADO`.
6. Atualizar a hipótese intermediária/macro somente após a resposta subsequente e a compatibilidade com o contexto superior. Se a cadeia estiver incompleta, manter espera ou indeterminação.

### 3.2 Separar três níveis de confirmação

- **Confirmação do evento:** os critérios da ficha micro foram observados sem informação futura. Exemplo: a penetração abaixo de suporte retornou à faixa; isso ainda pode ser apenas `CANDIDATO` a Spring até que a resposta/teste prevista seja avaliada.
- **Confirmação da leitura intermediária:** o evento, em conjunto com sua resposta, favorece a fase/hipótese interna. Exemplo: teste de oferta menos eficaz seguido por SOS pode favorecer uma leitura de força dentro do TR.
- **Confirmação da hipótese macro:** a progressão maior preserva ou altera o regime de referência. Exemplo: um SOS local pode confirmar força na estrutura interna, mas não comprova automaticamente reversão de um markdown de grau maior.

A confirmação de um nível não implica confirmação automática dos outros dois.

## 4. Matriz principal — contexto macro → intermediário → micro

A tabela descreve correspondências funcionais, não um roteiro obrigatório. “Possível” significa compatível com a leitura, não necessário. Eventos ausentes devem ser registrados como `AUSENTE/NAO_APLICAVEL`, sem preenchimento retrospectivo.

| Contexto macro | Desenvolvimento intermediário | Eventos micro que podem aparecer | Evidência que fortalece a ponte | O que enfraquece/obriga a suspender |
|---|---|---|---|---|
| **Markdown anterior interrompido; acumulação candidata** | Fase A: parada da baixa e possível formação inicial de TR. | PS (EV-WYK-MIC-001), SC (EV-WYK-MIC-002), AR-up (EV-WYK-MIC-005), ST após SC (EV-WYK-MIC-007); também pode haver parada menos climática. | A queda perde eficácia; a reação afasta o preço da mínima; teste posterior mostra menor oferta/spread/volume relativo e não prossegue abaixo com a mesma eficácia. | Novas mínimas com oferta eficaz; ausência de reação; níveis não delimitáveis; dados de volume incomparáveis. Manter `AGUARDAR_MACRO` ou `INDETERMINADO`. |
| **TR de acumulação em construção** | Fase B: construção da causa, múltiplas rotações/testes; fase ainda pode permanecer ambígua. | STs repetidos, Tests (EV-WYK-MIC-010), ações de upthrust na borda superior (EV-WYK-MIC-011 quando suas condições se aplicam), pequenos sinais de fraqueza sem resolução. | Reações descendentes passam a produzir menos resultado; testes sucessivos reduzem a evidência de oferta; limites do TR permanecem reproduzíveis. | Oferta continua ampliando spread/progresso para baixo; cada teste falha; limite inferior é aceito abaixo. Não antecipar Fase C apenas porque houve várias oscilações. |
| **Acumulação candidata em teste tardio** | Fase C: teste da oferta remanescente, mas o teste não precisa ocorrer por excursão abaixo do suporte. | Spring/shakeout (EV-WYK-MIC-009) e Test (EV-WYK-MIC-010); alternativamente teste de oferta em ponto mais alto dentro do TR, sem Spring. | Excursão abaixo do suporte previamente delimitado retorna à faixa; o teste subsequente encontra menor oferta; depois surge evidência de força (SOS). | Preço aceita e continua abaixo do suporte; oferta aumenta no reteste; ausência de nível anterior; Spring inferido apenas por wick. Manter `AGUARDAR_RESOLUCAO`/`NAO_CLASSIFICAR`. |
| **Acumulação com demanda mais eficaz** | Fase D: força aparece dentro do TR; reações tornam-se menos eficazes. | SOS (EV-WYK-MIC-013); LPS (EV-WYK-MIC-015); BU/BUEC (EV-WYK-MIC-017), com possibilidade de vários LPS/recuos. | Avanços com maior spread/progresso e volume relativo; reações com menor esforço e preservação da área superada; testes de oferta não retomam domínio. | SOS não progride; reação devolve o movimento e aceita dentro/abaixo do TR; pullback tem oferta crescente; evento de força perde consequência. Não chamar cada alta de SOS nem todo recuo de LPS. |
| **Acumulação resolvida em markup** | Fase E: saída do TR e tendência de alta; novos TRs superiores podem surgir como reacumulação. | Continuidade de força, BU/LPS em retestes de áreas superadas; novos testes de oferta em pausas posteriores. | A aceitação/progressão fora do TR é sustentada; recuos permanecem controlados e o contexto maior conserva estrutura de alta. | Breakout falha e retorna/aceita dentro do TR; queda perde a zona rompida; a hipótese de markup deve ser suspensa até nova leitura. |
| **Markup anterior interrompido; distribuição candidata** | Fase A: parada da alta e possível formação de TR. | PSY (EV-WYK-MIC-004), BC (EV-WYK-MIC-003), AR-down (EV-WYK-MIC-006), ST após BC (EV-WYK-MIC-008); também pode ocorrer esgotamento gradual sem clímax dramático. | A alta perde progressão; a reação estabelece referência inferior; reteste da área de BC falha em produzir avanço e mostra demanda menos eficaz. | Alta continua aceitando acima das referências com progresso; reação é apenas pullback saudável e o contexto de markup permanece. Não assumir distribuição pela primeira lateralização. |
| **TR de distribuição em construção** | Fase B: construção da causa para markdown; testes e ações de fraqueza podem surgir antes do teste final. | ST após BC, Tests, UT (EV-WYK-MIC-011), SOW inicial/menor (EV-WYK-MIC-014), rallies com resposta progressivamente fraca. | Ralis têm menos progresso; quedas obtêm maior resultado/esforço; falhas em recuperar resistência; SOWs ganham continuidade. | Demanda segue avançando e sustentando novos extremos; quedas são rapidamente recuperadas; falhas não têm sequência. Não chamar qualquer pavio superior de UT. |
| **Distribuição candidata em teste tardio** | Fase C: teste da demanda remanescente. | UT (EV-WYK-MIC-011), UTAD (EV-WYK-MIC-012), Test (EV-WYK-MIC-010); pode haver topo inferior sem excursão acima da resistência. | Penetração acima de resistência previamente delimitada retorna e fecha dentro do TR; resposta posterior mostra dificuldade da demanda; SOW pode reforçar a leitura. | Preço aceita e progride acima da resistência; não há TR/contexto de distribuição; movimento é apenas uma sombra sem resposta. UTAD é opcional; sua ausência não invalida distribuição. |
| **Distribuição com oferta mais eficaz** | Fase D: deslocamento em direção/através do suporte; rallies tornam-se fracos. | SOW (EV-WYK-MIC-014), LPSY (EV-WYK-MIC-016); SOW pode surgir sem UT/UTAD, e LPSY depende de fraqueza antecedente. | Queda com spread/progresso e volume relativo maiores; rally subsequente estreito/fraco, incapaz de recuperar a área perdida; sequência de fraqueza se mantém. | Rally amplo, volumoso e progressivo recupera suporte; SOW candidato não recebe confirmação; o reteste deixa de funcionar como resistência. |
| **Distribuição resolvida em markdown** | Fase E: saída do TR, suporte falha e pode ser testado como resistência. | SOW/continuação; rally de reteste pode ser classificado como LPSY somente se a pré-condição e a resposta forem satisfeitas. | Preço aceita abaixo do TR; rallies posteriores são fracos e não recuperam a antiga faixa; o contexto maior passa a mostrar markdown. | Preço retorna e aceita dentro do TR; rompimento falha; novo contexto pode ser TR/redistribuição/acumulação, não forçar continuidade. |
| **Markup maior preservado; reacumulação candidata** | TR intermediário como pausa dentro de tendência de alta. A Fase A pode parecer distribuição; B–D devem ser avaliadas antes de concluir. | Tests/ST conforme referência; Spring/EV-WYK-MIC-009 pode ocorrer, mas teste de oferta em nível mais alto também é compatível; SOS/LPS/BU podem marcar retomada. | Reações ao suporte tornam-se menos eficazes; esforços vendedores diminuem; demanda recupera zonas relevantes e retoma progresso; o macro de alta permanece coerente. | Oferta nas reações continua eficaz; perda de referências macro; SOW e rallies fracos/LPSY surgem; classificação pode migrar para distribuição ou ficar indeterminada. |
| **Markdown maior preservado; redistribuição candidata** | TR intermediário como pausa dentro de tendência de baixa. A Fase A pode parecer acumulação por conter venda climática; B–D decidem a evolução. | Testes de demanda; UT/UTAD podem ocorrer, mas não são necessários; SOW/EV-WYK-MIC-014 e LPSY/EV-WYK-MIC-016 podem indicar retomada da oferta. | Ralis não recuperam níveis; demanda perde eficácia; SOW e LPSY favorecem retomada de markdown. | Demanda passa a gerar avanço progressivo e recupera resistências; macro de baixa perde validade; hipótese de acumulação/transição deve ser reavaliada. |
| **Tendência maior sem TR formal** | Pullback/rotação subordinada, sem base suficiente para classificar acumulação/distribuição. | LPS/BU em tendência de alta ou LPSY após fraqueza em tendência de baixa somente quando suas pré-condições existem; Tests podem surgir em pontos relevantes. | Reação preserva a estrutura tendencial e a resposta de preço/volume é compatível com o contexto. | Não há nível/antecedente que sustente o rótulo; movimento é apenas oscilação ou chop. Descrever comportamento sem forçar fase. |
| **Regime/límites indeterminados ou chop** | Nenhuma fase intermediária é atribuída até existir estrutura reproduzível. | Observações brutas podem ser anotadas; eventos Wyckoff dependentes de TR/nível ficam `NAO_CLASSIFICAR` ou `INDETERMINADO`. | Somente uma nova delimitação sustentada por swings/limites e dados comparáveis libera reavaliação. | Ausência de estrutura, múltiplas leituras conflitantes, feed incompleto ou limites redesenhados retrospectivamente. `SEM_LEITURA_OPERACIONAL`. |

## 5. Sequências funcionais mínimas por hipótese

Estas são **sequências de coerência para leitura**, não setups nem padrões obrigatórios. O termo “mínima” significa apenas o conjunto mais curto de relações que permite sustentar a hipótese sem saltar pré-condições; a metodologia admite variantes e eventos ausentes.

### 5.1 Acumulação primária — caminho de referência

`Markdown anterior → parada/transição → TR observável → testes de oferta (Fase B) → teste de oferta tardio (Spring/Test ou teste alternativo) → evidência de força (SOS) → reação de menor oferta (LPS/BU) → saída/aceitação (markup)`.

- PS, SC, AR e ST ajudam a tornar a Fase A mais legível, mas um fim de baixa pode ser menos dramático e não produzir todos esses eventos.
- Spring/shakeout é opcional. A oferta pode ser testada em nível mais alto dentro do TR.
- SOS após um teste pode fortalecer a interpretação anterior; o SOS não prova retroativamente um Spring se os requisitos do Spring não existiam.
- LPS e BU/BUEC podem designar funções sobrepostas do mesmo recuo após SOS; compartilhar a observação subjacente.
- Se o preço aceita abaixo do suporte e segue com oferta eficaz, o Spring candidato é invalidado e a hipótese de acumulação enfraquece.

### 5.2 Distribuição primária — caminho de referência

`Markup anterior → parada/transição → TR observável → testes de demanda/oferta (Fase B) → teste tardio da demanda (UT/UTAD ou topo inferior/teste alternativo) → evidência de fraqueza (SOW) → rally fraco (LPSY) → saída/aceitação (markdown)`.

- PSY/BC/AR/ST são comuns, mas a tendência também pode terminar por esgotamento gradual sem clímax claro.
- UT/UTAD não são obrigatórios. Um UT pode ser um teste em topo inferior dentro do TR.
- Um UT/UTAD isolado não basta para declarar markdown; a resposta e a progressão de fraqueza são necessárias.
- SOW precisa ser avaliado pela resposta posterior; LPSY pressupõe SOW/teste antecedente e rally fraco.
- Rally amplo, volumoso e progressivo após um SOW candidato pode negar ou deixar a leitura em dúvida.

### 5.3 Reacumulação — caminho de referência

`Markup maior preservado → pausa/TR intermediário → testes de oferta e evolução das reações → teste de oferta (Spring opcional ou teste em nível superior) → SOS → LPS/BU → retomada do markup`.

- Não exigir PS/SC/ST clássicos em Fase A: a fase inicial pode parecer distribuição.
- Volume nos recuos, evolução de swings, resposta nos testes e retomada subsequente são mais informativos do que a forma do range isolada.
- A posição no meio inferior do TR, por si só, não invalida reacumulação; também não a confirma.
- Se a macro de alta se rompe e a oferta passa a gerar SOW/LPSY, reavaliar distribuição ou indeterminação.

### 5.4 Redistribuição — caminho de referência

`Markdown maior preservado → pausa/TR intermediário → testes de demanda e falha de recuperação → possível UT/UTAD ou teste alternativo → SOW → LPSY → retomada do markdown`.

- Fase A pode exibir venda climática e parecer acumulação; isso não decide o regime.
- Testar a eficácia dos ralis, a capacidade de recuperar resistências e a resposta após cada SOW.
- Não exigir UTAD; se não aparecer, a hipótese pode continuar dependendo da evidência de SOW/LPSY e da retomada de markdown.
- Se a demanda passa a progredir e o macro de baixa deixa de se sustentar, reavaliar acumulação/transição.

## 6. Matriz de obrigatoriedade, opcionalidade e ausência

| Evento/elemento | Papel de ponte | Status geral | Condição para uso | Se ausente |
|---|---|---|---|---|
| Antecedente de tendência/parada | Macro | **Necessário para classificar TR cíclico** | Deve existir progressão anterior cuja interrupção seja observável. | Sem antecedente claro, descrever comportamento; não forçar acumulação/distribuição. |
| TR com limites reproduzíveis | Macro/intermediário | **Necessário para rótulos específicos de TR** | Delimitação prévia e rotação/equilíbrio relativo. | Não atribuir Spring, UT/UTAD, ST nem fases de TR. |
| PS/PSY | Contexto inicial | Possível, não obrigatório | Primeira evidência relevante de suporte/oferta no contexto correto. | Registrar ausência/obscuridade; não inventar. |
| SC/BC | Clímax de parada | Comum em esquemáticas, não universal | Exige movimento antecedente e clímax contextual de esforço/resultado. | Fase A pode ser menos dramática; manter incerteza. |
| AR | Reação inicial | Comum, mas pode ser substituída por lateralização | AR-up após SC; AR-down após BC. | Não assumir que a reação tem magnitude fixa; pode haver lateralização ou continuação. |
| ST | Reteste de clímax | Possível; pode haver múltiplos | Exige SC/BC ou referência de clímax conforme definição adotada. | Outros Tests podem ocorrer sem ST clássico. |
| Spring/shakeout | Teste de oferta | **Opcional** | Suporte previamente delimitado, penetração abaixo, retorno ao TR e avaliação da oferta/resposta. | Teste de oferta pode ocorrer mais alto dentro do TR. Ausência não invalida acumulação/reacumulação. |
| UT/UTAD | Teste de demanda | **Opcional** | Resistência prévia, penetração/falha; UTAD requer distribuição tardia. | Topo inferior/teste alternativo pode cumprir a função de teste; ausência não invalida distribuição. |
| Test (genérico) | Verificar oferta/demanda | Recorrente, não limitado a C | Deve identificar qual lado é testado, em que nível e com que resposta. | Não substituir por rótulo automático de ST. |
| SOS | Mudança de eficácia para demanda | Evidência relevante, não evento único obrigatório em toda variação | Avanço de força no contexto; comparar spread, volume, progresso e follow-through. | Sem SOS, não promover a leitura de força somente por ausência de oferta. |
| SOW | Mudança de eficácia para oferta | Evidência relevante, pode iniciar fraqueza antes de C clássico | Queda em direção/através do suporte e resposta posterior. | Fraqueza pode permanecer inconclusiva; não inventar SOW por wick. |
| LPS / LPSY | Teste/reação após avanço/queda | Dependente do antecedente | LPS após SOS; LPSY após SOW/teste de suporte, com reação fraca. | Não chamar qualquer higher low/lower high de LPS/LPSY. |
| BU/BUEC | Backup/teste da área superada | Opcional/variante; pode sobrepor-se a LPS | Deve existir jump/SOS e antiga resistência/Creek registrada. | Não exigir pullback até linha exata; pode haver recuo simples ou novo TR superior. |

## 7. Estados de espera macro e bloqueios micro na ponte

A ponte herda os estados definidos em `DOC-WYCKOFF-01`; não cria uma escala paralela. Usar um estado primário por leitura e explicar o evento que permite reavaliar.

| Situação na ponte | Estado macro | Estado micro | O que precisa ocorrer para reavaliar |
|---|---|---|---|
| Não está claro se a tendência foi interrompida ou se existe TR | `AGUARDAR_MACRO` | `NAO_CLASSIFICAR` | Nova progressão de swings e/ou limites repetidos tornam contexto reproduzível. |
| TR possível, mas preço está no centro/rotação interna | `AGUARDAR_LOCALIZACAO` | `BLOQUEAR_MICRO` | Chegada a zona/borda relevante e teste específico; não basta surgir um candle direcional no centro. |
| Preço aproxima-se de suporte/resistência, sem teste e resposta | `AGUARDAR_BORDA` | `BLOQUEAR_MICRO` até evento válido | Observar aproximação, penetração, fechamento, spread/volume e reação. |
| Spring/UT/UTAD ou falso rompimento está em formação, sem retorno/aceitação/resposta suficiente | `AGUARDAR_RESOLUCAO` | `CANDIDATO` / `EM_FORMACAO`, nunca `CONFIRMADO` por aparência | Cumprir a sequência própria da ficha (retorno à faixa, resposta e/ou teste posterior). |
| SOS/SOW ou saída do TR ocorreu, mas a hipótese depende de reteste | `AGUARDAR_RETESTE` quando a hipótese exige reteste | `AGUARDAR_RETESTE` / evento em formação | Reteste/reação observável e resposta compatível; não antecipar confirmação que falta. |
| Chop, limites instáveis, feeds divergentes ou ausência de nível anterior | `SEM_LEITURA_OPERACIONAL` | `NAO_CLASSIFICAR` | Melhorar a qualidade de dados e obter referência/estrutura reproduzível. |
| Macro e intermediário divergem sem regra resolutiva previamente definida | `AGUARDAR_MACRO` | `BLOQUEAR_MICRO` | A divergência resolve por comportamento da escala maior ou permanece `INDETERMINADO`. |

**Regra de liberação:** sair de `AGUARDAR_*` autoriza apenas reavaliar a próxima camada. Não é sinal, autorização de entrada nem prova de setup.

## 8. Invalidação, enfraquecimento e resolução de conflito

| Hipótese | Evidência que fortalece | Evidência que enfraquece | Condição que exige invalidar ou reclassificar |
|---|---|---|---|
| Acumulação | Testes mostram oferta menos eficaz; SOS; LPS/BU com recuo controlado; posterior progressão de markup. | Testes ambíguos; ausência de follow-through; oferta ainda gera novas mínimas. | Aceitação/continuidade abaixo do suporte do TR ou mudança persistente para markdown. |
| Distribuição | Demanda perde progresso; SOW; LPSY fraco; suporte falha e preço aceita abaixo. | UT sem consequência; SOW candidato recuperado por rally forte; demanda recupera níveis. | Aceitação/progressão acima da resistência relevante e retomada de markup incompatível com hipótese de distribuição. |
| Reacumulação | Macro de alta preservada; recuos menos eficazes; testes de oferta; SOS e retomada. | Range ambíguo; ralis incapazes de progredir; dados/volume divergentes. | Quebra sustentada da estrutura maior de alta e comportamento subsequente compatível com distribuição/markdown. |
| Redistribuição | Macro de baixa preservada; ralis fracos; SOW/LPSY; retomada de markdown. | Ralis recuperam resistência; SOW sem continuidade; demanda começa a produzir progresso. | Recuperação sustentada de estrutura maior e retomada de markup incompatível com redistribuição. |
| Trend/pullback sem TR | Pullback preserva sequência macro; LPS/LPSY só quando a ficha e antecedentes existem. | Swing perde eficiência ou forma TR relevante. | Estrutura maior muda de forma reproduzível; abrir nova hipótese, sem impor TR. |

### 8.1 Divergência entre camadas

- **Micro bullish contra macro bearish:** pode ser apenas reação/cobertura dentro de markdown; não promover reversão sem mudança intermediária/macro.
- **Micro bearish contra macro bullish:** pode ser correção/reteste dentro de markup ou falha que exige nova avaliação; não classificar distribuição apenas por uma queda.
- **Evento clássico ausente, mas função de teste presente:** registrar observação sem rótulo clássico quando a fonte permitir; `NÃO DEFINIDO` em vez de importar outro conceito.
- **Macro/estrutura e volume contraditórios:** manter hipótese parcial/indeterminada, separar resultado de preço do esforço e verificar feed. Não atribuir absorção institucional como fato.

## 9. Anti-double-counting e IDs de observação

1. Um evento físico observado em uma mesma excursão deve ter um `underlying_observation_id` estável mesmo quando recebe mais de um nome.
2. SOS e Jump/Crossing the Creek podem ser a mesma alta; SOW e a quebra do suporte podem ser a mesma perna; LPS e BU/BUEC podem ser o mesmo recuo. Registrar relação sem somar confirmações.
3. UT pode ser uma manifestação de ST/Testing da demanda; se a mesma tentativa acima da resistência cumpre as duas descrições, vincular as fichas à observação subjacente.
4. Repetir uma rotação em macro, intermediário e micro não gera três evidências independentes. A escala registra resolução/funcionalidade, não independência estatística.
5. Eventos em barras consecutivas da mesma sequência só recebem IDs distintos quando houver separação temporal/estrutural demonstrável e uma nova condição testada.
6. Não inferir intenção do Composite Operator. Registrar primeiro preço, spread, fechamento, volume, localização e resposta; a interpretação de acumulação/distribuição é hipótese metodológica.

## 10. Requisitos de reprodução para BTC

Para cada ponte de caso, registrar:
- BTC spot/perp/futuro, par/contrato, exchange/venue e feed;
- last/mark/index e regra OHLC;
- unidade e comparador de volume; baseline relativa por venue e granularidade;
- janela/escala funcional e timezone;
- suporte/resistência/Creek/Ice como zonas previamente delimitadas e timestamp de definição;
- estado do evento em cada timestamp e primeira barra/minuto em que os critérios ficaram disponíveis;
- dados ausentes, latência, fragmentação e divergências entre feeds.

Volume de uma exchange não representa necessariamente o mercado completo; OI, funding, liquidações, CVD e livro são evidências complementares e não substituem automaticamente volume/preço no modelo. Sem séries comparáveis, a parte dependente de esforço deve permanecer `INDETERMINADO`.

## 11. Hipóteses falsificáveis da ponte

| ID | Hipótese | Variáveis | Evidência que apoiaria | Evidência que refutaria/enfraqueceria | Status |
|---|---|---|---|---|---|
| H-WYK-BRIDGE-001 | Contexto macro + pré-condições próprias do evento tornam a classificação micro mais reproduzível do que classificar rótulos por forma isolada. | Concordância entre analistas; TR predefinido; eventos candidatos/confirmados; falsos positivos. | Maior concordância e menor taxa de eventos falsos sem look-ahead. | Nenhuma melhora em relação a rótulos visuais simples ou alta dependência do analista. | `HIPÓTESE — NÃO TESTADA` |
| H-WYK-BRIDGE-002 | Para separar reacumulação de distribuição, contexto anterior e desenvolvimento B–D acrescentam informação à leitura de Fase A. | Tendência precedente; volume nos recuos/avanços; swings; teste C; SOS/LPS versus SOW/LPSY. | Melhor discriminação temporal fora da amostra sem hindsight. | Classificação continua tão instável quanto Fase A isolada ou perde desempenho entre venues. | `HIPÓTESE — NÃO TESTADA` |
| H-WYK-BRIDGE-003 | Exigir resposta posterior para eventos como Spring, UT/UTAD, SOW, LPS e LPSY reduz classificações prematuras. | Estado do evento por timestamp; sequência; resposta subsequente; classificação final. | Menos falsos positivos e menor dependência de informação futura. | A regra não melhora a reprodutibilidade ou simplesmente atrasa sem discriminar melhor. | `HIPÓTESE — NÃO TESTADA` |
| H-WYK-BRIDGE-004 | Estados `AGUARDAR_*` e `BLOQUEAR_MICRO` reduzem classificações direcionais em centro de TR, chop e compressão não resolvida. | Localização; estado de espera; classificação/entrada analítica; resultado posterior. | Redução de classificações inválidas com manutenção de cenários resolvidos. | Estados aplicados de forma inconsistente ou sem melhora relativa ao baseline. | `HIPÓTESE — NÃO TESTADA` |

## 12. Casos adversariais e limites desta ponte

| Caso | Leitura permitida | Leitura que deve ser bloqueada |
|---|---|---|
| Após queda, um candle grande de alta sem TR delimitado | Reação observável; PS candidato apenas se o contexto e os critérios forem atendidos. | Acumulação, SC/AR/ST completos ou Spring. |
| TR após alta com Fase A que parece distribuição, mas reações perdem oferta e depois surge SOS | Reacumulação possível; classificar após sequência B–D. | Distribuição automática pela semelhança inicial. |
| TR após markdown tem venda climática; ralis subsequentes falham e aparecem SOW/LPSY | Redistribuição possível. | Acumulação automática porque surgiu um SC-like. |
| Pavio acima da resistência seguido por fechamento no TR, mas nenhum contexto/nível anterior | Excursão/falha observável, indeterminada. | UTAD. |
| Preço quebra suporte por wick e retorna, mas não existe teste de suporte/TR anterior | Reentrada observável. | Spring automático. |
| SOS e Jump the Creek descrevem o mesmo movimento | Uma observação com dois termos relacionados. | Duas confirmações independentes. |
| Uma reação após SOS é ao mesmo tempo LPS e BU/BUEC | Um recuo/teste, com atributos semânticos sobrepostos. | Duas provas separadas de demanda. |
| Macro bearish, rally micro forte por poucos candles | Reação/contra-rally; aguardar desenvolvimento maior. | Reversão macro confirmada. |
| Volume divergente entre spot e perp/venues | Separar séries ou indeterminar componente de esforço. | Confirmar absorção/distribuição agregada sem cobertura. |

**Limitações:**
1. Os materiais metodológicos de referência são predominantemente ilustrados em ações; a aplicação a BTC exige validação por instrumento, venue, feed e período.
2. Não há limiares universais de volume, spread, duração, número de toques ou tolerância a penetração definidos nesta ponte.
3. A nomenclatura e os desenhos de fases podem variar entre fontes; divergências com impacto de classificação devem permanecer registradas.
4. A fase A pode não resolver a distinção entre reacumulação/distribuição ou redistribuição/acumulação. Evidência posterior reduz ambiguidade, mas não elimina incerteza.
5. A interpretação de esforço/resultado não revela a identidade nem a intenção de participantes.
6. Não houve replay, backtest, validação OOS, análise estatística ou prova de edge nesta subetapa.

## 13. Checklist de aceite PH-02.4

- [x] Macro, intermediário e micro foram definidos como funções analíticas, sem timeframe universal.
- [x] As hipóteses de acumulação, distribuição, reacumulação e redistribuição foram ligadas a desenvolvimentos intermediários e eventos micro.
- [x] Tendências sem TR e casos `INDETERMINADO` foram contemplados.
- [x] Sequências são condicionais; ausência de Spring/UTAD e outros eventos opcionais não invalida automaticamente hipóteses.
- [x] Confirmação de evento, de estrutura intermediária e de hipótese macro foram separadas.
- [x] Condições de fortalecimento, enfraquecimento, invalidação, espera e bloqueio foram explicitadas.
- [x] Anti-double-counting entre eventos e escalas foi explicitado.
- [x] Contexto BTC, venue, volume e limites de dados foram documentados.
- [x] Não foram definidos setups, entrada, stop, alvo, sizing ou execução.
- [x] Não foi alegado resultado testado ou edge.

## 14. Fontes e rastreabilidade

**SRC-WYK-BRIDGE-001 — Wyckoff Analytics, “Wyckoff Method: Real Rules of the Game”.**
- URL: https://www.wyckoffanalytics.com/wyckoff-method/
- Acesso: 2026-12-25.
- Tipo: fonte especializada da metodologia; seção de Trading Ranges, eventos e fases A–E.
- Sustenta: definição contextual de TR; funções de PS/SC/AR/ST, Test, SOS/LPS/BU e PSY/BC/AR/ST, SOW/LPSY, UT/UTAD; fases A–E; Spring/shakeout e UTAD não obrigatórios; variações de reacumulação/redistribuição.
- Limite: exemplos centrais são de ações; linguagem sobre “large interests” é parte do modelo interpretativo, não observação direta de identidade/ordens em BTC.

**SRC-WYK-BRIDGE-002 — Wyckoff Analytics, “Wyckoff Reaccumulation vs Distribution: How to Tell Which One You’re In”.**
- URL: https://www.wyckoffanalytics.com/wyckoff-reaccumulation-vs-distribution-how-to-tell-which-one-youre-in/
- Publicação indicada na página: 2026-09-28.
- Acesso: 2026-12-25.
- Tipo: material especializado recente da mesma organização.
- Sustenta: ambiguidade da Fase A entre reacumulação/distribuição; papel do contexto maior e das fases B–D; leitura de volume nas reações, evolução de swings, testes e resposta SOS/LPS versus SOW/LPSY; opcionalidade de Spring.
- Limite: pistas didáticas, não algoritmo nem limiares quantitativos; mesma proveniência institucional de SRC-WYK-BRIDGE-001, não contar como confirmação independente.

**SRC-WYK-BRIDGE-003 — Wyckoff Stock Market Institute, “Wyckoff Glossary”.**
- URL: https://wyckoffsmi.com/wyckoff-glossery/
- Acesso: 2026-12-25.
- Tipo: glossário especializado complementar.
- Sustenta: variantes de AR após SC (rally ou lateralização), AR após BC, possibilidade de mudança de continuidade, funções de BU/BUEC e distinções operacionais de termos.
- Limite: material educacional especializado, majoritariamente exemplos de ações; não prova performance em BTC.

**SRC-WYK-BRIDGE-004 — StockCharts ChartSchool, “The Wyckoff Method: A Tutorial”.**
- URL: https://chartschool.stockcharts.com/table-of-contents/market-analysis/wyckoff-analysis-articles/the-wyckoff-method-a-tutorial
- Acesso: 2026-12-25.
- Tipo: tutorial especializado.
- Sustenta: apresentação das cinco fases e suas variantes, incluindo teste de oferta em nível mais alto sem Spring.
- Limite: trechos são apresentados com atribuição/ligação metodológica à Wyckoff Analytics; não contar como evidência plenamente independente de SRC-WYK-BRIDGE-001.

## 15. Próxima tarefa

PH-02.5 — contribuição Wyckoff para continuação: examinar reacumulação, redistribuição, testes, retomada, variantes bullish/bearish, pré-condições, confirmação, invalidação e exemplos adversariais. Manter a distinção de PH-02.6 (reversão) e não converter esta ponte em um setup integrado ou em regra de execução.