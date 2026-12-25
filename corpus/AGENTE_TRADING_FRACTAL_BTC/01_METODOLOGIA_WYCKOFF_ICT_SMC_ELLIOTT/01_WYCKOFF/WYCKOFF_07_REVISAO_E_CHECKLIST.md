---
document_id: DOC-WYCKOFF-07
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-02
subphase_id: PH-02.9
version: 1.1
created_at: 2026-12-25
status: READY_FOR_REVIEW
approval_history: ["v1.0 / PH-02.8 APPROVED_BY_USER on 2026-12-25; approval applies only to v1.0 content"]
epistemic_status: SOURCE_CRITIQUE_WITH_OPERATIONAL_INFERENCES_AND_UNTESTED_HYPOTHESES
owner: ChatGPT research
purpose: Preserve the approved PH-02.8 source critique and add PH-02.9 adversarial counterexamples, false-positive challenges, timestamp/look-ahead controls, roll/continuous-series contamination checks and inconclusive classifications, exclusively for the project futures universe; no empirical market sample or executable setup is claimed.
dependencies: [DOC-WYCKOFF-00 v1.0, DOC-WYCKOFF-01 v1.0, DOC-WYCKOFF-02 v1.0, DOC-WYCKOFF-03 v1.0, DOC-WYCKOFF-04 v1.0, DOC-WYCKOFF-05 v1.0, DOC-WYCKOFF-06 v1.0, DOC-COMMON-01 v3.0, DOC-COMMON-02 v3.0, DOC-COMMON-03 v3.0, DOC-COMMON-04 v3.0]
required_inputs: [DOC-WYCKOFF-00 a 06, DOC-COMMON-01 a 04, fontes identificadas nas seções 12–13]
not_consulted_by_design: [SOT/Bot repositories and internal files, REGISTRO_OFICIAL_REPOSITORIOS_REFERENCIA.md, DOSSIE_INICIAL_CONCILIACAO_WYCKOFF_PO3_ICT_COM_SOT.md, GPT_CLOUD_CODE_RECOMMENDATION_HANDOFF_PROTOCOL_RHP.md]
next_step: Revisão final do Gate PH-02 e homologação explícita da versão 1.1; somente depois iniciar PH-03.1 (SMC).
---

# WYCKOFF 07 — CRÍTICA DAS DEFINIÇÕES E FORÇA DAS EVIDÊNCIAS

## 1. Objetivo e limites

Esta etapa não pretende provar que Wyckoff funciona, nem construir um setup. Seu objetivo é identificar onde a terminologia e as sequências podem ser interpretadas de modo diferente, onde uma leitura pode depender de hindsight e quais afirmações têm suporte metodológico, mas ainda não têm validação empírica para os futuros do projeto.

**Universo operacional exclusivo:** futuros CME BTC/MBT, CME NQ/MNQ, COMEX GC/MGC, CME ES/MES, ICE Brent B e COMEX SI/SIL. XAU, XAG, NDX, SPX e BRR são referências; não substituem o contrato observado. Spot, cash equities/ETFs, CFDs e OTC estão fora do universo operacional. Futuros perpétuos cripto, se algum dia forem incluídos, permanecem subclasse separada por venue e regras próprias.

**Não faz parte desta entrega:** entradas, stops, alvos, sizing, alavancagem, horário operacional, ordem, gestão, execução, otimização, backtest, replay, OOS ou alegação de edge. Esses itens não são inferidos por esta revisão.

## 2. Síntese crítica

A contribuição mais robusta da linguagem Wyckoff é **contextual e sequencial**: primeiro observar regime e localização; depois formular uma hipótese sobre o comportamento relativo de oferta/demanda; em seguida observar testes e respostas; por fim manter, enfraquecer, invalidar ou reclassificar a hipótese. A forma visual isolada de um candle ou de uma excursão de preço não sustenta sozinha uma classificação completa.

A crítica identificou cinco riscos recorrentes:

1. **Transformar esquemas em requisitos rígidos.** Spring e UTAD aparecem em esquemas clássicos, mas não são elementos obrigatórios em todas as estruturas. Algumas fontes educacionais recentes usam linguagem mais prescritiva e podem levar o leitor a exigir uma versão específica de Fase C.
2. **Trocar observação por rótulo cedo demais.** “A mínima foi ultrapassada e o preço fechou novamente dentro da faixa” é observação; “Spring” é hipótese de classificação. A segunda exige pré-condição de TR/suporte, localização, sequência e resposta posterior.
3. **Confundir termos de granularidade diferente.** Test, Secondary Test (ST), Spring, UT, UTAD, SOS/SOW e LPS/LPSY têm funções relacionadas, mas não são sinônimos nem rótulos intercambiáveis.
4. **Atribuir intenção ou identidade a partir do gráfico.** Composite Operator/Composite Man funciona como dispositivo heurístico; o preço e o volume públicos não identificam, por si, uma entidade, grupo coordenado ou intenção manipulativa.
5. **Confundir coerência retrospectiva com evidência preditiva.** Uma leitura pode parecer óbvia depois de conhecer o desfecho. A classificação precisa usar apenas informação disponível no timestamp de decisão, com fronteiras e critérios definidos antes da resposta posterior.

## 3. Hierarquia epistemológica usada nesta revisão

| Classe | O que significa | O que permite afirmar |
|---|---|---|
| `FATO_DE_FONTE` | Uma fonte identificável declara uma especificação ou definição. | “A fonte X descreve o evento Y desta forma.” Não significa que a regra seja universal ou lucrativa. |
| `CONVERGENCIA_METODOLOGICA` | Fontes metodológicas compatíveis descrevem uma função semelhante. | Há convergência de ensino/terminologia. Deve-se verificar dependência entre fontes e republicações. |
| `DIVERGENCIA_DE_FONTE` | Fontes ou educadores atribuem requisitos diferentes que alteram a classificação. | A diferença precisa ser explicitada; não selecionar a versão mais conveniente após ver o gráfico. |
| `OPERACIONALIZACAO_DE_PESQUISA` | Regra definida neste projeto para tornar a observação reproduzível. | É uma proposta de classificação, não uma citação literal de Wyckoff. |
| `HIPOTESE_NAO_TESTADA` | Proposição falsificável sem teste executado. | Pode orientar um protocolo futuro; não deve ser anunciada como descoberta. |
| `RESULTADO_EMPIRICO` | Saída de protocolo pré-registrado sobre dados identificados, com validação e custos. | Somente a evidência efetivamente coletada permite esta classificação. Não há resultado empírico nesta entrega. |

Uma fonte metodológica pode sustentar a definição de Spring, mas não comprova a frequência, a taxa de sucesso, a rentabilidade, a estabilidade entre contratos ou a transferibilidade para NQ, ES, GC, Brent, SI e BTC.

## 4. Divergências que mudam a classificação

### 4.1 Spring: evento definido versus requisito obrigatório

**Núcleo observável relativamente estável:** em um Trading Range de acumulação previamente delimitado, o preço ultrapassa o suporte, retorna e fecha de volta dentro da faixa. O comportamento posterior/teste é relevante para avaliar se a excursão revelou oferta remanescente ou falha do rompimento.

**Divergência identificada:** a Wyckoff Analytics descreve Spring/shakeout como elementos não obrigatórios e ilustra uma acumulação sem Spring; já alguns materiais educacionais mais prescritivos dizem que, sem Spring (ou teste menor equivalente), a acumulação fica sem confirmação. Isso não é uma diferença cosmética: transforma um evento opcional em requisito de classificação.

