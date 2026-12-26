---
document_id: DOC-WYCKOFF-01
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-02
subphase_id: PH-02.2 + PH-02.2A
version: 1.0
created_at: 2026-12-24T20:27:00-04:00
status: READY_FOR_REVIEW
epistemic_status: EXTERNAL_WITH_OPERATIONAL_INFERENCES
owner: ChatGPT research
purpose: Classificar o contexto macro Wyckoff em tendência, Trading Range e hipóteses condicionais de acumulação, distribuição, reacumulação ou redistribuição; mapear lateralizações observáveis e definir estados macro de espera e condições verificáveis de liberação para BTC.
dependencies: [DOC-WYCKOFF-00 v1.0, DOC-COMMON-01 v3.0 APPROVED_BY_USER, DOC-COMMON-02 v3.0 APPROVED_BY_USER, DOC-COMMON-03 v3.0 APPROVED_BY_USER, DOC-COMMON-04 v3.0 APPROVED_BY_USER]
required_inputs: [PROTOCOLO_DE_SESSAO_E_ORDEM_DE_LEITURA.md v2.4, MANIFESTO_DOCUMENTAL_E_LEITURA.json v1.8, PLANO_DE_TESTES_DE_GOVERNANCA_COMPLETUDE_E_GATES.md v1.8]
not_consulted_by_design: [SOT/Bot repositories and internal files, REGISTRO_OFICIAL_REPOSITORIOS_REFERENCIA.md, DOSSIE_INICIAL_CONCILIACAO_WYCKOFF_PO3_ICT_COM_SOT.md, GPT_CLOUD_CODE_RECOMMENDATION_HANDOFF_PROTOCOL_RHP.md]
next_step: PH-02.3 — eventos micro Wyckoff e fichas individuais; depois PH-02.4 — ponte macro-intermediário-micro.
---

# WYCKOFF 01 — CONTEXTO MACRO, TRADING RANGES E ESTADOS DE ESPERA

## 1. Pergunta e conclusão executiva

**Pergunta operacional:** como classificar, antes de procurar gatilhos micro, o contexto macro do BTC pela lente Wyckoff, distinguindo tendência, Trading Range (TR) genérico, acumulação, distribuição, reacumulação e redistribuição; e em quais condições a leitura deve permanecer neutra/aguardar?

**Conclusão central:** em Wyckoff, a leitura macro não começa por procurar Spring, UTAD ou outro evento isolado. Começa por determinar se o mercado está em tendência, se a tendência precedente foi interrompida e se existe um Trading Range delimitável. Só depois a estrutura interna, a localização, a sequência de testes e a relação entre preço, spread, volume e tempo podem sustentar uma hipótese de acumulação/distribuição. Um TR não é automaticamente uma das quatro classificações. A classificação pode permanecer indeterminada por boa parte de sua formação; a ausência de conclusão direcional é um resultado correto.

Este documento consolida PH-02.2 e PH-02.2A. Ele define **contexto macro e estados de espera**, não entrada, setup micro, risco financeiro nem edge validado.

## 2. Marcadores epistemológicos e regra de leitura

- **[FONTE]** — definição ou orientação atribuível às fontes identificadas ao final.
- **[INFERÊNCIA]** — interpretação que combina elementos das fontes, sem atribuí-la literalmente a Wyckoff.
- **[OPERACIONALIZAÇÃO DE PESQUISA]** — regra de classificação/espera criada para tornar a análise observável e reproduzível no estudo; não é uma regra histórica ou universal da escola.
- **[HIPÓTESE]** — proposição que precisa ser testada em dados de BTC.
- **[NÃO VERIFICADO]** — suporte empírico ainda insuficiente.

A ordem obrigatória é: **observação do preço → contexto precedente → hipótese Wyckoff → estado macro → critério de liberação**. Não usar o nome do padrão como prova da própria hipótese.

## 3. Unidade macro e dados de referência

A análise macro deve registrar, antes da classificação:

| Campo | Registro obrigatório |
|---|---|
| Instrumento | BTC spot, perpétuo ou futuro; não misturar sem identificação. |
| Venue/feed | Exchange e tipo de feed usados como referência; se houver agregação, declarar como foi feita. |
| Preço | Last/trade, mark, index ou outro preço utilizado; não alternar durante a classificação sem registrar. |
| Volume | Base ou quote, spot ou derivativo, venue e período; volume ausente/incomparável não pode ser tratado como zero. |
| Escala | Timeframe macro, janela de contexto e janela usada para delimitar o TR. A escala é funcional, não um timeframe universal. |
| Fuso e período | UTC ou fuso explicitado, período observado e lacunas do feed. |
| Referência anterior | Tendência ou estrutura precedente, incluindo swings e extremo que indicam possível parada. |

**[EXTERNO]** A liquidez cripto é fragmentada entre exchanges e instrumentos; estudos de order books do Bitcoin também identificam fragmentação entre exchanges. Portanto, volume e profundidade de um venue não representam automaticamente todo o mercado. Comparações de esforço/resultado devem usar uma série consistente ou uma agregação documentada. Fontes: S&P Global, *A dive into liquidity demographics for crypto asset trading*; Jeon, Samarbakhsh e Hewitt, *Fragmentation in the Bitcoin market*.

**Limite:** esta etapa não escolhe um benchmark universal de força relativa para BTC. A comparação ação/índice presente em materiais Wyckoff precisa ser adaptada e testada separadamente; BTC dominance, índices de ações, dólar ou outro proxy não entram como substituto automático.

## 4. Primeiro gate: tendência, interrupção ou indeterminação

### 4.1 Tendência de alta — hipótese de markup

**[FONTE + operacionalização]** A estrutura apresenta progressão predominante de topos e fundos ascendentes, com avanços que obtêm resultado e reações que não desfazem a progressão. A leitura deve conferir:

- sequência de swings e preservação dos fundos relevantes;
- resposta dos avanços versus reações (spread, volume, progresso e tempo);
- capacidade de a demanda superar zonas de oferta/resistência anteriores;
- existência de pausas/TRs subordinados sem assumir que cada pausa encerra a tendência.

**Não presumir:** todo higher high isolado confirma uma tendência; uma correção profunda, por si só, confirma distribuição; toda consolidação após alta é reacumulação.

### 4.2 Tendência de baixa — hipótese de markdown

**[FONTE + operacionalização]** A estrutura apresenta progressão predominante de fundos e topos descendentes, com movimentos de baixa obtendo resultado e ralis que falham em recuperar progressivamente os níveis anteriores. Conferir:

- sequência de swings descendentes e preservação dos topos relevantes;
- reação do preço a suportes anteriores;
- resultado dos movimentos de baixa versus esforço vendedor e dos ralis versus esforço comprador;
- ocorrência de pausas/TRs subordinados sem assumir que cada pausa encerra o markdown.

**Não presumir:** todo lower low intrabar confirma markdown; um bounce forte isolado prova acumulação; toda consolidação em tendência de baixa é redistribuição.

### 4.3 Tendência interrompida ou transição possível

**[FONTE]** A metodologia orienta determinar se o mercado está consolidando ou tendendo e examinar se a estrutura/oferta-demanda sugere mudança de comportamento. Em um processo de parada, o movimento anterior perde progressão e aparecem evidências contrárias — por exemplo, esforço crescente sem avanço correspondente, reações mais fortes ou dificuldade de sustentar novos extremos.

**[OPERACIONALIZAÇÃO DE PESQUISA]** Classificar como `TRANSICAO_POSSIVEL` quando a progressão anterior falha, mas ainda não existe base suficiente para reconhecer um TR estável ou uma nova tendência. Este rótulo não é uma fase Wyckoff autônoma; serve para impedir que a análise force uma nova direção cedo demais.

### 4.4 `INDETERMINADO`

Usar quando a sequência de swings é inconsistente, o período de observação é insuficiente, o feed tem lacunas relevantes, ou leituras de escala compatíveis não podem ser distinguidas. Não converter a ausência de tendência clara em TR automaticamente.

## 5. Segundo gate: reconhecer um Trading Range (TR)

### 5.1 Definição de trabalho

**[FONTE]** Wyckoff Analytics descreve TR como região em que a tendência anterior — de alta ou baixa — foi interrompida e existe equilíbrio relativo entre oferta e demanda. O TR fornece uma estrutura para observar testes, esforço/resultado e possível preparação do movimento seguinte.

**[OPERACIONALIZAÇÃO]** Para classificar um `TR_CANDIDATO`, exigir em conjunto:

1. **Antecedente identificável:** tendência ou movimento direcional anterior cuja progressão foi interrompida.
2. **Limites observáveis:** região superior de oferta/resistência e região inferior de demanda/suporte inferíveis da ação do preço; limites podem ser zonas, não linhas exatas.
3. **Repetição/rotação suficiente:** mais do que um toque ou bounce pontual; comportamento de ida e volta, testes ou reações que permitam reconhecer a faixa sem depender de um único extremo.
4. **Equilíbrio relativo:** ausência de progressão direcional sustentada dentro da estrutura, ainda que swings internos possam ser amplos.
5. **Coerência temporal:** a delimitação não depende de escolher retrospectivamente apenas os extremos que favorecem a hipótese.

O cumprimento destes itens autoriza a descrição `TR_OBSERVAVEL`; não autoriza ainda `ACCUMULATION`, `DISTRIBUTION`, `REACCUMULATION` ou `REDISTRIBUTION`.

### 5.2 Limites, zonas e centro

- O limite superior e o inferior devem ser registrados como zonas de referência, com os extremos e os testes que os sustentam.
- Em uma acumulação clássica, os extremos do SC/ST e o máximo do AR podem ajudar a delimitar o TR; em distribuição, BC/ST e AR podem cumprir função semelhante. Esses pontos são referências condicionais das esquemáticas, não uma exigência presente em todo range.
- O centro geométrico pode ser calculado como referência descritiva a partir dos limites escolhidos. Ele não é, por si só, um nível de suporte/resistência nem uma regra Wyckoff universal.
- Se os limites mudam a cada nova barra sem critério estável, marcar `LIMITES_INSTAVEIS` e evitar classificar fase ou localização com falsa precisão.
- Em ranges aninhados, cada grau deve possuir limites e antecedentes próprios; a mesma rotação não conta como confirmação independente em vários graus.

### 5.3 Quando a hipótese de TR falha

Não reconhecer TR operacional quando houver apenas:
- uma reação pontual em nível previamente marcado;
- dois extremos escolhidos retrospectivamente sem repetição ou equilíbrio observável;
- uma compressão tão curta que ainda não tenha limites reproduzíveis;
- alternância irregular de candles sem suporte/resistência identificáveis;
- um canal tendencial inclinado que mantém progressão direcional clara;
- dados de preço/volume insuficientes para delimitar ou avaliar a estrutura.