**Decisão desta pesquisa:** Spring é um evento condicional, não condição universal de acumulação, reacumulação ou reversão. A ausência de Spring não confirma nem invalida a hipótese. Deve existir evidência alternativa de teste de oferta e, posteriormente, resposta compatível com demanda. Não inventar um Spring quando as pré-condições não existiam.

### 4.2 UT, UTAD e falso rompimento

- **UT:** penetração acima de resistência relevante e retorno/fechamento abaixo dela, interpretado como teste de demanda no contexto de TR.
- **UTAD:** forma tardia e contextual de upthrust associada a hipótese de distribuição após teste acima da resistência do TR.
- **Falso rompimento genérico:** descrição de comportamento de preço; não é automaticamente UT nem UTAD.

**Divergência/riscos:** algumas fontes didáticas fundem “wick acima de máxima”, UT e UTAD. Outras distinguem o timing, o antecedente e a função do UTAD. O material de Wyckoff Analytics explicita que UTAD não é elemento estrutural obrigatório e que um dos esquemas de distribuição não o contém.

**Decisão desta pesquisa:** registrar primeiro a excursão e o retorno. Só classificar UT/UTAD se houver TR e resistência definida antes do evento; UTAD exige ainda a posição contextual tardia em distribuição. Não inferir distribuição, intenção institucional ou markdown apenas pelo pavio.

### 4.3 Test versus Secondary Test (ST)

“Test” é usado como família ampla de exame da oferta/demanda em região relevante. “Secondary Test” (ST) normalmente aponta retorno à área de referência do Selling Climax (SC) ou Buying Climax (BC), ou à região de teste reconhecida no esquema. O uso varia entre materiais de ensino.

**Regra de pesquisa:** não rotular qualquer reteste de suporte/resistência como ST. Identificar o evento/região antecedente, o intervalo temporal, o comportamento de preço/volume relativo e a resposta. Quando a fonte usar “test” genericamente, manter o termo genérico.

### 4.4 SC/BC e clímax sem limiar universal

SC e BC descrevem episódios extremos de esforço e reação em contexto de parada, mas volume alto isolado não prova clímax. Um pico também pode ser causado por dado macro, anúncio, abertura, settlement, vencimento, rolagem, leilão ou alteração de feed.

A metodologia admite transições sem clímax clássico. Ausência de SC/BC não invalida automaticamente uma possível transição; tampouco autoriza renomear retrospectivamente a maior barra como clímax. Não foi identificada nas fontes consultadas uma regra quantitativa universal de spread, volume, duração ou amplitude que funcione nos seis futuros.

### 4.5 SOS/SOW, LPS/LPSY e BU/BUEC

SOS/SOW são sinais de eficácia relativa de demanda/oferta, não simples sinônimos de uma barra longa ou de um rompimento de estrutura. A avaliação exige progresso, spread, volume relativo, localização e resposta posterior. LPS/LPSY dependem de contexto/evento antecedente e de comportamento do recuo/rali. BU/BUEC pode descrever uma função semelhante à de um LPS após movimento de força; se ambos nomearem a mesma retração, devem compartilhar a observação subjacente.

**Regra de pesquisa:** não multiplicar rótulos relacionados como se fossem confirmações independentes. A ficha deve apontar qual observação mudou e qual nova observação, se houver, ocorreu em outro timestamp.

### 4.6 Fases A–E e simetria entre acumulação/distribuição

As fases são esquemas de organização da evolução de um TR, não uma sequência obrigatória e milimetricamente identificável em todo gráfico. A aparência inicial de uma reacumulação pode lembrar uma distribuição; a de uma redistribuição pode lembrar uma acumulação. A distinção depende do contexto antecedente e da evolução, não apenas da geometria.

**Regra de pesquisa:** permitir `TR_OBSERVAVEL`, `HIPOTESE_CANDIDATA`, `TRANSICAO` e `INDETERMINADO` sem forçar acumulação/distribuição. Não atribuir retrospectivamente a fase A–E apenas para fazer o desenho caber no esquema.

### 4.7 Composite Operator / Composite Man

O conceito deve ser tratado como **heurística agregada** para pensar o efeito líquido de participantes grandes, não como identificação de um operador concreto. O uso literal de frases como “instituições fizeram o Spring para capturar stops” excede o que um gráfico público de preço/volume demonstra.

**Regra de pesquisa:** descrever comportamento observável (“o preço penetrou, retornou e a oferta não manteve progresso”) sem atribuir motivação, coordenação ou manipulação a uma pessoa/grupo não observável.

### 4.8 Causa e efeito / Point-and-Figure

A formulação didática tradicional liga construção de causa à contagem horizontal em Point-and-Figure (P&F). Substituir essa contagem por altura visual do range, ATR ou múltiplo arbitrário é uma nova operacionalização e não deve ser atribuída diretamente à fonte tradicional.

**Regra de pesquisa:** se uma métrica substituta vier a ser estudada, identificá-la como variante nova, pré-registrar parâmetros e avaliar separadamente. Esta revisão não calibra projeção, objetivo ou distância de preço.

## 5. Interpretação retrospectiva e riscos de hindsight

| Risco | Como surge | Controle mínimo |
|---|---|---|
| Delimitação retrospectiva do TR | Bordas são redesenhadas depois do rompimento para encaixar Spring/UTAD. | Guardar limites, método e timestamp de delimitação antes do evento. |
| Clímax escolhido pelo desfecho | A barra de maior volume só passa a ser chamada SC/BC depois da recuperação/queda. | Classificar como candidato no momento observável; registrar a confirmação separadamente. |
| Confirmação que volta no tempo | SOS/SOW posterior é usado para afirmar que o evento anterior já estava confirmado naquele momento. | Manter timestamps distintos para candidato, confirmação e eventual invalidação. |
| Fases preenchidas após o movimento | A–E são atribuídas para ajustar o desenho ao resultado conhecido. | Permitir fase não definida e estado indeterminado; preservar snapshots de classificação. |
| Seleção visual de exemplos | Casos que “funcionaram” são lembrados e os que falharam são descartados. | Amostra consecutiva ou seleção pré-definida; guardar todos os casos elegíveis, inclusive neutros. |
| Mudança de vencimento | Roll, back-adjustment ou série contínua desloca níveis e volume. | Identificar contrato e mês; analisar contrato antigo/novo separadamente; marcar `ROLL_TRANSITION`. |
| Confusão de sessão | Overnight, abertura, pausa e settlement têm comportamento distinto. | Registrar sessão e timezone da bolsa; comparar janelas equivalentes do mesmo contrato. |
| Look-ahead multi-timeframe | A vela macro ainda não encerrada é tratada como se seu fechamento já fosse conhecido. | Usar somente dados disponíveis no instante; timestamp de fechamento de cada escala. |
| Feed incompleto ou agregado | Volume, delta, footprint ou book muda conforme fornecedor/agregação. | Guardar feed, venue, granularidade, atraso, lacunas e método de cálculo. |

O protocolo de PH-02.9 deverá transformar estes riscos em casos adversariais reproduzíveis. A presente PH-02.8 identifica os riscos e define seus controles; ainda não afirma que todos foram executados em uma amostra de mercado.

## 6. Matriz de falsos positivos e alternativas