Saída: `SEM_LEITURA_OPERACIONAL` ou `INDETERMINADO`, não um TR forçado.

## 6. Terceiro gate: classificação Wyckoff do TR

A classificação é hierárquica: primeiro `TR_OBSERVAVEL`; depois, caso os critérios se acumulem, uma hipótese Wyckoff específica. A tabela apresenta o núcleo contextual. Os eventos A–E serão detalhados nas seções seguintes e na PH-02.3.

| Hipótese | Contexto precedente | O que deve ser examinado no TR | Evidência de evolução compatível | O que mantém a hipótese em aberto |
|---|---|---|---|---|
| **Acumulação** | Movimento de baixa anterior ou processo de parada de markdown. | Diminuição da eficácia da oferta; PS/SC/AR/ST quando presentes; comportamento dos testes; esforços vendedores com resultado decrescente; reação posterior. | Testes de oferta menos eficazes; teste de oferta em C (Spring ou teste alternativo, quando houver); SOS; reações/LPS com menor esforço; avanço que supera resistência. | Fase inicial sem clareza; testes contraditórios; oferta ainda produzindo progresso descendente; ausência de confirmação de força. |
| **Distribuição** | Movimento de alta anterior ou processo de parada de markup. | Diminuição da eficácia da demanda; PSY/BC/AR/ST quando presentes; esforços compradores sem progresso; resposta nos testes de resistência; sinais de fraqueza. | Teste de demanda em C (UT/UTAD ou teste alternativo, quando houver); SOW; rallies/LPSY fracos; perda/fracasso em recuperar suporte. | Fase inicial ambígua; demanda ainda avança; testes não resolvidos; ausência de confirmação de fraqueza. |
| **Reacumulação** | Pausa durante tendência de alta mais ampla. | Se a estrutura é compatível com pausa/construção dentro da tendência, e não uma distribuição no topo; volume/resultado nas reações e avanços; testes de oferta; capacidade de preservar a tendência maior. | Reações progressivamente menos eficazes, testes de oferta e posterior SOS/retomada; oscilação interna pode permanecer no lado inferior do TR sem, isoladamente, invalidar reacumulação. | A fase A pode parecer distribuição; permanência no range não resolve a classificação; exige evidência de força/retomada ou alternativa explícita. |
| **Redistribuição** | Pausa durante tendência de baixa mais ampla. | Se a estrutura é compatível com pausa/construção dentro do markdown, e não acumulação de fundo; esforço nas altas e baixas; testes de demanda; incapacidade de recuperar níveis. | Demanda progressivamente menos eficaz, SOW, rallies/LPSY fracos e retomada do markdown. | A fase A pode parecer acumulação; um clímax vendedor pode marcar redistribuição; sem continuidade de fraqueza, manter indeterminado. |

### 6.1 Acumulação: critérios contextuais e fases

**Fase A — parada do markdown [FONTE].** PS/SC podem sinalizar entrada de suporte após queda; AR ajuda a formar o limite superior inicial; ST testa novamente a região do SC. A redução de spread e volume na aproximação do suporte pode indicar menor oferta. Nem toda parada apresenta clímax nítido; a ausência de PS/SC dramáticos não encerra a possibilidade, mas reduz a nitidez da classificação.

**Fase B — construção da causa [FONTE].** A hipótese é que o TR está construindo causa para markup. Podem ocorrer múltiplos STs e movimentos de upthrust na parte superior. No modelo clássico, os grandes participantes seriam compradores líquidos, mas isso não pode ser observado diretamente apenas pelo gráfico; em BTC, registrar como interpretação hipotética. No comportamento de preço/volume, observar se os movimentos descendentes obtêm menos resultado ou vêm acompanhados por esforço menor ao longo do tempo.

**Fase C — teste da oferta remanescente [FONTE].** Pode incluir Spring/shakeout abaixo do suporte com retorno ao TR, seguido por Test; porém, o teste pode acontecer mais alto no range e as esquemáticas também admitem acumulação sem Spring. Logo, Spring ausente não invalida acumulação e Spring isolado não a confirma.

**Fase D — evidência de demanda dominante [FONTE].** Espera-se maior eficácia dos avanços: SOS com spread/volume mais fortes, e reações/LPS menores em spread e volume. O preço pode deslocar-se até o topo do TR. É uma fase de evidência interna de força crescente, não apenas um candle de alta.

**Fase E — markup fora do TR [FONTE].** O preço deixa a faixa e a demanda predomina; recuos podem ser mais curtos. Novos TRs em nível superior podem ocorrer durante a tendência e constituir reacumulação.

### 6.2 Distribuição: critérios contextuais e fases

**Fase A — parada do markup [FONTE].** PSY/BC podem fornecer primeira evidência de oferta; AR e ST ajudam a delimitar a faixa. A parada pode ser menos climática, com menor progresso em altas sucessivas e redução de spread/volume antes da oferta tornar-se mais evidente.

**Fase B — construção da causa para markdown [FONTE].** A hipótese é de oferta se tornando mais eficaz e de demanda sendo progressivamente esgotada. SOWs podem surgir com expansão de spread e volume para baixo. O modelo de participantes líquidos vendedores pertence à interpretação tradicional e não prova quem efetivamente negociou BTC.

**Fase C — teste da demanda remanescente [FONTE].** UT/UTAD podem ultrapassar resistência e retornar ao TR; em estruturas fracas, o teste pode ocorrer como topo inferior dentro da faixa. UT/UTAD não são eventos obrigatórios. Um rompimento falso de resistência só recebe rótulo Wyckoff se contexto, localização e sequência sustentarem a classificação.

**Fase D — evidência de oferta dominante [FONTE].** O preço se desloca em direção ao suporte ou através dele; SOWs e rallies fracos/LPSY sustentam a hipótese. A perda do ponto médio após UT/UTAD é citada pela fonte como evidência adicional, mas não deve ser convertida em gatilho universal ou único.

**Fase E — markdown fora do TR [FONTE].** O preço sai da faixa com oferta em controle; o antigo suporte pode ser testado como resistência e os rallies podem ser fracos. Após queda importante, outro TR pode iniciar redistribuição ou acumulação, exigindo nova leitura do contexto.

### 6.3 Reacumulação versus distribuição; redistribuição versus acumulação

**[FONTE]** A distinção entre reacumulação e distribuição pode ser difícil no início: a Fase A de reacumulação pode parecer distribuição. O contexto maior e as evidências das Fases B–D são mais informativos do que a geometria isolada. A fonte recente da Wyckoff Analytics descreve, como pistas, comportamento de volume nas reações, evolução da amplitude/velocidade dos swings, teste de oferta/demanda e resposta posterior (SOS/LPS versus SOW/LPSY). Esses elementos são pistas combinadas, não limiares determinísticos.

| Pergunta | Mais compatível com reacumulação | Mais compatível com distribuição |
|---|---|---|
| Contexto anterior | Tendência de alta ainda estruturalmente preservada. | Alta anterior madura, perdendo capacidade de progressão. |
| Reações ao suporte | Em geral, esforço/volume e resultado descendente tendem a enfraquecer. | A oferta nas quedas continua eficaz ou ganha força. |
| Ralis | Avanços preservam capacidade de recuperar resistência e ampliar progresso. | Ralis ficam mais estreitos/fracos e falham em sustentar níveis. |
| Teste tardio | Teste de oferta pode ocorrer por Spring ou mais alto; nenhum é obrigatório. | Teste de demanda pode ocorrer por UT/UTAD ou topo inferior; nenhum é obrigatório. |
| Resposta subsequente | SOS e LPS apoiam retomada de alta. | SOW e LPSY apoiam retomada de baixa. |
| Confirmação | Retomada coerente com a tendência maior. | Perda/fracasso de recuperação de suporte e retomada de markdown. |

Para redistribuição versus acumulação, aplicar a lógica inversa sem assumir simetria perfeita: avaliar a tendência maior de baixa, o esforço dos ralis, a capacidade de recuperar resistência, os testes de demanda e a resposta subsequente. Uma fase A com venda climática pode aparecer na redistribuição; por isso, o evento inicial não decide sozinho.

## 7. Taxonomia de lateralizações: o que Wyckoff permite afirmar

A taxonomia comum é uma taxonomia de observação. Ela não obriga Wyckoff a usar todos os nomes. A matriz abaixo separa o que a escola sustenta diretamente do que será apenas descrito ou mantido como `NÃO DEFINIDO`.

| Família observável | Enquadramento macro Wyckoff | Status do rótulo Wyckoff | Conduta de espera típica |
|---|---|---|---|
| **Range horizontal / box / TR** | Correspondência direta com o conceito de Trading Range quando a tendência precedente foi interrompida e há equilíbrio relativo com limites observáveis. | `TR_OBSERVAVEL`; hipótese de tipo (acc/dist/reacc/redist) separada. | `AGUARDAR_MACRO` até regime e limites; `AGUARDAR_LOCALIZACAO` no centro. |
| **Range bounce / rotação entre bordas (`RANGE_BOUNCE`)** | Comportamento interno do TR; reação em uma borda e deslocamento em direção à outra. | Não é, isoladamente, uma categoria direcional ou setup Wyckoff. Requer testes/repetição e resposta de oferta/demanda. | `AGUARDAR_BORDA` enquanto a reação não estiver validada; no centro, `AGUARDAR_LOCALIZACAO`. |
| **Rotação no equilíbrio / mid-range** | Oscilação interna em zona média do TR, com pouco progresso líquido. | Descrição da localização/comportamento, não evento de acumulação/distribuição. | `AGUARDAR_LOCALIZACAO`; sinais micro isolados no centro não liberam viés macro. |
| **Compressão / coil** | Pode ocorrer dentro de um TR ou durante uma pausa direcional. | `NÃO DEFINIDO` como classificação Wyckoff autônoma universal. Observar esforço/resultado e antecedente, sem inferir direção. | `AGUARDAR_RESOLUCAO` se não houver expansão, teste ou evidência de aceitação. |
| **Triângulo simétrico/ascendente/descendente** | Pode ser geometria observável de contração dentro de uma faixa ou pausa. | `NÃO DEFINIDO` como rótulo direcional Wyckoff universal; a geometria não prova acúmulo nem lado de rompimento. | `AGUARDAR_RESOLUCAO`; não antecipar breakout. |
| **Canal inclinado / range diagonal** | Deve ser avaliado como tendência/correção canalizada ou oscilação inclinada, conforme progressão dos swings. | `NÃO DEFINIDO` como TR horizontal; não renomear todo canal como acumulação/distribuição. | `AGUARDAR_MACRO` se tendência versus pausa inclinada não estiver distinguida. |
| **Consolidação pós-impulso / flag / pennant** | Pausa após deslocamento; pode ser compatível com reacumulação/redistribuição apenas se contexto maior e evidências próprias sustentarem. | Flag/pennant não é sinônimo de reacumulação/redistribuição. | `AGUARDAR_LOCALIZACAO` ou `AGUARDAR_RESOLUCAO`; esperar sinais de preservação/fracasso da tendência. |
| **Broadening / range expansivo** | Faixa com extremos progressivamente mais amplos; equilíbrio instável. | `NÃO DEFINIDO` como categoria clássica própria; limites móveis tornam o TR menos confiável. | `SEM_LEITURA_OPERACIONAL` ou `AGUARDAR_MACRO` até limites e resposta ficarem legíveis. |
| **Ranges aninhados / sobrepostos** | Um TR pode coexistir dentro de uma estrutura de grau maior; cada grau precisa de limites e antecedentes próprios. | Aplicação multiescala por inferência; não somar a mesma oscilação como várias confirmações. | `AGUARDAR_LOCALIZACAO` quando grau maior e menor apontarem locais diferentes sem regra de prioridade definida. |
| **Chop / congestionamento irregular** | Movimento com sobreposição e ausência de limites/testes reproduzíveis não satisfaz automaticamente a leitura de TR. | `NÃO CLASSIFICAR` como TR ou fase até obter estrutura identificável. | `SEM_LEITURA_OPERACIONAL`; bloquear a extrapolação direcional. |
| **Rompimento, falso rompimento e reentrada** | Evento de transição em torno da borda do TR; pode contribuir para Spring/UT/UTAD/SOS/SOW apenas com contexto e critérios próprios. | Não é um tipo de TR; evento de transição. | `AGUARDAR_RESOLUCAO` após retorno à faixa; `AGUARDAR_RETESTE` se houver saída inicial sem confirmação suficiente. |