| Rótulo candidato | Falso positivo comum | Alternativa que precisa permanecer aberta | Evidência mínima antes de promover a hipótese |
|---|---|---|---|
| Spring | Pavio abaixo de mínima ou falso rompimento sem recuperação estável. | Breakdown verdadeiro, ruído, baixa liquidez, notícia ou transição de vencimento. | TR/suporte prévio, penetração, retorno para dentro e resposta/teste posterior. |
| UT | Pavio acima da resistência. | Rompimento aceito, teste de resistência, ruído ou gap. | Resistência prévia, retorno/fechamento abaixo e resposta posterior. |
| UTAD | Qualquer sweep de máxima chamado “distribuição”. | UT simples, falsa ruptura isolada ou continuação de alta. | Hipótese de distribuição anterior, posição tardia no TR, teste da demanda e falha de sustentação. |
| SC/BC | Barra de volume extremo em notícia, abertura ou vencimento. | Reprecificação, liquidação, roll, evento macro, mudança de feed. | Contexto de parada, resultado de preço, reação contrária e testes posteriores. |
| AR | Qualquer reação contrária após movimento extremo. | Pullback normal, ajuste de volatilidade ou resposta transitória. | Evento antecedente identificável e reação separada em sequência. |
| ST/Test | Qualquer reteste de uma zona. | Reteste genérico, oscilação em chop, teste sem consequência. | Referência antecedente explícita e comparação de resposta/volume/spread. |
| SOS | Uma barra de alta ampla. | Short covering, notícia, breakout falho ou movimento sem aceitação. | Progresso, contexto, volume relativo e capacidade de sustentar/continuar. |
| SOW | Uma barra de baixa ampla. | Liquidação pontual, notícia ou rompimento não aceito. | Progresso descendente e resposta posterior; avaliar retomada do suporte. |
| LPS | Qualquer pullback após alta. | Correção normal, range, distribuição ou retração sem SOS prévio. | SOS/força antecedente, localização e recuo com menor eficácia da oferta. |
| LPSY | Qualquer lower high. | Pullback normal, range ou reteste ainda sem fraqueza confirmada. | SOW/teste antecedente e rali posterior fraco em região relevante. |
| BU/BUEC | Renomear a mesma retração já classificada como LPS. | Mesmo evento subjacente, descrito por duas funções próximas. | Identificar se é novo evento ou mesma observação; deduplicar. |
| Acumulação/Distribuição | Qualquer lateralização após tendência. | TR neutro, pausa, redistribuição/reacumulação ou indeterminado. | Antecedente, testes, progressão, localização e confirmação; não usar forma isolada. |
| Reacumulação/Redistribuição | Inferência baseada apenas na tendência maior. | Distribuição/acumulação, transição ou range sem classificação. | Contexto maior preservado e evidência sequencial de resposta compatível. |

## 7. Força das evidências por tipo de afirmação

| Afirmação | Estado de suporte | Limite crítico |
|---|---|---|
| TR como interrupção/pausa da tendência e equilíbrio relativo | `CONVERGENCIA_METODOLOGICA` | Definição descritiva não demonstra direção futura nem causa institucional. |
| Spring e UTAD como eventos contextuais opcionais | `FATO_DE_FONTE` + `CONVERGENCIA_METODOLOGICA` em esquemas Wyckoff Analytics | Fontes educacionais não quantificam frequência nem desempenho nos futuros do projeto. |
| Spring/UTAD como requisitos obrigatórios em toda acumulação/distribuição | `DIVERGENCIA_DE_FONTE`; não adotado | Materiais didáticos divergem; a versão prescritiva não deve sobrescrever esquemas que exibem casos sem o evento. |
| SC/BC, SOS/SOW, LPS/LPSY | `CONVERGENCIA_METODOLOGICA` com variação de formulação | Não há limiar quantitativo universal e nem prova empírica específica para os seis contratos. |
| Esforço versus resultado como leitura de preço-volume | `FATO_DE_FONTE` metodológico | Múltiplas causas podem gerar divergência; precisa ser normalizado por contrato/sessão/feed. |
| Composite Operator como ator observável e identificável | `NÃO SUSTENTADO` pelos dados públicos utilizados | Tratar somente como heurística; não inferir manipulação, identidade ou intenção. |
| Padrões Wyckoff geram edge nos seis futuros | `NÃO TESTADO` | Nenhum replay, backtest, OOS, estatística, custos ou validação intermercado foi executado. |
| Regras de análise técnica podem conter informação incremental | `EVIDÊNCIA GERAL MISTA / NÃO ESPECÍFICA` | Estudos gerais usam outros padrões, mercados, períodos e hipóteses; não validam Wyckoff nem estes contratos. |

### 7.1 Evidência geral sobre análise técnica — alcance e não alcance

- Park e Irwin (2007) revisam 95 estudos modernos: 56 relatam resultados positivos, 20 negativos e 19 mistos. Os autores destacam data snooping, seleção ex post de regras e problemas de risco/custos de transação. Essa revisão não testa os eventos Wyckoff deste projeto.
- Lo, Mamaysky e Wang (2000) propõem reconhecimento algorítmico de padrões e encontram informação incremental para alguns padrões em ações norte-americanas (1962–1996). O estudo é relevante para a necessidade de operacionalização objetiva; não comprova Spring, UTAD ou Wyckoff nos seis futuros.
- Sullivan, Timmermann e White (1999) aplicam bootstrap/Reality Check ao universo de regras técnicas, tratando data-snooping. Seu foco é regras técnicas genéricas e DJIA, não um teste Wyckoff nos contratos CME/ICE/COMEX listados aqui.
- Bajgrowicz e Scaillet (2012) reavaliam regras técnicas no Dow Jones, com controle de falsas descobertas e persistência; encontram que a escolha ex ante das melhores regras não se sustenta e que baixos custos de transação eliminam o desempenho observado em seu exercício. O resultado é um alerta metodológico, não prova de que toda regra técnica ou Wyckoff fracasse.

**Conclusão de alcance:** a literatura geral justifica desenho experimental rigoroso e controle de seleção, mas não permite declarar a eficácia ou ineficácia específica de Wyckoff nos seis mercados futuros.

## 8. Dependência entre fontes e risco de confirmação circular

1. O tutorial StockCharts/ChartSchool declara que parte importante de seu conteúdo Wyckoff foi escrita pela Wyckoff Analytics e reproduzida com permissão. Os dois não devem contar como confirmações independentes para trechos compartilhados.
2. Materiais Wyckoff Analytics distintos podem pertencer à mesma linhagem didática. Um post, tutorial e PDF da mesma organização podem ser úteis para detalhar conceitos, mas não equivalem a três estudos independentes.
3. O curso original de Wyckoff consultado em espelho de terceiro tem proveniência metodológica relevante, mas a edição/transcrição específica não foi autenticada como edição crítica por uma fonte editorial independente. A limitação deve acompanhar qualquer citação textual.
4. FTMO Academy representa uma formulação educacional separada e mais prescritiva em determinados pontos; sua diferença de definição deve ser registrada, mas o caráter didático não a converte em evidência empírica.
5. Estudos acadêmicos de análise técnica utilizam padrões e mercados distintos. Não são replicações independentes de um teste Wyckoff em futuros.

## 9. Consequências para o protocolo de pesquisa dos futuros

Antes de qualquer estudo empírico posterior, cada observação deverá manter:

- contrato exato, bolsa/venue, símbolo e vencimento; cheio ou micro;
- sessão, timezone, calendário, settlement, notícia/evento e status de roll;
- feed, tipo de dado, granularidade, atraso, lacuna e agregação;
- observação bruta antes do rótulo Wyckoff;
- limite de TR/suporte/resistência definido com timestamp anterior ao evento;
- estado do rótulo naquele momento (`CANDIDATO`, `EM_FORMACAO`, `CONFIRMADO`, `NAO_CONFIRMADO`, `INVALIDADO`, `INDETERMINADO`);
- critério de confirmação/invalidação conhecido no instante, separado da resposta posterior;
- hipótese alternativa plausível e a evidência necessária para discriminá-la;
- `underlying_observation_id` para deduplicar OHLC, volume, delta/CVD, footprint, perfil e sinais em escalas correlacionadas.

Não fixar limiares universais entre BTC, NQ, MNQ, ES, MES, GC, MGC, Brent B, SI e SIL. Qualquer limiar futuro deve ser específico de contrato, sessão, vencimento e feed, pré-registrado e validado sem look-ahead.

## 10. Encaminhamento definido na PH-02.8 para PH-02.9 (registro histórico da v1.0)

A próxima etapa não deve reescrever a teoria. Deve tentar quebrar a classificação com exemplos e controles objetivos:

1. Spring candidato sem recuperação sustentada; rompimento verdadeiro que retorna apenas depois; suporte escolhido retrospectivamente.
2. UT/UTAD candidato que continua em breakout; UT em topo inferior; ausência de TR válido.
3. SC/BC aparente em notícia, settlement ou roll, sem sequência de parada.
4. SOS/SOW com volume alto, mas sem aceitação ou follow-through.
5. LPS/LPSY que não satisfazem antecedente e falham em região chave.
6. Acumulação/distribuição versus reacumulação/redistribuição com antecedente ocultado ou ambíguo.
7. Casos de range genérico, lateralização, chop e sequência incompleta que devem permanecer `INDETERMINADO`.
8. Classificação multi-timeframe com vela ainda não encerrada; reconstrução point-in-time e look-ahead visual.
9. Mudança de vencimento, série contínua back-adjusted, settlement e alteração de feed como falsos eventos.
10. Concordância interanalista, repetibilidade de limites e taxa de reclassificação quando disponível; conservar todos os neutros/negativos.

`T-SCH-008` e `T-SCH-009` permanecem `NOT RUN` até PH-02.9. A presente entrega não os promove.

## 11. Hipóteses falsificáveis — ainda não testadas

| ID | Hipótese | Possível refutação | Estado |
|---|---|---|---|
| H-WYK-CRIT-01 | Exigir TR/limites anteriores e resposta pós-evento reduz classificações Spring/UTAD baseadas em pavio isolado. | Concordância e falsos positivos não melhoram ou a regra exige hindsight. | `NAO_TESTADA` |
| H-WYK-CRIT-02 | Separar Test genérico de ST reduz o número de eventos classificados sem antecedente identificável. | A distinção não melhora repetibilidade entre analistas. | `NAO_TESTADA` |
| H-WYK-CRIT-03 | Classificações timestamped diminuem reclassificações retrospectivas quando comparadas a leitura apenas após o desfecho. | Não há melhora de estabilidade/concordância ou o timestamp não pode ser reproduzido. | `NAO_TESTADA` |
| H-WYK-CRIT-04 | Deduplicar SOS/LPS/BU e SOW/LPSY por observação subjacente reduz double-counting sem eliminar informação temporal genuinamente nova. | Eventos distintos ficam colapsados ou o esquema não melhora rastreabilidade. | `NAO_TESTADA` |
| H-WYK-CRIT-05 | A divergência sobre obrigatoriedade de Spring/UTAD gera rótulos diferentes entre materiais didáticos se não houver regra de fonte/operacionalização explícita. | Analistas que usam fontes diferentes ainda chegam a classificações idênticas sem harmonização. | `NAO_TESTADA` |

## 12. Fontes metodológicas e de crítica consultadas

**SRC-WYK-CRIT-001 — Wyckoff Analytics, “Wyckoff Method: Real Rules of the Game”.**
- URL: https://www.wyckoffanalytics.com/wyckoff-method/
- Uso: definição de TR, Test, SOS, LPS, BU e distinção entre Spring e falsos rompimentos; mostra que Spring/shakeout não é requisito estrutural universal, com esquema de acumulação sem Spring.
- Tipo: fonte metodológica/educacional especializada; não é teste estatístico de performance.

**SRC-WYK-CRIT-002 — Wyckoff Analytics, PDF “Wyckoff Method”, seções de Distribution Events/Phases (2022).**
- URL: https://www.wyckoffanalytics.com/wp-content/uploads/2022/06/Wyckoff-Method-Wyckoff-Analytics-English-V2.pdf
- Uso: definição e optionalidade de UTAD, com esquema de distribuição sem UTAD.
- Tipo: fonte metodológica/educacional; mesma linhagem de SRC-WYK-CRIT-001, não contar como evidência independente.

**SRC-WYK-CRIT-003 — Wyckoff Analytics, “Wyckoff Reaccumulation vs Distribution: How to Tell Which One You’re In” (2026-09-28, conforme página consultada).**
- URL: https://www.wyckoffanalytics.com/wyckoff-reaccumulation-vs-distribution-how-to-tell-which-one-youre-in/
- Uso: ambiguidade entre reacumulação e distribuição, optionalidade de Spring/UTAD e importância da resposta posterior.
- Tipo: material educacional recente; não apresenta limiares validados nem teste de edge. Dependente da mesma instituição.

**SRC-WYK-CRIT-004 — StockCharts ChartSchool, “The Wyckoff Method: A Tutorial”.**
- URL: https://chartschool.stockcharts.com/table-of-contents/market-analysis/wyckoff-analysis-articles/the-wyckoff-method-a-tutorial
- Uso: definição de UT, SOW, LPSY, UTAD e Composite Man; a página informa que parte do conteúdo foi escrita pela Wyckoff Analytics e reproduzida com permissão.
- Tipo: tutorial; para passagens compartilhadas não conta como fonte independente de SRC-WYK-CRIT-001/002.

**SRC-WYK-CRIT-005 — FTMO Academy, “Wyckoff Method: How to Read the Market Cycle”.**
- URL: https://academy.ftmo.com/en/courses/technical-analysis-of-financial-markets/chart-patterns-trading/wyckoff-method
- Uso: registrar divergência didática: descreve Spring/minor test como requisito de confirmação de acumulação, linguagem mais prescritiva que os esquemas Wyckoff Analytics que mostram acumulação sem Spring.
- Tipo: fonte educacional secundária; não é estudo empírico nem validação de futuro específico.

**SRC-EMP-CRIT-001 — Park, C.-H. e Irwin, S. H. (2007), “What Do We Know About the Profitability of Technical Analysis?”, Journal of Economic Surveys, 21(4), 786–826.**
- DOI: https://doi.org/10.1111/j.1467-6419.2007.00519.x
- Uso: revisão de 95 estudos modernos e problemas de data snooping, seleção ex post, risco e custos. O resumo relata 56 positivos, 20 negativos e 19 mistos.
- Limite: não pesquisa especificamente Wyckoff nem estes seis futuros.

**SRC-EMP-CRIT-002 — Lo, A. W., Mamaysky, H. e Wang, J. (2000), “Foundations of Technical Analysis: Computational Algorithms, Statistical Inference, and Empirical Implementation”, Journal of Finance, 55(4), 1705–1765 / NBER Working Paper 7613.**
- URL: https://www.nber.org/papers/w7613
- Uso: subjetividade visual e proposta de reconhecimento algorítmico; alguns padrões técnicos em ações norte-americanas mostraram informação incremental no período estudado.
- Limite: não estuda eventos Wyckoff nem futuros do projeto.