### 7.1 Regra semântica

- `TR_OBSERVAVEL` descreve regime/faixa; `ACCUMULATION`, `DISTRIBUTION`, `REACCUMULATION` e `REDISTRIBUTION` são hipóteses específicas.
- Bounce isolado não prova range bounce; uma rotação estabelecida precisa de limites e respostas observáveis.
- Spring não é sinônimo de sweep/raid; UT/UTAD não são sinônimos de qualquer captura de máxima.
- Um breakout por pavio seguido de reentrada é observação de transição; o rótulo Spring/UT só depende do lado, do contexto e do teste subsequente.
- As esquemáticas são modelos de referência e admitem variantes; fases não devem ser preenchidas à força quando os eventos não aparecem.

## 8. PH-02.2A — estados de espera macro e condições de liberação

Esta seção converte as distinções acima em estados operacionais alinhados ao DOC-COMMON-01. São **regras de governança da análise** e operacionalizações de pesquisa; não afirmam que a escola tenha nomeado literalmente cada estado.

### 8.1 Matriz de decisão

| Estado | Aplicar quando | O que observar enquanto aguarda | Condição verificável de liberação | Quando retornar/bloquear |
|---|---|---|---|---|
| `AGUARDAR_MACRO` | A tendência anterior, a parada ou a própria existência do TR não estão claras; sinais de alta e baixa competem. | Progressão dos swings, reação em extremos anteriores, esforço/resultado e eventual estabilização de limites. | Classificação de contexto reproduzível como tendência, TR observável ou transição definida; hipótese alternativa registrada. | Novo extremo/continuação contradiz a hipótese; feed ou escalas entram em conflito. |
| `AGUARDAR_LOCALIZACAO` | O regime pode estar identificado, mas preço está na região central do TR, sem assimetria de localização, ou fora da zona relevante. | Deslocamento do preço para uma borda ou região definida pela hipótese; evolução da rotação. | Chegada a zona/borda relevante e observação do teste/reação. Isso apenas libera avaliação, não entrada. | Preço permanece em chop/centro ou perde a delimitação do TR. |
| `AGUARDAR_BORDA` | Preço aproxima-se de suporte/resistência, mas ainda não há teste e resposta suficientes para avaliar oferta/demanda. | Se a aproximação ocorre com expansão/contração de spread e volume; se há progresso, rejeição, aceitação ou absorção aparente. | Reação/teste observável comparado ao movimento precedente, com consequência subsequente compatível ou hipótese enfraquecida explicitamente. | A borda é atravessada e aceita; ou limites são invalidados; classificar nova transição. |
| `AGUARDAR_RESOLUCAO` | Compressão, triângulo, range expansivo, falha de rompimento ou reentrada ainda não mostram lado dominante. | Ação preço-volume após a borda; aceitação fora, retorno, rejeição, progressão e eventual SOW/SOS. | Resolução observável: aceitação/continuidade fora, ou rejeição/retorno com sequência compatível; declarar qual hipótese foi confirmada/enfraquecida. | Rompimento falha e o preço retorna para a faixa; ou movimento oposto invalida o cenário. |
| `AGUARDAR_RETESTE` | Houve deslocamento inicial para fora do TR, mas o modelo de análise adotado exige teste/reação da borda e ainda não o observou. | Comportamento do preço ao retornar à região rompida; esforço/resultado no reteste e progressão posterior. | Reteste segura/falha de forma observável e o movimento subsequente preserva a hipótese. Se a hipótese não exigir reteste, justificar outro critério previamente registrado. | Reentrada e aceitação dentro do TR; ou recuperação/queda que invalida a direção inferida. |
| `SEM_LEITURA_OPERACIONAL` | Limites são instáveis, não há TR reproduzível, o mercado está em chop ou os dados são insuficientes/incomparáveis. | Melhorar delimitação/feed; aguardar novo contexto; não produzir viés por obrigação. | Obtenção de dados confiáveis e estrutura reproduzível. | Manter enquanto a incerteza persistir; não trocar por sinal micro. |