**SRC-EMP-CRIT-003 — Sullivan, R., Timmermann, A. e White, H. (1999), “Data-Snooping, Technical Trading Rule Performance, and the Bootstrap”, Journal of Finance, 54(5), 1647–1691.**
- URL: https://doi.org/10.1111/0022-1082.00163
- Uso: controle de data-snooping via bootstrap/Reality Check ao avaliar universo de regras técnicas.
- Limite: regras técnicas genéricas e amostra estudada pelos autores; não é teste de Wyckoff neste conjunto de futuros.

**SRC-EMP-CRIT-004 — Bajgrowicz, P. e Scaillet, O. (2012), “Technical Trading Revisited: False Discoveries, Persistence Tests, and Transaction Costs”, Journal of Financial Economics, 106(3), 473–491.**
- DOI: https://doi.org/10.1016/j.jfineco.2012.06.001
- Uso: falso descobrimento, persistência e custo de transação em regras técnicas sobre o Dow Jones.
- Limite: não nega toda análise técnica e não testa Wyckoff ou os contratos CME/ICE/COMEX do projeto.

## 13. Status e testes da PH-02.8 — snapshot histórico da versão 1.0

**Nota de versão:** os estados `T-SCH-008/009 = NOT RUN` e `T-SCH-010 = NOT RUN / PARCIAL` nesta seção representam a situação ao concluir a PH-02.8 na versão 1.0. A execução posterior da PH-02.9 e os estados atuais estão registrados nas seções 16–20 da versão 1.1.

- `DOC-WYCKOFF-07`: v1.0 `APPROVED_BY_USER` em 2026-12-25; PH-02.8 — crítica das definições e força da evidência.
- `T-SCH-011`: `PASS DOCUMENTAL` — divergências de fonte, taxonomia epistemológica, limites de evidência, optionalidade Spring/UTAD, risco de hindsight e separação entre interpretação e resultado empírico estão documentados.
- `T-EPI-004`: `PASS DOCUMENTAL` nesta etapa — inferências e hipóteses não foram promovidas a definição original ou resultado testado.
- `T-SCH-008`: `NOT RUN`; revisão adversarial específica PH-02.9 pendente.
- `T-SCH-009`: `NOT RUN`; checklist de saída global será concluído em PH-02.9.
- `T-SCH-010`: `NOT RUN / PARCIAL`; a revisão identifica riscos e regras de classificação, mas não encerra a verificação global de lateralizações/espera/bloqueio sem PH-02.9.
- `T-SCH-007` e `T-MKT-001–006`: `PASS DOCUMENTAL` na PH-02.7, com a limitação de T-MKT-003 registrada em DOC-WYCKOFF-06.
- Backtest, replay, tick/depth study, OOS, validação estatística e edge: `NOT RUN`.

**Conclusão:** o documento torna explícitas as definições que podem ser usadas, as divergências que permanecem e as hipóteses que exigiriam teste. Não converte padrões Wyckoff em regras de execução e não alega vantagem em qualquer futuro.


## 14. Registro de homologação da versão anterior

Em 2026-12-25, o usuário declarou: **“Aprovo. Avançar”.** A decisão homologa exclusivamente `DOC-WYCKOFF-07` v1.0 (PH-02.8) e autoriza iniciar a PH-02.9. A aprovação de v1.0 é preservada como histórico; não se estende automaticamente ao conteúdo novo desta versão 1.1.

A versão 1.1 mantém as conclusões e fontes da PH-02.8 e acrescenta a revisão adversarial descrita abaixo. Seu estado atual é `READY_FOR_REVIEW`, aguardando leitura/homologação específica da versão 1.1 e do Gate PH-02.

## 15. Método da revisão adversarial PH-02.9

### 15.1 Natureza da evidência

Esta revisão executa **testes adversariais lógico-documentais**, por construção de contraexemplos e análise de condições de classificação. Os casos abaixo são cenários sintéticos de refutação, não eventos históricos observados em gráficos, não amostra real de trades e não dados extraídos dos seis futuros. Nenhum resultado de mercado é inferido deles.

A revisão usa três níveis:

1. **Ataque à pré-condição:** retirar ou alterar uma condição necessária do rótulo candidato (por exemplo, não existir TR previamente delimitado para Spring/UTAD).
2. **Ataque à sequência/confirmador:** manter a observação inicial, mas introduzir uma resposta posterior incompatível com a hipótese (por exemplo, aceitação e progressão além da borda rompida).
3. **Ataque à proveniência/temporalidade:** manter a aparência visual e alterar a fonte, vencimento, sessão, timestamp, regra de agregação ou estado de confirmação do dado.

### 15.2 Estados de resposta

- `MANTER_CANDIDATO`: há um evento inicial compatível, mas faltam confirmação ou resolução.
- `NAO_CLASSIFICAR`: pré-condição essencial ou dado confiável ausente.
- `INVALIDAR`: a condição de invalidação previamente definida ocorreu.
- `RECLASSIFICAR`: a observação permanece válida, mas outra categoria descreve melhor o caso (por exemplo, breakout, pullback, range genérico ou transição).
- `INDETERMINADO`: duas ou mais explicações continuam plausíveis com os dados disponíveis.
- `BLOQUEAR_MICRO` / `AGUARDAR_*`: o contexto não autoriza promover a análise para classificação micro conclusiva.

Nenhum estado constitui estado de ordem, instrução de execução ou sinal operacional.

### 15.3 Regra temporal adversarial

Cada caso deve separar `t_observacao`, `t_classificacao`, `t_confirmacao` e `t_invalidacao`. A fronteira do TR, o suporte/resistência e os critérios de aceitação precisam estar registrados antes do evento avaliado. Se a classificação depender de uma barra HTF ainda aberta, de dados futuros ou de revisão retrospectiva de limites, não pode ser promovida a `CONFIRMADO` no timestamp anterior ao fechamento/recebimento dos dados.

## 16. Matriz de contraexemplos e falsos positivos