### 8.2 Regra de localização: borda, centro e fora

1. **Borda superior/inferior:** proximidade da zona de resistência/suporte torna a observação relevante, mas não significa automaticamente rejeição, Spring, UT, SOS ou SOW. É preciso examinar o resultado do teste.
2. **Centro:** em regra, a relação entre invalidação/localização e os extremos da faixa fica menos favorável e a rotação interna domina a observação. A decisão padrão é `AGUARDAR_LOCALIZACAO`, sem transformar o ponto médio em barreira absoluta.
3. **Fora:** preço fora do TR ainda pode representar apenas uma excursão. Distinguir penetração intrabar, fechamento, follow-through, retorno, reteste e aceitação. Não reclassificar para markup/markdown por um único pavio.
4. **Mudança de limites:** se novo comportamento justifica redefinir a faixa, preservar o registro dos limites antigos e do evento que tornou a nova delimitação necessária; não redesenhar retroativamente para fazer o cenário caber.

### 8.3 Sequência macro de decisão

1. **Contexto anterior:** identificar se houve tendência de alta, tendência de baixa ou contexto indeterminado.
2. **Parada/transição:** verificar se a progressão anterior foi realmente interrompida.
3. **TR observável:** identificar limites e equilíbrio relativos; caso contrário, permanecer em `AGUARDAR_MACRO` ou `SEM_LEITURA_OPERACIONAL`.
4. **Hipótese de escola:** iniciar com `TR_OBSERVAVEL`; classificar acumulação/distribuição/reacumulação/redistribuição somente quando antecedente, comportamento interno e testes sustentarem.
5. **Localização:** marcar borda superior, centro, borda inferior ou fora, com método explicitado.
6. **Estado de espera:** selecionar um único estado primário e registrar estados secundários apenas se necessário, para evitar ambiguidade.
7. **Liberação:** declarar a observação exata que encerra a espera. Se não houver critério observável, permanecer aguardando.
8. **Micro:** a liberação macro permite apenas iniciar a avaliação micro sob o DOC-COMMON-04; não constitui sinal nem autorização de entrada.

### 8.4 Hierarquia para conflito e falha

- Contexto maior preservado + TR interno: manter tendência maior como hipótese e avaliar reacumulação/redistribuição; não inferir reversão apenas por desaceleração.
- Contexto maior rompido + ausência de confirmação oposta: `AGUARDAR_MACRO`; não escolher a direção nova apenas porque o extremo anterior foi violado.
- Evidência interna conflitante (ex.: volume sugere absorção, mas preço continua produzindo novos extremos contra a hipótese): reduzir confiança e classificar `INDETERMINADO` até a sequência resolver.
- Mesma observação replicada em múltiplos timeframes, nomes ou indicadores: agrupar sob o mesmo `underlying_observation_id`; não contar como confirmação independente.

## 9. BTC: adaptações e limites específicos

### 9.1 Volume e venues

**[EXTERNO]** A fragmentação entre exchanges/instrumentos impede tratar volume de uma venue como retrato completo do mercado. Para pesquisa, a regra mínima é:

- escolher um feed/venue primário por análise ou descrever método de agregação;
- separar volume spot e volume de contratos perpétuos/futuros;
- manter unidade (BTC/base ou quote) e janela constantes;
- registrar se o preço é last, mark ou index;
- não usar OI, funding, liquidações, delta/CVD ou book como substitutos do volume Wyckoff: são dados complementares, com hipóteses separadas;
- se a fonte estiver incompleta ou não comparável, marcar `INDETERMINADO`.

### 9.2 Ciclo e sessões

A pesquisa não pressupõe que sessões de ações, forex ou horários de abertura de bolsa se apliquem ao BTC. A janela temporal deve ser definida pelo estudo e pelo feed; padrões de horário só podem ser introduzidos como hipótese independente. O TR é delimitado pelo comportamento do instrumento, não por sessões importadas automaticamente.

### 9.3 Força relativa e benchmark

O teste tradicional de força relativa compara um ativo a um mercado/índice de referência. Para BTC, ainda não há benchmark universal adotado. Qualquer comparação com índice amplo, BTC dominance, altcoin index, dólar ou outro proxy precisa definir pergunta, série, janela e critério antes do teste. Até lá: `NÃO DEFINIDO` como requisito.

### 9.4 P&F e objetivo de causa

A lei de causa e efeito é ligada à contagem horizontal em P&F. Não substituir o método por altura do range, ATR ou multiplicador arbitrário. Quando P&F for usado, registrar box size, reversal amount, escala, âncora/colunas incluídas e regra de contagem; o objetivo projetado continua potencial, não certeza. Aplicabilidade e calibração para BTC são `NÃO VERIFICADO` nesta entrega.

## 10. Hipóteses operacionais falsificáveis para BTC

| ID | Hipótese | Variáveis observáveis | Evidência que apoiaria | Evidência que refutaria/enfraqueceria | Status |
|---|---|---|---|---|---|
| H-WYK-MAC-001 | Um TR macro delimitado por tendência anterior interrompida, limites estáveis e testes reproduzíveis reduz classificações falsas em comparação com caixas desenhadas por extremos retrospectivos. | Swings anteriores, estabilidade das zonas, número/sequência de testes, redraws. | Concordância entre analistas e baixa frequência de limites redesenhados. | Discordância elevada ou classificação dependente de ajuste retrospectivo. | `HIPÓTESE — NÃO TESTADA` |
| H-WYK-MAC-002 | A leitura conjunta de esforço/resultado nas aproximações às bordas discrimina melhor as hipóteses de acumulação/distribuição do que a geometria do range isolada. | Spread, volume relativo, progresso líquido, fechamento, reação posterior, localização. | Critérios preço-volume acrescentam informação fora da amostra. | Sem ganho sobre baseline geométrico simples; resultados instáveis entre venues. | `HIPÓTESE — NÃO TESTADA` |
| H-WYK-MAC-003 | A distinção entre reacumulação e distribuição exige contexto anterior e evidência posterior, e não pode ser resolvida de modo confiável apenas pela Fase A. | Tendência precedente, Fases A–D, resposta de volume, SOS/SOW e resultado posterior. | Classificação precoce tem menor precisão que classificação com B–D, sem look-ahead. | Evidência objetiva mostra que contexto/etapas adicionais não melhoram a classificação. | `HIPÓTESE — NÃO TESTADA` |
| H-WYK-MAC-004 | O uso explícito de estados macro de espera diminui entradas analíticas prematuras no centro, em chop e em compressões não resolvidas. | Localização, estado, sinais micro existentes, decisão de avaliar/não avaliar. | Casos classificados como espera evitam falsos gatilhos sem eliminar toda resolução válida. | Bloqueios são arbitrários, não reproduzíveis ou não melhoram resultados. | `HIPÓTESE — NÃO TESTADA` |
| H-WYK-MAC-005 | A consistência do feed/venue altera a leitura de esforço/resultado em BTC. | Volume por venue/instrumento, spread, feed, agregação, discrepância entre séries. | Diferenças de classificação acompanham mudanças de feed/venue. | Classificações permanecem robustas entre séries comparáveis. | `HIPÓTESE — NÃO TESTADA` |

## 11. Casos de controle e contraexemplos

| Observação | Classificação admissível | Classificação que não deve ser forçada |
|---|---|---|
| Uma queda forte é seguida por um único bounce, sem faixa delimitada. | Reação após queda; `TR` ainda não confirmado. | Acumulação ou range bounce estabelecido. |
| Preço alterna entre duas zonas repetidamente após markdown, mas os testes ainda mostram oferta eficaz. | `TR_OBSERVAVEL`; acumulação é hipótese fraca/pendente. | Acumulação confirmada apenas porque existe box. |
| Após markup, preço lateraliza; primeira fase parece distribuição, mas ralis posteriores preservam força e reações perdem eficácia. | `TR_OBSERVAVEL`; reacumulação possível, confirmação pendente. | Distribuição por semelhança visual da Fase A. |
| Após rally, preço testa resistência e falha, SOW e LPSY se desenvolvem. | Hipótese de distribuição ganha sustentação. | UTAD obrigatório se não ocorreu. |
| Uma mínima é ultrapassada por pavio e o preço volta imediatamente, sem contexto de TR nem teste posterior. | Excursão/reentrada observável; indeterminado. | Spring automático. |
| Triângulo contrai amplitude, mas não houve resolução. | Compressão/triângulo como observação. | Acumulação ou direção de breakout. |
| Canal inclinado mantém topos e fundos ascendentes. | Tendência/canal; examinar pausa e progressão. | TR horizontal ou reacumulação automática. |
| Volume de um venue cai, mas outro venue mostra atividade diferente; há divergência de feed. | Leitura de esforço inconclusiva até definir feed/agregação. | Redução de oferta no mercado inteiro. |

## 12. Checklist de saída da PH-02.2/02.2A

- [ ] Tendência, parada, TR e transição são conceitos separados.
- [ ] A definição de TR exige contexto precedente, limites e equilíbrio relativo.
- [ ] TR genérico não foi confundido com acumulação/distribuição.
- [ ] Acumulação/distribuição/reacumulação/redistribuição são hipóteses contextuais, não formas visuais automáticas.
- [ ] Fases A–E foram descritas sem exigir todos os eventos ou uma sequência rígida.
- [ ] Spring e UTAD foram tratados como opcionais; um sweep isolado não recebe esses rótulos automaticamente.
- [ ] Reacumulação versus distribuição considera contexto maior e evidência nas fases B–D.
- [ ] Cada tipo de lateralização foi mapeado; `NÃO DEFINIDO` e `INDETERMINADO` permanecem disponíveis.
- [ ] Estados `AGUARDAR_*` e `SEM_LEITURA_OPERACIONAL` têm condições de uso e de liberação.
- [ ] A liberação macro autoriza somente avaliação micro, não uma entrada.
- [ ] Dados/venue, preço e volume para BTC foram identificados; limitações estão declaradas.
- [ ] Hipóteses são falsificáveis e estão marcadas como não testadas.
- [ ] Não há alegação de edge, backtest ou confirmação empírica.