| ID | Ataque adversarial / cenário sintético | Classificação intuitiva a refutar | Resposta disciplinada / condição de aprovação |
|---|---|---|---|
| ADV-01 | Há apenas pavio abaixo da mínima local; não existia suporte/TR previamente delimitado e o preço não fecha novamente dentro da faixa. | Spring | `NAO_CLASSIFICAR`; é excursão intrabar/falso rompimento candidato ou rompimento ainda não resolvido, não Spring confirmado. |
| ADV-02 | O preço penetra suporte previamente definido e fecha de volta no TR, mas não há teste/resposta subsequente e o preço volta a pressionar a mínima. | Spring confirmado | `MANTER_CANDIDATO` ou `INDETERMINADO`; não converter retorno inicial em confirmação. Se houver aceitação abaixo do suporte, `INVALIDAR`. |
| ADV-03 | O analista desenha os limites do TR depois de observar a penetração, escolhendo uma faixa que transforma retrospectivamente o pavio em Spring. | Spring com suporte válido | `NAO_CLASSIFICAR`; falha de pré-registro/look-ahead. Exigir bordas e método de delimitação com timestamp anterior. |
| ADV-04 | O preço ultrapassa resistência, fecha fora e continua aceitando/progredindo acima dela em barras posteriores. | UT/UTAD | `RECLASSIFICAR` como breakout/aceitação; não classificar UT/UTAD enquanto a falha de sustentação não existir. |
| ADV-05 | Há falha acima de resistência dentro de um TR, mas não há hipótese de distribuição nem posição tardia da estrutura. | UTAD | No máximo `UT_CANDIDATO`/falso rompimento descritivo; UTAD não é rótulo automático. Exigir contexto tardio de distribuição. |
| ADV-06 | Um pico de volume e spread ocorre em notícia macro, abertura de sessão, settlement, expiração ou rolagem; o preço continua na direção anterior sem sequência de parada. | SC/BC | `NAO_CLASSIFICAR` como clímax; marcar o contexto de evento/horário e aguardar reação/teste. Volume extremo isolado não prova SC/BC. |
| ADV-07 | Surge uma reação contrária grande após extremo, mas ela é apenas um pullback e a tendência anterior retoma o progresso. | AR e reversão | Pode haver reação observável; não concluir reversão. Classificar como correção/pausa se a tendência anterior retomar aceitação. |
| ADV-08 | Um retorno a suporte é chamado ST sem evento antecedente ou região de referência identificável. | Secondary Test | `RECLASSIFICAR` como reteste genérico; usar `ST` somente com referência antecedente compatível e função de teste definida. |
| ADV-09 | Uma barra longa de alta/baixa aparece, mas não há aceitação, continuidade ou resposta posterior e o preço retorna ao range. | SOS/SOW confirmado | `MANTER_CANDIDATO` ou `NAO_CLASSIFICAR`; exigir progresso e resposta/follow-through, não apenas amplitude da barra. |
| ADV-10 | Um pullback é chamado LPS sem SOS/força antecedente ou sem referência da resistência/zona superada; ou um rali é LPSY sem SOW/teste antecedente. | LPS/LPSY | `NAO_CLASSIFICAR` como LPS/LPSY; classificar apenas a retração/rali observável ou manter `INDETERMINADO`. |
| ADV-11 | A mesma retração pós-SOS recebe dois rótulos, LPS e BU/BUEC, e cada rótulo é contado como confirmação independente. | Duas confirmações | Um `underlying_observation_id`; reconhecer funções/nomenclaturas sobrepostas, sem duplicar evidência. Só criar novo evento se houver novo timestamp e nova observação. |
| ADV-12 | Uma lateralização é chamada reacumulação/distribuição, mas o antecedente direcional maior está oculto, cortado ou ambíguo. | Reacumulação/redistribuição | `TR_OBSERVAVEL` ou `INDETERMINADO`; não escolher a hipótese de continuação sem contexto precedente demonstrável. |
| ADV-13 | A sequência A–E é encaixada após o desfecho, preenchendo fases que não eram identificáveis no momento. | Fases A–E completas | Manter fases não definidas/indeterminadas; exigir registro timestamped e admitir que esquemas são modelos, não roteiro obrigatório. |
| ADV-14 | Uma vela HTF ainda está aberta; a classificação usa seu high/low/close final como se já fosse conhecido durante as velas LTF anteriores. | Confirmação macro antecipada | `LOOKAHEAD_FAIL`; somente valores HTF confirmados no momento podem sustentar a classificação. Registrar horário de fechamento da vela HTF. |
| ADV-15 | Um único candle OHLC contém cruzamento da borda, retorno e nova excursão, mas não há dados intrabar para determinar a ordem dos eventos. | Spring + Test em sequência | `INDETERMINADO`; OHLC não resolve a sequência intrabar. Exigir trades/tick ou barras menores com timestamp, ou não separar os eventos. |
| ADV-16 | Uma série contínua troca do contrato próximo para o seguinte; a diferença entre vencimentos produz salto ou ajuste de níveis na série concatenada. | Gap, Spring, UTAD ou SOW | `ROLL_TRANSITION`; reconstruir cada contrato em separado e documentar método de série contínua/ajuste. Não tratar valor sintético da junção como preço negociado. |
| ADV-17 | O volume sai do contrato que expira e aumenta no próximo vencimento; a soma ou migração é interpretada como clímax/absorção no mesmo contrato. | SC/BC por volume | Comparar cada vencimento separadamente e identificar o spread/roll. Migração de volume não é, por si, evento de oferta/demanda dentro de um único livro. |
| ADV-18 | O gráfico usa apenas settlement diário/contínuo para concluir a ordem intradiária de Spring, Test e SOS, sem registros intraday. | Sequência micro confirmada | `NAO_CLASSIFICAR` a sequência micro; settlement diário sustenta observação diária, não reconstrução de caminho intraday. |
| ADV-19 | Em ICE Brent B, a atividade se concentra na janela de settlement ou perto do último dia de negociação, e o pico é interpretado sem contexto de expiry/settlement. | Clímax Wyckoff | Marcar contexto de settlement/expiry, verificar contrato mês/ano e curva; manter `INDETERMINADO` até haver comportamento além da concentração temporal. |
| ADV-20 | GC/MGC ou SI/SIL aproxima-se de período de notice/delivery e ocorre mudança de participação/volume, que é interpretada como acumulação/distribuição sem controle de calendário. | Clímax ou mudança de fase | Exigir mês exato, calendário de notices/entrega e contrato efetivo; comparar histórico do mesmo contrato/sessão e classificar transição de calendário quando aplicável. |
| ADV-21 | NQ/MNQ ou ES/MES exibe forte alteração de atividade na abertura da sessão principal, após overnight distinto, sem normalização pela mesma janela. | SOS/SOW ou clímax | Comparar janelas equivalentes e identificar sessão; não aplicar limiar diário bruto ao período de abertura. |
| ADV-22 | Volume de NQ é somado ao MNQ, ou ES ao MES, como se fossem uma única fita e um único livro; a diferença de escala é tratada como confluência. | Esforço agregado/confirmado | Manter séries e livros separados; qualquer agregação exige transformação explícita, preservação da proveniência e teste. Não assumir identidade de participantes ou microestrutura. |
| ADV-23 | Delta/CVD, footprint, volume profile, candle OHLCV e MBO/MBP derivam dos mesmos trades ou da mesma sequência de atualizações, mas são contados como múltiplas confirmações independentes. | Confluência reforçada | Deduplicar a observação subjacente; tratar as visualizações como atributos/transformações dependentes. MBO/MBP devem manter a proveniência e o tipo de feed. |
| ADV-24 | Há atraso, lacuna, relógio desalinhado, feed sintético ou volume ausente; o sistema preenche ausência como volume zero e classifica esforço/resultado. | Ausência de oferta/demanda | `INDETERMINADO`; não substituir dado ausente por zero e não comparar timestamps não sincronizados. |
| ADV-25 | O analista seleciona apenas charts com Spring/UTAD “perfeitos” e descarta exemplos falhos/neutros, sem universo de casos elegíveis. | Evidência de eficácia | Não inferir performance, frequência ou edge; exigir amostra consecutiva/pré-definida, denominator, todos os casos e regras pré-registradas. |
| ADV-26 | O mesmo limiar visual de volume, spread, amplitude ou duração é transferido de BTC para NQ, GC, ES, Brent e SI, ou de contrato cheio para micro. | Regra universal de esforço/resultado | `NAO_TRANSFERIR`; normalizar e validar por produto, vencimento, sessão e feed. Nenhum limiar universal foi validado. |
| ADV-27 | Preço está no centro de range, em chop, compressão sem resolução, bounce isolado ou rompimento sem aceitação; mesmo assim procura-se evento micro. | Sinal micro obrigatório | `AGUARDAR_MACRO`, `AGUARDAR_LOCALIZACAO`, `AGUARDAR_RESOLUCAO`, `BLOQUEAR_MICRO` ou `SEM_LEITURA_OPERACIONAL`, conforme o dado disponível. |
| ADV-28 | A leitura só se torna clara depois que o movimento contrário já percorreu distância material, mas o analista retroage o timestamp da confirmação. | Confirmação antecipada | Preservar o instante real em que a condição ficou observável; não recuar timestamp. Classificação anterior permanece candidata/indeterminada. |
| ADV-29 | Um evento inicial de reversão é seguido por retomada da tendência maior, mas a hipótese original não é rebaixada. | Reversão persistente | Aplicar critérios de invalidação/reclassificação previamente definidos; a resposta posterior pode negar a tese sem apagar a observação inicial. |
| ADV-30 | Os exemplos de falha são apagados ou rotulados como “casos atípicos” depois de conhecidos os resultados. | Robustez da metodologia | Preservar casos negativos, neutros e indeterminados; nenhuma exclusão sem critério pré-registrado e auditável. |