## 13. Limitações desta entrega

**Não foi executado backtest, replay de mercado, teste fora da amostra ou análise estatística de resultados. Este documento não constitui teste de mercado, resultado testado ou evidência de edge.**

1. Este estudo operacionaliza critérios para pesquisa, mas não testa sua precisão em BTC.
2. A leitura de acumulação/distribuição baseada em oferta/demanda inferidas de candles e volume permanece uma interpretação; não revela a identidade ou intenção de participantes.
3. Os materiais centrais consultados foram originalmente formulados/ilustrados com ações; a aplicação a BTC exige validação por venue, instrumento e período.
4. Não há limiares universais de volume, spread, duração, número de testes ou proximidade à borda estabelecidos nesta entrega. Qualquer limite futuro deve ser pré-registrado e testado.
5. O centro geométrico é apenas referência de localização; não é equilíbrio econômico ou VWAP/POC automaticamente.
6. A saída de um TR pode falhar, reentrar ou formar outro TR. A classificação deve ser atualizada sequencialmente, sem hindsight.
7. Os estados de espera são uma camada de controle analítico alinhada ao DOC-COMMON, não conceitos históricos atribuídos literalmente a Wyckoff.

## 14. Fontes e rastreabilidade

**SRC-WYK-001 — Wyckoff Analytics, “Wyckoff Method: Real Rules of the Game”.**
- URL: https://www.wyckoffanalytics.com/wyckoff-method/
- Acesso: 2026-12-24.
- Tipo: fonte especializada de ensino da metodologia; contém apresentação das cinco etapas, leis, TRs, esquemáticas e fases A–E.
- Apoia: definição de TR como tendência interrompida/equilíbrio relativo; diferença entre acumulação e distribuição; papel de P&F; eventos e fases; caráter opcional de Spring/UTAD; critérios preço-volume.
- Limite: exemplos e regras foram apresentados majoritariamente para ações; descrições de participantes institucionais são parte do modelo explicativo, não dados diretos de identidade/posição.

**SRC-WYK-002 — StockCharts ChartSchool, “The Wyckoff Method: A Tutorial”.**
- URL: https://chartschool.stockcharts.com/table-of-contents/market-analysis/wyckoff-analysis-articles/the-wyckoff-method-a-tutorial
- Acesso: 2026-12-24.
- Tipo: tutorial especializado; o conteúdo metodológico é apresentado com atribuição à equipe Wyckoff Analytics.
- Apoia: cinco etapas, leis, análises de TR, fases e testes de compra/venda; contraponto/segunda apresentação do material de referência.
- Limite: não constitui estudo empírico de BTC; não deve ser tratado como fonte totalmente independente de SRC-WYK-001 em trechos reproduzidos.

**SRC-WYK-003 — Wyckoff Analytics, “Wyckoff Reaccumulation vs Distribution: How to Tell Which One You’re In”.**
- URL: https://www.wyckoffanalytics.com/wyckoff-reaccumulation-vs-distribution-how-to-tell-which-one-youre-in/
- Publicação indicada na página: 2026-09-28.
- Acesso: 2026-12-24.
- Tipo: material especializado recente da própria organização.
- Apoia: ambiguidade inicial entre reacumulação e distribuição; comparação de volume nos dips, evolução dos swings, testes e confirmação subsequente; importância do contexto maior.
- Limite: pistas didáticas, não algoritmo validado nem limiares quantitativos; organização autora coincide com SRC-WYK-001, portanto não contar como evidência independente.

**SRC-BTC-001 — S&P Global, “A dive into liquidity demographics for crypto asset trading”.**
- URL: https://www.spglobal.com/en/research-insights/special-reports/liquidity-demographics-for-crypto-asset-trading
- Publicação: aproximadamente 2025 (a página identifica o relatório como publicado há cerca de 1,6 anos no momento da consulta).
- Acesso: 2026-12-24.
- Tipo: pesquisa de mercado/microestrutura.
- Apoia: fragmentação de volume e liquidez entre plataformas, ativos e mercados.
- Limite: relatório amplo de criptoativos; não valida as fases Wyckoff nem uma regra de trading BTC.

**SRC-BTC-002 — Jeon, Y.; Samarbakhsh, L.; Hewitt, K. “Fragmentation in the Bitcoin market: Evidence from multiple coexisting order books”. Finance Research Letters, 2021, artigo 101654. DOI: 10.1016/j.frl.2020.101654.**
- URL: https://www.sciencedirect.com/science/article/pii/S1544612320301136
- Acesso: 2026-12-24.
- Tipo: artigo acadêmico de microestrutura.
- Apoia: fragmentação entre livros de ofertas de múltiplas exchanges no período de dados estudado (2017–2019).
- Limite: período histórico específico; não descreve necessariamente a configuração atual de todos os venues; não valida os modelos Wyckoff.

## 15. Próxima tarefa

PH-02.3 — inventário de eventos micro Wyckoff e fichas em DOC-COMMON-03. A análise deve aprofundar PS, SC, BC, AR, ST, Spring, Test, UT/UTAD, SOS/SOW, LPS/LPSY e outros eventos pertinentes, separando pré-condições, observáveis, sequência, confirmação, invalidação e casos falsos. A ponte macro–micro fica para PH-02.4; não antecipar setups de continuação/reversão nesta entrega.