**Resultado da matriz:** 30 cenários lógicos construídos para tentar refutar classificações frequentes. São contraexemplos de definição e de desenho de pesquisa, não observações empíricas dos contratos BTC/MBT, NQ/MNQ, GC/MGC, ES/MES, ICE Brent B ou SI/SIL.

## 17. Ataques específicos à estrutura dos seis futuros

| Família/contratos | Ataque específico | Controle obrigatório | Evidência externa / limite |
|---|---|---|---|
| Bitcoin CME BTC/MBT | Misturar contratos CME datados com perpétuos de exchange, ou ignorar o contrato/vencimento e os intervalos de manutenção. | Identificar venue, contrato, vencimento, sessão, maintenance e feed; manter perpétuos em subclasse própria. | BRR e demais referências de settlement não são volume do futuro CME; nenhuma amostra de book foi coletada nesta etapa. |
| NASDAQ-100 NQ/MNQ | Tratar NDX como se tivesse um livro/volume próprio; somar NQ e MNQ; confundir overnight com abertura da sessão principal ou com settlement. | Observar contrato e livro individual, classificar sessão/timezone, comparar janelas equivalentes e respeitar o ciclo de vencimento. | O volume oficial é por contrato; NQ/MNQ não são uma fita única apenas por referenciar o mesmo índice. |
| S&P 500 ES/MES | Somar volumes ES/MES ou usar o índice SPX como substituto de preço/volume do futuro; interpretar abertura/settlement como sinal sem contexto. | Manter contrato e sessão separados; distinguir settlement diário, final settlement e preço efetivamente negociado. | A série de futuros e o índice de referência têm construções temporais e fontes diferentes. |
| Ouro GC/MGC | Ignorar entregabilidade, notice/delivery calendar e diferenças de escala entre contrato cheio e micro. | Registrar mês, last trade, first notice/position/delivery quando aplicável; não agregar books/volume sem metodologia. | GC e MGC têm tamanhos e ticks diferentes; proximidade de entrega é contexto de contrato, não leitura direcional automática. |
| Prata SI/SIL | Tratar SI e SIL como mesmo livro ou comparar volume bruto por contrato sem preservar unidade/tick/calendário. | Identificar vencimento, contrato cheio/micro e datas de notice/entrega; analisar a série de cada instrumento separadamente. | SI e SIL têm unidades, ticks e calendários listados distintos. |
| Brent ICE B | Ignorar vencimento próprio do Brent (último dia útil do segundo mês anterior ao mês de contrato) ou janela do settlement diário. | Registrar contrato/mês, expiry, horário Londres/DST, settlement window, curva e spread calendário. | A ICE especifica settlement diário por média ponderada em uma janela de dois minutos iniciada às 19:28 de Londres; isso é contexto contratual, não prova de clímax Wyckoff. |

### 17.1 Implicações das séries contínuas

Uma série contínua é uma **representação encadeada** de contratos, não um contrato negociado. A CME descreve visões `Active Contract` e `Front Contract`; a série contínua disponível na CME é settlement-based e troca o contrato ativo conforme critérios de liquidez/roll ou o front conforme regra definida. Essa representação pode ser apropriada para análises agregadas de longo prazo, mas não substitui o contrato real para identificar sequência intraday, livro, spread, volume por vencimento, teste de nível ou evento perto do roll. [ADV-SRC-01]

No roll, o volume pode migrar do vencimento que expira para o próximo. A CME descreve a observação do volume dos dois vencimentos como um dos métodos usados para decidir a rolagem. Portanto, mudança de volume entre contratos pode ser migração de participação, não aumento/diminuição de oferta/demanda no mesmo livro. [ADV-SRC-02, ADV-SRC-03]

## 18. Controles de temporalidade, look-ahead e intrabar

1. **HTF ainda aberta:** não usar o high/low/close final de uma vela macro antes do seu fechamento. A documentação técnica da TradingView descreve que valores de higher timeframe não confirmados podem variar em tempo real e que requisições mal configuradas podem antecipar valores históricos que não estavam disponíveis no momento. Esta fonte é citada como demonstração técnica do mecanismo em uma plataforma, não como afirmação de que o usuário utiliza TradingView. [ADV-SRC-05, ADV-SRC-06]
2. **OHLC não revela todo o caminho intrabar:** se uma única barra atravessa e retorna de uma borda, não assumir a ordem dos negócios/testes sem dados de granularidade suficiente. Se a ordem alterar a classificação, manter `INDETERMINADO`.
3. **Timestamp por camada:** macro/intermediário/micro devem usar o horário de disponibilidade do dado, não somente o horário de abertura da barra. Registrar timezone da bolsa, data de trade, DST, fechamento confirmado e atraso do feed.
4. **Confirmação não retroativa:** o evento candidato e o confirmador posterior são observações distintas. Não retroagir a confirmação para o início do evento.
5. **Dados históricos vs realtime:** guardar snapshots point-in-time quando disponíveis; se o histórico não preserva o que era conhecido em cada timestamp, declarar que a reprodução exata não é verificável.

## 19. Decisão adversarial e critérios de classificação

| Condição encontrada | Decisão documental |
|---|---|
| Pré-condição ausente (TR, borda, antecedente) | `NAO_CLASSIFICAR` o evento dependente. |
| Pré-condição existe, mas sequência/confirmador ainda não ocorreu | `CANDIDATO` / `EM_FORMACAO`; não confirmar. |
| Resposta posterior invalida condição necessária | `INVALIDADO` ou `RECLASSIFICAR`. |
| Evidência derivada da mesma observação é contada mais de uma vez | Unificar por `underlying_observation_id`; sem votos adicionais. |
| Roll, settlement, expiry, feed ou sessão explicam plausivelmente a anomalia | `ROLL_TRANSITION`, `EVENT_CONTEXT` ou `INDETERMINADO` até reconstrução por contrato. |
| Vela HTF não encerrada ou caminho intrabar ambíguo | `LOOKAHEAD_FAIL` ou `INDETERMINADO`. |
| Centro de range/chop/compressão sem resolução/bounce isolado | Estado de espera macro e bloqueio micro apropriado. |
| Falta de dados/denominador/critério ex ante | Não inferir frequência, qualidade preditiva ou edge. |

**Decisão:** a revisão adversarial não encontrou base para relaxar as pré-condições da taxonomia. Em vários casos, a resposta correta é rebaixar o rótulo, aguardar ou não classificar. A coerência visual não sobrevive quando se retiram o antecedente, a sequência ou a informação futura.

## 20. Testes, limitações e estado da PH-02.9

| Teste | Resultado | Limite |
|---|---|---|
| `T-SCH-008` — contraexemplos/ambiguidades | `PASS DOCUMENTAL` | 30 cenários de refutação cobrem pré-condições, sequência, sessões/expiry/roll, livro/feed, HTF/intrabar, double-counting e dados inconclusivos. Não foram executados em charts ou amostra real. |
| `T-SCH-009` — síntese e lacunas | `PASS DOCUMENTAL` | Lacunas, condições de não classificação, dependências de dados e próximo trabalho ficaram explícitos. |
| `T-SCH-010` — lateralizações/espera/bloqueio | `PASS DOCUMENTAL NO ESCOPO PH-02/WYCKOFF` | Range, bounce, equilíbrio/centro, coil/compressão, chop, breakout/reentrada e indeterminação são ligados a estados de espera/bloqueio. Não é aprovação da verificação equivalente das escolas SMC/ICT/PO3. |
| `T-SCH-011` — crítica de definições/evidências | `PASS DOCUMENTAL` | Mantido da PH-02.8 / v1.0. |
| `T-EPI-004` — fronteira epistemológica | `PASS DOCUMENTAL` | Cenários sintéticos não foram promovidos a observações ou resultados empíricos. |
| `T-SCH-007` / `T-MKT-001–006` | `PASS DOCUMENTAL` | Mantida a limitação de `T-MKT-003`: spread, depth, liquidez e slippage do feed/conta do usuário não foram medidos. |
| Replay / backtest / tick-depth / OOS / custo / estatística / edge | `NOT RUN` | Nenhum dado de mercado foi baixado nem testado nesta revisão. |

### 20.1 Lacunas que continuam abertas

- Amostras reais de cada um dos seis futuros, com contrato/vencimento e feed identificados.
- Série point-in-time com histórico de roll, settlement, notice/delivery e sessões.
- Dados tick/trades para resolver caminhos intrabar ambíguos e comparar classificações.
- Livro MBO/MBP, volume e open interest com proveniência e sincronização auditáveis.
- Concordância interanalista e taxa de reclassificação em amostra consecutiva, preservando neutros/negativos.
- Pré-registro, custos, validação temporal/OOS e controle de data-snooping na PH-11; sem isso, não estimar edge.

### 20.2 Resultado da revisão

A PH-02.9 está documentalmente executada e `READY_FOR_REVIEW`. `DOC-WYCKOFF-07` v1.1 reúne a crítica de fontes da PH-02.8 e 30 ataques adversariais construídos. **PH-02/Wyckoff fica `READY_FOR_REVIEW` para revisão final do usuário**, não `APPROVED_BY_USER`. PH-03 não está liberada até homologação do Gate PH-02.

## 21. Fontes adicionais consultadas para PH-02.9

**ADV-SRC-01 — CME Group, “CME Group Continuous Price Series”.**
- https://www.cmegroup.com/market-data/cme-group-continuous-price-series.html
- Uso: distinção entre Active Contract e Front Contract; série contínua baseada em settlement e regras próprias de troca/mapeamento de volume e open interest.
- Limite: página de produto da série contínua; não afirma que a série represente negócios intraday em um único contrato.

**ADV-SRC-02 — CME Group, “Understanding Futures Expiration & Contract Roll”.**
- https://www.cmegroup.com/education/courses/introduction-to-futures/understanding-futures-expiration-contract-roll
- Uso: vencimento varia por contrato; volume dos vencimentos corrente e seguinte é observado para determinar a rolagem; offset/roll e settlement são eventos contratuais distintos.

**ADV-SRC-03 — CME Group, “What is Volume?”.**
- https://www.cmegroup.com/education/courses/introduction-to-futures/what-is-volume
- Uso: volume é contabilizado por contratos negociados; a migração de volume do contrato que expira para o próximo é um sinal utilizado para decidir o roll.

**ADV-SRC-04 — ICE Futures Europe, “Brent Crude Futures — Contract Specifications”.**
- https://www.ice.com/products/219
- Uso: tamanho do contrato, expiry no último dia útil do segundo mês anterior ao mês do contrato, settlement por média ponderada em uma janela de dois minutos iniciada às 19:28 de Londres e opção EFP/cash settlement.

**ADV-SRC-05 — TradingView Support, “Script or strategy gives different results after refreshing the page (repainting)”.**
- https://www.tradingview.com/support/solutions/43000478429-script-or-strategy-gives-different-results-after-refreshing-the-page-repainting/
- Uso: diferença entre OHLC histórico e valores intrabar em tempo real; exemplos de informação futura não disponível em tempo real.
- Limite: documentação de uma plataforma; citada para explicar o mecanismo, sem afirmar que o usuário a utiliza.

**ADV-SRC-06 — TradingView Pine Script v6, “Other timeframes and data”.**
- https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/
- Uso: valores HTF não confirmados podem mudar; requisições de HTF podem introduzir lookahead se os valores finais forem antecipados; método documentado para usar a última barra HTF confirmada.
- Limite: documentação específica de Pine Script, não estudo de performance.

**ADV-SRC-07 — Park, C.-H. e Irwin, S. H., “A reality check on technical trading rule profits in the U.S. futures markets”, Journal of Futures Markets 30(7), 633–659 (2010; first published 2009).**
- https://doi.org/10.1002/fut.20435
- Uso: análise de regras técnicas em 17 mercados futuros dos EUA, 1985–2004, com White Bootstrap Reality Check e Hansen SPA; resumo reporta significância econômica apenas em 2 dos 17 mercados após correção por data-snooping.
- Limite: regras técnicas genéricas, período e mercados do estudo; não testa Wyckoff nem os seis contratos desta pesquisa.

**ADV-SRC-08 — Bajgrowicz, P. e Scaillet, O. (2012), “Technical Trading Revisited: False Discoveries, Persistence Tests, and Transaction Costs”, Journal of Financial Economics 106(3), 473–491.**
- https://doi.org/10.1016/j.jfineco.2012.06.001
- Uso: riscos de false discoveries, persistência e custos em regras técnicas sobre o Dow Jones.
- Limite: evidência geral, não valida nem refuta Wyckoff nos futuros do projeto.

**ADV-SRC-09 — CME Group, Gold Futures Contract Specs.**
- https://www.cmegroup.com/markets/metals/precious/gold/specs
- Uso: GC, unidade, contrato entregável, sessão e término de negociação.

**ADV-SRC-10 — CME Group, Silver Futures Contract Specs.**
- https://www.cmegroup.com/markets/metals/precious/silver/specs
- Uso: SI, unidade, tick, sessão, vencimentos e método de liquidação entregável.

**ADV-SRC-11 — CME Group, Micro Silver Futures Contract Specs.**
- https://www.cmegroup.com/markets/metals/precious/1000-oz-silver/specs
- Uso: SIL, unidade, tick e calendário de contratos do produto micro.

**ADV-SRC-12 — CME Group, Micro E-mini Nasdaq-100 Futures Contract Specs.**
- https://www.cmegroup.com/markets/equities/nasdaq/micro-e-mini-nasdaq-100/specs
- Uso: MNQ, multiplicador, sessão, manutenção e settlement financeiro.

As fontes oficiais foram utilizadas para identificar os pontos em que a interpretação visual pode ser contaminada por contrato, calendário, roll ou tipo de dado. Não foram usados dados de mercado ou exemplos de gráficos reais nesta PH-02.9.