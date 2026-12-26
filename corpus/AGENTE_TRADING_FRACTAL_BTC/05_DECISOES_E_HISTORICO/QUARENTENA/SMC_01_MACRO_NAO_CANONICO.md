---
document_id: DOC-SMC-01
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03.2
version: 1.0
created_at: 2026-12-25T14:30:00-04:00
status: READY_FOR_REVIEW
epistemic_status: SOURCE_DEFINITIONS + SOURCE_VARIANTS + RESEARCH_OPERATIONALIZATION + HYPOTHESES_NOT_TESTED
owner: ChatGPT research
purpose: Documentar como a lente SMC pode classificar contexto macro, estrutura externa/interna, tendência, ranges/dealing ranges, liquidez contextual, localização e regimes laterais, com estados reproduzíveis de espera macro.
dependencies: [DOC-SMC-00_v1.0_APPROVED_BY_USER, DOC-COMMON-01_v3.0, DOC-COMMON-02_v3.0, DOC-COMMON-03_v3.0, DOC-COMMON-04_v3.0, DOC-GOV-001, DOC-GOV-002, DOC-GOV-003, DOC-GOV-004, DOC-GOV-005, DOC-GOV-006, DOC-GOV-007, DOC-GOV-008]
required_inputs: [DOC-SMC-00_v1.0, DOC-COMMON-01_v3.0, DOC-COMMON-02_v3.0, DOC-COMMON-03_v3.0, DOC-COMMON-04_v3.0, cited_external_sources]
not_consulted_by_design: [SOT/Bot repositories and internal files, GPT_CLOUD_CODE_RECOMMENDATION_HANDOFF_PROTOCOL_RHP.md, REGISTRO_OFICIAL_REPOSITORIOS_REFERENCIA.md, DOSSIE_INICIAL_CONCILIACAO_WYCKOFF_PO3_ICT_COM_SOT.md, PH-04_ict_artifacts, future_SMC_artifacts]
next_step: User review and explicit approval of DOC-SMC-01 v1.0; then PH-03.3 (SMC micro), subject to phase gate.
---

# DOC-SMC-01 — CONTEXTO MACRO, ESTRUTURA E ESPERA SMC

**Fase:** PH-03.2 — Macro SMC, incluindo espera macro (PH-03.2A)  
**Estado:** `READY_FOR_REVIEW`  
**Documento predecessor:** `DOC-SMC-00` v1.0 — `APPROVED_BY_USER` em 2026-12-25  
**Estado epistemológico:** definições atribuídas às fontes, variantes por fonte/implementação, operacionalização de pesquisa proposta e hipóteses ainda não testadas.  
**Universo operacional:** exclusivamente futuros listados — CME BTC/MBT, CME NQ/MNQ, COMEX GC/MGC, CME ES/MES, ICE Brent B e COMEX SI/SIL. XAU/XAG, NDX/SPX e BRR são referências, não instrumentos operacionais. Spot, ações/ETFs à vista, CFDs e OTC estão excluídos. Perpétuos cripto, se pesquisados futuramente, serão tratados em classe separada por venue e regras próprias.

> Este documento classifica contexto e localização. Não é setup executável, sinal de entrada, previsão direcional garantida, regra de risco, ordem, recomendação de trade ou evidência de edge. “Liquidez institucional”, “stop pool”, “algoritmo” e “smart money” não serão tratados como fatos observados apenas por inferência de OHLC.

---

## 1. Pergunta operacional e conclusão

**Pergunta:** como a lente SMC pode distinguir estrutura externa e interna, tendência, equilíbrio/range, localização relativa a uma faixa, pools de liquidez inferidos e condições de transição, sem confundir escalas, sem forçar um viés e sem antecipar a micro?

**Conclusão da pesquisa:** o vocabulário macro associado a SMC é útil como uma lente de hierarquia de swings, localização e liquidez inferida, mas não possui uma única especificação normativa. As fontes variam quanto à seleção de swings, ao que torna uma estrutura “externa”, à delimitação de dealing range e à confirmação de um rompimento. Algumas implementações expõem comprimentos de pivô, filtros, confirmação por wick/close e regras de aceitação como parâmetros separados. Portanto, a pesquisa não elegerá um indicador ou uma combinação de parâmetros como padrão universal.

A operacionalização proposta é: (1) fixar previamente o grau e a regra de confirmação dos swings; (2) identificar a estrutura externa e sua subestrutura interna; (3) classificar tendência, range, transição ou indeterminação; (4) ancorar qualquer dealing range por regra explícita; (5) localizar o preço sem transformar Premium/Discount em sinal direcional; (6) mapear separadamente pools de liquidez inferidos e estrutura; e (7) emitir um estado explícito de espera quando regime, localização ou resolução ainda não permitirem avaliação posterior.

A pesquisa mantém separados: **observação bruta** (máximas, mínimas, negócios e fechamentos), **rótulo SMC/ICT atribuído por uma fonte**, **regra operacional de pesquisa** e **resultado empírico**. PH-03.2 não testou resultados de mercado.

## 2. Escopo, dependências e fronteiras

### 2.1 Incluído

- Hierarquia de estrutura externa/interna e sua relação com swings confirmados.
- Classificação macro direcional, lateral, transicional ou indeterminada.
- Trading Range e dealing range, incluindo divergências de delimitação.
- Liquidez externa/interna, BSL/SSL, EQH/EQL e níveis de referência como inferências contextuais.
- Premium, Discount e Equilibrium como localização relativa a uma faixa já definida.
- Taxonomia operacional de pausas/lateralizações exigida pelo projeto.
- Estados de espera macro e condições observáveis para reavaliação.
- Variáveis para futura operacionalização, riscos de hindsight/repaint e casos sintéticos adversariais.

### 2.2 Fora desta etapa

- Fichas completas de eventos micro (BOS/CHoCH/MSS, sweep, inducement, OB, FVG e variantes), reservadas à PH-03.3, sem impedir apenas a menção necessária para explicar dependências.
- Ponte macro–intermediário–micro completa, reservada à PH-03.4.
- Modelos de continuação e reversão, reservados à PH-03.5 e PH-03.6.
- Transferibilidade e microestrutura específicas por contrato, venue, feed, sessão, roll e vencimento, reservadas à PH-03.7.
- Revisão crítica consolidada e revisão adversarial integral, reservadas à PH-03.8 e PH-03.9.
- Horários, sessões e timeframes fixos universais.
- Integração com SOT/Bot ou qualquer consulta a repositórios/arquitetura.
- Regras de execução, entrada, stop, alvo, sizing, alavancagem ou gestão de risco.

### 2.3 Escalas

`MACRO`, `INTERMEDIÁRIA` e `MICRO` são funções analíticas, não nomes de timeframes fixos. Macro responde qual regime/estrutura de referência domina e onde o preço está dentro ou fora dela. O horizonte deve ser escolhido e registrado conforme a pergunta, o instrumento e os dados. Uma análise pode distinguir graus de swings no mesmo gráfico; trocar de timeframe é uma opção de visualização, não a definição obrigatória de “externo” e “interno”. [S2][S3]

## 3. Fontes: definições, variantes e limites

| ID | Fonte e natureza | Contribuição relevante | Limitação / o que não demonstra |
|---|---|---|---|
| S1 | CMC Markets Funded, “Map market structure from swing highs and lows”, material educativo de SMC, consultado em 2026-12-25. | Exemplo explícito de confirmação de pivô com duas barras à direita e fechamento posterior; HH/HL e LH/LL; swing protegido; distinção de estrutura externa e interna. | É uma convenção educativa específica, apresentada com exemplo em FX. Não é uma norma SMC universal nem valida desempenho em futuros. |
| S2 | LuxAlgo Library, “Internal vs External Structure”, material técnico de educação/implementação, consultado em 2026-12-25. | Define grau externo/interno relativamente à faixa de referência; observa que a hierarquia pode ser lida no mesmo gráfico e que os comprimentos de pivô são escolha do analista. | Fonte de fornecedor/implementador; não é autoridade normativa independente. |
| S3 | LuxAlgo Library, “Trading Range”, material técnico/implementação, consultado em 2026-12-25. | Range como faixa entre high/low com testes repetidos; rejeição nos limites, churn no centro, falhas de rompimento e necessidade de reconhecer aceitação. | Exemplo de detecção com janela, ATR e closes é uma implementação candidata, não regra de todas as escolas. |
| S4 | Kaiyn Capital, “Dealing Range”, tutorial de ICT/SMC, consultado em 2026-12-25. | Admite como dealing range o intervalo entre swing high e swing low considerados significativos; inclui máximas/mínimas anteriores de dia/semana/sessão; divide em Premium/Discount pelo 50%; atribui IRL a OB/FVG e ERL a máximas/mínimas antigas. | A definição é ampla e discricionária (“pontos significativos”); o mapa ERL↔IRL é narrativa da fonte, não lei empírica nem consenso. |
| S5 | Edge of ICT, “2022 ICT Mentorship Episode 6”, transcrição da aula publicada em 2022-02-04, especialmente 15:02–23:56 e 37:34–46:23. | Exemplifica uma faixa de deslocamento delimitada do extremo da incursão de liquidez ao extremo criado pelo displacement; usa FVG interno como IRL e stops externos como ERL; divide faixa em Premium/Discount pelo 50%. | Trata-se de ensino de um autor/modelo específico, com exemplos de NQ; suas afirmações de intenção/algoritmo/instituições não são comprovadas apenas pela transcrição. Não deve ser generalizado como regra SMC universal. |
| S6 | LuxAlgo Library, “Premium & Discount”, material técnico, consultado em 2026-12-25. | Define a convenção ICT/SMC de EQ a 50%, metade superior Premium e metade inferior Discount; alerta que a localização não define direção por si só e que a escolha das âncoras é contestável. | Material de fornecedor/implementador; descreve uma convenção, não prova eficácia nem retorno obrigatório à EQ. |
| S7 | Charting.com, “Smart Money Concepts”, documentação de um indicador, consultada em 2026-12-25. | Expõe presets e parâmetros distintos para pivôs, confirmação por Close/Wick, FVG, equal highs/lows, sweeps e Premium/Discount; mostra variação de implementação. | Documentação de um produto específico; seus presets não são consenso nem validação independente. |
| S8 | CME Group, “Trend and Continuation Patterns”, educação de mercado, consultada em 2026-12-25. | Descreve triângulos, retângulos, flags e pennants como formas gráficas de pausa/contração/consolidação. | A página adverte que os padrões não sinalizam sempre continuação. Não é uma definição SMC e não sustenta probabilidade de sucesso neste projeto. |
| S9 | Wiley, capítulo “Trends”, *A Complete Guide to the Futures Market*, primeira publicação em 2016-12-27. | Apresenta uma definição simples de tendência por higher relative lows / lower relative highs e alerta que linhas de tendência podem precisar ser redesenhadas. | Definição genérica de análise técnica, não especificação SMC nem evidência de edge. |

**Divergência central:** “estrutura externa/interna”, “faixa de negociação”, “dealing range” e “liquidez externa/interna” são eixos relacionados, mas não intercambiáveis. O nome “interno” pode designar swing interno dentro de uma estrutura, ou uma zona de liquidez interna dentro de um dealing range. A ficha deve registrar qual eixo está sendo usado.

## 4. Estrutura externa e interna

### 4.1 Estrutura como hierarquia de swings

**[FONTE]** A literatura educativa SMC descreve estrutura externa/swing como os pivôs principais que definem a faixa ou o movimento de maior grau escolhido; estrutura interna é composta pelos swings menores dentro desse trecho. Em uma leitura, o movimento interno pode ficar bearish durante um pullback enquanto a estrutura externa permanece bullish. [S1][S2]

**[VARIANTE]** Algumas fontes ensinam a separar pivôs por timeframes diferentes; outras definem o grau pela relevância do swing e pelo intervalo de referência, podendo identificar ambos no mesmo gráfico. Indicadores usam comprimentos distintos para pivôs externos e internos, mas não há par universal. Alterar a referência ou os parâmetros pode reclassificar o mesmo pivô de externo para interno. [S2][S7]

**[OPERACIONALIZAÇÃO PROPOSTA]**

1. Declarar antes da classificação o `reference_scope_id`: trecho, faixa ou horizonte que responde à pergunta macro.
2. Declarar a regra do swing (por exemplo, fractal de esquerda/direita, pivô com confirmação posterior, zigzag ou regra equivalente) e manter os parâmetros fixos durante a observação comparada.
3. Classificar como **externos** os swings que definem os extremos e a progressão do `reference_scope_id`.
4. Classificar como **internos** os swings contidos entre os extremos externos, dentro da perna ou do range de referência.
5. Se a mudança de grau depender de uma nova faixa, registrar `reanchor_event_id` e preservar a versão anterior da classificação.

Não definir “externo” simplesmente como “timeframe maior”, ainda que essa seja uma visualização comum. Não comparar swings internos com extremos externos como se fossem o mesmo grau.

### 4.2 Direção estrutural

| Classificação | Observação de estrutura no grau escolhido | Limite |
|---|---|---|
| `ESTRUTURA_BULLISH` | Progressão de swings confirmados com máximas e mínimas relativas ascendentes (HH/HL). | Não garante continuação, nem significa que toda subestrutura interna esteja bullish. |
| `ESTRUTURA_BEARISH` | Progressão de swings confirmados com máximas e mínimas relativas descendentes (LH/LL). | Não garante continuação, nem significa que toda subestrutura interna esteja bearish. |
| `ESTRUTURA_LATERAL` | Extremos oscilam em zonas repetidas, sem progressão externa sustentada e com rotação reconhecível. | Requer limites estáveis; poucas barras sobrepostas não bastam. |
| `ESTRUTURA_TRANSICIONAL` | A sequência anterior perde continuidade, swings se sobrepõem ou ocorre tentativa de quebra ainda não resolvida. | Transição não escolhe antecipadamente a direção seguinte. |
| `ESTRUTURA_INDETERMINADA` | A regra de swing, os extremos ou a sequência não permitem classificação reproduzível. | Não forçar HH/HL ou LH/LL em dados ambíguos. |

A sequência HH/HL versus LH/LL é uma simplificação descritiva de tendência, também usada em fontes de análise técnica de futuros; algumas metodologias dão maior peso a mínimos relativos ou máximos relativos, e linhas/canais podem ser redesenhados. [S1][S9] O protocolo deste projeto exige identificar a regra escolhida, não assumir uma única fórmula como universal.

### 4.3 Swing protegido / weak high-low

**[FONTE / VARIANTE]** Uma forma ensinada por CMC Funded define o `protected low` como o higher low que precedeu o último higher high; de modo espelhado, o `protected high` em estrutura bearish é o lower high que antecedeu o último lower low. A fonte usa fechamento abaixo/acima para identificar quebra dessa estrutura. [S1]

**Tratamento:** `protected_high/low` é uma variante útil para criar referência de invalidação estrutural, mas não será presumida como definição universal SMC. A pesquisa deve registrar o pivô exato que protege a leitura, o momento em que se tornou conhecido e se o critério de quebra é wick, negócio ou close. O rótulo “weak high/low” também depende da regra selecionada e não prova que esse extremo será tomado.

### 4.4 Evento estrutural não equivale a mudança macro

Uma quebra de swing interno contra a estrutura externa pode ser um pullback normal. Não reclassificar a direção macro com base apenas num evento interno. A atualização macro exige a quebra do nível externo pré-definido pela regra da experiência e/ou desenvolvimento posterior explicitamente requerido. Essa distinção é compatível com exemplos SMC que mantêm tendência externa intacta durante uma subestrutura oposta. [S1][S2]

## 5. Tendência, range e faixa de referência

### 5.1 Tendência macro

Uma tendência será candidata quando a sequência externa confirmada sustentar HH/HL ou LH/LL na regra de swing escolhida. Se houver alternância frequente, sobreposição e falha de progressão, a classificação deve migrar para `TRANSICIONAL`, `LATERAL` ou `INDETERMINADA`, conforme a reprodutibilidade.

Não usar apenas inclinação de média, linha ou canal como substituto automático da sequência de swings. Tendências podem acelerar, desacelerar ou perder estrutura; não existe obrigação de que o preço retorne à média ou à linha desenhada.

### 5.2 Trading Range — sentido geral

**[FONTE]** Trading Range é descrito como uma faixa entre um high e um low, com testes/rejeições repetidos nos dois extremos e sem que um dos lados consiga impor uma saída sustentada. Fontes de educação apontam que as bordas podem atuar como zonas e que o centro tende a apresentar churn; uma tentativa de escape pode falhar, enquanto uma saída aceita pode encerrar o range. [S3]

**[OPERACIONALIZAÇÃO PROPOSTA]** Um `RANGE_CANDIDATE` deve incluir:

- `range_high` e `range_low` com timestamps e regra de seleção explícitos;
- evidência de reações/testes em ambos os lados, não apenas um swing alto e um swing baixo desconectados;
- faixa suficientemente estável para ser reproduzida na janela observada;
- descrição de sobreposição/rotação interna e ausência de progressão sustentada;
- zona de tolerância em ticks ou medida normalizada, pré-declarada por instrumento/estudo;
- critérios definidos para continuidade, invalidação e eventual aceitação de rompimento.

A exigência de dois ou mais toques por lado é uma operacionalização candidata inspirada em uma implementação educativa, não uma condição universal. A janela, a tolerância, a quantidade de testes e a regra close/wick precisam ser pré-registradas antes de qualquer teste. [S3]

### 5.3 Dealing Range — não há uma única âncora consensual

Foram encontradas pelo menos três utilizações que não devem ser fundidas:

1. **Faixa ampla entre swings significativos:** Kaiyn Capital apresenta como dealing range o preço entre um swing high e um swing low; a escolha pode incluir máximas/mínimas anteriores de dia, semana ou sessão, desde que consideradas significativas. A amplitude dessa definição deixa a seleção do swing parcialmente discricionária. [S4]
2. **Faixa do movimento/deslocamento em uma sequência ICT específica:** na aula ICT 2022, depois da incursão em liquidez e da quebra do swing de curto prazo, a faixa do displacement é delimitada do extremo da incursão ao extremo criado pelo deslocamento. FVGs dentro dessa faixa são tratados como internos no exemplo. [S5]
3. **Faixa neutra de negociação:** em educação geral de mercado, o range é delimitado por extremos que contêm testes repetidos e equilíbrio temporário; não precisa ter sido precedido por raid, displacement ou MSS. [S3]

**Regra deste dossiê:** toda utilização de `dealing_range` deve declarar qual variante está sendo usada (`SWING_PAIR`, `ICT_DISPLACEMENT_RANGE`, `TRADING_RANGE` ou outra identificada por fonte), o objetivo da faixa, seus extremos, o critério de seleção e o timestamp de confirmação. Não desenhar a faixa retrospectivamente usando o extremo que só ficou claro depois do movimento subsequente.

## 6. Liquidez macro e localização

### 6.1 BSL / SSL — pools inferidos

**[FONTE]** No vocabulário SMC/ICT, Buy-Side Liquidity (BSL) é normalmente associada a preços acima de máximas anteriores; Sell-Side Liquidity (SSL), abaixo de mínimas anteriores. EQH/EQL, topos/fundos anteriores e máximas/mínimas de períodos anteriores podem ser marcados como níveis candidatos. [S4][S5][S7]

**[LIMITE]** A linha no gráfico não mostra ordens stop. Não permite medir quantidade, propriedade, venue, concentração real ou identidade institucional. “Pool de liquidez” será sempre marcado como `POOL_INFERIDO`, salvo se houver dado de ordens/negócios independente e compatível.

Níveis de máxima/mínima diária, semanal ou mensal são referências de preço, não garantia de que haja stops exatamente ali. EQH/EQL exigem tolerância definida e pivôs confirmados; igualdade visual não implica igualdade exata nem pool mensurado.

### 6.2 IRL / ERL — liquidez interna/externa de um range

**[FONTE / VARIANTE]** Nas fontes ICT/SMC examinadas, ERL é associado a liquidez além dos extremos do dealing range (por exemplo, stops acima/abaixo de máximas/mínimas externas), enquanto IRL pode designar FVGs, OBs ou outras referências de liquidez dentro da faixa. A definição e a sequência esperada variam entre materiais; Kaiyn enfatiza OB/FVG como IRL e antigas máximas/mínimas como ERL, e a aula ICT usa FVG interna e stops fora do range como exemplos. [S4][S5]

**Distinção obrigatória:**

- `ESTRUTURA_EXTERNA/INTERNA` classifica o grau dos swings.
- `LIQUIDEZ_EXTERNA/INTERNA` classifica a posição de um pool/array em relação a um dealing range declarado.

Esses eixos não são sinônimos. Um swing interno pode coincidir com um pool de liquidez interna, mas isso precisa ser demonstrado; a palavra “interno” não estabelece equivalência.

**Não adotar como lei:** narrativas como ERL→IRL→ERL ou um `Draw on Liquidity` determinístico são hipóteses/heurísticas da fonte. A direção de deslocamento, a ordem da visita e a reação não são garantidas por o preço ter tocado um nível.

### 6.3 Localização Premium / Discount / Equilibrium

**[FONTE]** A convenção ICT/SMC divide uma faixa escolhida ao meio. O midpoint é `EQ`; preços acima são `Premium` e abaixo são `Discount`. A fonte ressalva que isso é contexto de localização, não direção por si só, e que a controvérsia principal é escolher os swings que ancoram a faixa. [S4][S6]

**Operacionalização reproduzível:** para faixa válida com `H > L`:

\[
EQ = \frac{H+L}{2}
\]

\[
pos(P) = \frac{P-L}{H-L}
\]

- `pos < 0.5`: `DISCOUNT` relativo à faixa;
- `pos = 0.5`: `EQUILIBRIUM`;
- `0.5 < pos < 1`: `PREMIUM` relativo à faixa;
- `pos < 0` ou `pos > 1`: preço fora da faixa;
- `H <= L`, faixa não confirmada ou âncora ainda desconhecida: `INDETERMINADO`.

**Regras de contenção:**

1. O rótulo só é válido enquanto a faixa e os anchors permanecem válidos.
2. Uma nova faixa pode produzir classificação P/D diferente para o mesmo preço; registrar `range_id` e não sobrescrever silenciosamente.
3. Premium não significa “vender” e Discount não significa “comprar”; direção precisa de contexto independente e, mais adiante, de evidência micro.
4. EQ não é imã universal nem obrigação de retorno. Em tendência, o preço pode deixar a faixa anterior para trás; uma faixa obsoleta precisa ser encerrada/reancorada por regra prévia. [S6]
5. O centro do range pode justificar espera pela falta de localização, mas a decisão é regra deste projeto de pesquisa, não uma proibição universal de operar no meio.

## 7. Taxonomia macro de lateralizações e pausas

A tabela separa **regime**, **comportamento dentro de regime** e **evento de transição**. Os rótulos são descrições observáveis; nem todos são termos SMC. Retângulos, triângulos, flags e pennants também aparecem na análise técnica genérica e na educação da CME, sem serem por isso conceitos exclusivos de SMC. [S8]

| Tipo | Evidência observável candidata | Tratamento macro | O que não presumir |
|---|---|---|---|
| `RANGE_HORIZONTAL / BOX` | Dois limites relativamente horizontais, zonas de teste/rejeição em ambos os lados, rotações internas e pouca progressão externa. | `ESTRUTURA_LATERAL`; marcar extremos e EQ se a faixa for estável. | Não chamar de acumulação/distribuição Wyckoff nem de fase Accumulation de PO3. |
| `RANGE_BOUNCE` | Reações repetidas próximas às bordas superior e inferior com deslocamento de ida e volta dentro da faixa. | Comportamento de rotação no range; exigir mais de uma reação/retorno antes de consolidar o rótulo. | Um toque ou bounce isolado não comprova range nem ciclo repetível. |
| `ROTACAO_NO_EQUILIBRIO` | Cruzamentos recorrentes do midpoint/área central, muita sobreposição e baixo avanço líquido. | `AGUARDAR_LOCALIZACAO` como estado padrão proposto, salvo hipótese específica que justifique outra leitura. | EQ não é suporte/resistência infalível e não é um nível de reversão obrigatório. |
| `COMPRESSAO / COIL` | Amplitude dos swings ou largura da faixa diminuindo ao longo de uma sequência; candles sobrepostos e menor deslocamento. | `AGUARDAR_RESOLUCAO`; não antecipar direção ou momento da expansão. | Contração não garante rompimento iminente nem lado do rompimento. |
| `TRIANGULO` | Linhas de máximas/mínimas convergindo; simétrico, ascendente ou descendente, conforme geometria observável. | Subtipo de compressão/pausa; monitorar fronteiras e transição. | A geometria isolada não prevê breakout; triângulos podem romper em direções diferentes. [S8] |
| `CANAL_INCLINADO` | Swing highs/lows oscilam entre linhas paralelas ou aproximadamente paralelas com inclinação. | Classificar como canal direcional/corretivo conforme sequência dos swings; se equilíbrio diagonal, descrever como tal. | Não transformar todo canal em range horizontal nem inferir continuação automática. |
| `CONSOLIDACAO_POS_IMPULSO / FLAG / PENNANT` | Movimento direcional anterior claro, seguido de pausa curta, canal estreito ou pequena convergência. | `PAUSA_DENTRO_DE_MOVIMENTO`; preservar direção precedente como contexto, não como certeza. | Não tratar como setup nem presumir continuação; CME ressalta que padrões não sinalizam sempre continuação. [S8] |
| `BROADENING / RANGE_EXPANSIVO` | Oscilações progressivamente mais amplas, extremos que se afastam e limites menos estáveis. | `EQUILIBRIO_INSTAVEL` ou `TRANSICIONAL`; exigir limites/tolerância próprios e reduzir confiança classificatória. | Não usar a amplitude crescente como confirmação de direção. |
| `RANGE_ANINHADO` | Uma faixa menor ocorre dentro de uma faixa externa já definida; pode haver várias escalas de swings. | Registrar `parent_range_id` e `child_range_id`; classificar localização em ambas. | Não contar mesma rotação como múltiplas confirmações macro. |
| `CHOP / CONGESTIONAMENTO` | Swings curtos, sobreposição, alternância rápida, cruzamentos do centro e ausência de limites reproduzíveis. | `SEM_LEITURA_OPERACIONAL` ou `AGUARDAR_MACRO`. | Não inventar uma faixa formal a partir de ruído. |
| `ROMPIMENTO / REENTRADA` | Preço ultrapassa a borda; depois aceita fora, rejeita e retorna, ou permanece sem resolução. | `TRANSICAO`; distinguir `BREAK_CANDIDATE`, `ACCEPTED_OUTSIDE`, `FAILED_BREAKOUT_REENTRY` e `UNRESOLVED`. | Wick isolado não comprova aceitação; reentrada não equivale automaticamente a Spring/UTAD ou sweep. |
| `INDETERMINADO` | Limites oscilam conforme o observador, amostra insuficiente, feed com lacunas, range/tendência conflituosos ou pivôs não confirmados. | Suspender o viés e registrar razão. | Não forçar classificação para preencher o campo. |

### 7.1 Bounce isolado versus range bounce

Um `bounce` isolado é uma reação local em um ponto. `RANGE_BOUNCE` exige que a faixa já esteja delimitada e que haja evidência de rotação repetida entre áreas de borda. Regra mínima candidata: classificar cada reação individualmente como `TESTE`, `REJEICAO_CANDIDATA`, `REJEICAO_CONFIRMADA` ou `SEM_REJEICAO`; somente a sequência de reações em ambos os lados pode sustentar `RANGE_BOUNCE`. Não fixar número universal de toques sem experimento.

### 7.2 Breakout: tentativa, aceitação, falha e reentrada

A observação precisa guardar separadamente `wick_beyond`, `traded_beyond`, `close_beyond`, `bars_held_outside`, `retest_result` e `reentered_range`. Uma regra pode exigir fechamento fora; outra pode exigir mais de um fechamento ou reteste. A escolha é variante experimental. Na ausência de critério pré-declarado, registrar `BREAKOUT_UNRESOLVED`, não `ACCEPTED` nem `FAILED`.

## 8. PH-03.2A — Estados de espera macro

Os estados abaixo são **estados de pesquisa adotados pelo projeto**, não nomenclatura SMC canônica. Eles tornam explícito quando a leitura macro ainda não está pronta para liberar a avaliação micro.

| Estado | Usar quando | Evidência que mantém a espera | Condição observável para reavaliar |
|---|---|---|---|
| `AGUARDAR_MACRO` | Regime externo, direção ou extremos de referência não estão claros; há conflito entre tendência e range ou mudança de grau ainda não confirmada. | Pivôs sem confirmação, swings externos contraditórios, range sem limites reproduzíveis. | A regra de swing escolhida confirma estrutura externa, ou a faixa de referência passa a atender os critérios pré-registrados. |
| `AGUARDAR_LOCALIZACAO` | O regime é legível, mas preço está no centro/EQ, em zona intermediária sem contexto claro ou distante da área de referência. | Cruzamentos recorrentes do equilíbrio, localização fora de faixa não ancorada, range aninhado com leitura conflitante. | Preço alcança uma borda/zona externa previamente registrada ou outra localização elegível, sem que isso constitua entrada. |
| `AGUARDAR_BORDA` | Preço se aproxima/toca uma borda, mas a resposta ainda não está confirmada pela regra escolhida. | Apenas toque, wick isolado, reação curta ou teste sem continuação observável. | A borda registra rejeição/retorno ou aceitação fora conforme regra pré-declarada; então a macro reclassifica o estado. |
| `AGUARDAR_RESOLUCAO` | Compressão, triângulo, broadening, tentativa de rompimento ou retorno ao range permanece sem resolução. | Extremos seguem comprimindo/expandindo, fechamento fora sem confirmação necessária, reentrada ainda sem consequência. | Critério pré-declarado de resolução é satisfeito: aceitação externa ou rejeição/reentrada confirmada. |
| `AGUARDAR_RETESTE` | A regra de pesquisa exige reteste depois de rompimento/aceitação inicial, mas ele ainda não ocorreu ou não foi concluído. | Preço apenas fechou fora; não retornou ao nível/zona ou o reteste não foi confirmado. | O reteste satisfaz a regra registrada ou falha de modo classificável; não se presume que reteste seja obrigatório em todo modelo SMC. |
| `SEM_LEITURA_OPERACIONAL` | Dados, estrutura, limites, âncoras ou feed não permitem leitura consistente; chop impede classificar regime. | Lacuna, pivot repaint, parâmetros não conhecidos, extremos arbitrários, conflito não resolvido. | Dados e critérios tornam-se reproduzíveis; caso contrário, o estado permanece indeterminado. |

**Regra de transição:** a condição de saída de um estado de espera autoriza somente reavaliar a classificação macro ou avançar à etapa de análise prevista. Ela não autoriza automaticamente uma entrada, não substitui o micro e não altera regras de risco.

## 9. Processo de classificação macro proposto

1. **Fixar a pergunta e o grau:** registrar instrumento/contrato, referência temporal, escala analítica e `reference_scope_id`.
2. **Fixar pivôs:** registrar método, parâmetros, uso de wick/close e atraso de confirmação. Não alterar método depois de ver o resultado.
3. **Marcar estrutura externa:** mapear os swings que definem o movimento/faixa de referência.
4. **Marcar subestrutura:** classificar swings internos sem promovê-los automaticamente a mudança externa.
5. **Classificar regime:** `DIRECIONAL_BULLISH`, `DIRECIONAL_BEARISH`, `RANGE`, `PAUSA_DIRECIONAL`, `TRANSICAO` ou `INDETERMINADO`.
6. **Delimitar range/dealing range quando pertinente:** declarar variante, anchors, timestamp em que a faixa se tornou conhecida e regra de término/reancoragem.
7. **Localizar:** calcular posição relativa e, se aplicável, Premium/Discount/EQ. Registrar localização fora da faixa sem forçar P/D.
8. **Mapear liquidez:** indicar BSL/SSL e IRL/ERL como pools/zones inferidos, com o range e a fonte que dão sentido a interno/externo.
9. **Classificar pausa/transição:** selecionar um subtipo da taxonomia ou `INDETERMINADO`.
10. **Emitir estado de espera:** sempre registrar um entre os estados da seção 8, com evidência e condição objetiva de reavaliação.
11. **Preservar cenário alternativo:** guardar condição que enfraquece/invalida a leitura principal.

## 10. Variáveis candidatas para futura pesquisa

As variáveis abaixo são propostas de operacionalização, não thresholds oficiais de SMC:

| Dimensão | Variáveis candidatas | Questão testável |
|---|---|---|
| Swing | método; left/right bars; confirmação posterior; wick/close; amplitude mínima | Qual regra produz swings estáveis sem look-ahead excessivo? |
| Estrutura | sequência HH/HL/LH/LL; quantidade de quebras externas/internas; swing protegido; grau | A classificação externa acrescenta informação além da sequência de swings? |
| Range | largura em ticks e normalizada por ATR; inclinação; número/independência de testes; sobreposição; duração | Quais parâmetros reduzem falsos ranges sem selecionar retrospectivamente? |
| Localização | `pos(P)`; distância a extremos/EQ em ticks e ATR; preço fora da faixa | A localização acrescenta informação distinta do regime? |
| Liquidez inferida | distância a máximas/mínimas, EQH/EQL; tipo de referência; número de testes | Pools inferidos são úteis para organizar contexto sem serem tratados como ordens observadas? |
| Resolução | wick/trade/close outside; tempo sustentado; reteste/aceitação/reentrada | Qual condição é reproduzível e não depende de hindsight? |
| Pausa | razão de contração/expansão; eficiência direcional; inclinação; overlap; range width | As categorias de pausa podem ser distinguidas de modo estável? |

Nenhum limiar será definido sem pré-registro e teste de sensibilidade por instrumento. Não usar volume, delta, OI ou book como se fossem a própria definição SMC; são camadas complementares e dependem de proveniência/qualidade de dados.

## 11. Proteções de temporalidade, repaint e double-counting

### 11.1 Quando um swing passa a ser conhecido

Um swing que depende de barras à direita só pode ser registrado como conhecido depois do fechamento dessas barras. Exemplo de fonte: pivô com duas barras à direita só é confirmável após essas barras fecharem; uma confirmação adicional por fechamento posterior torna o pivô ainda mais tardio. [S1]

Toda ficha precisa distinguir:
- `pivot_extreme_time`: quando ocorreu a máxima/mínima;
- `pivot_confirmation_time`: quando o critério foi satisfeito;
- `first_available_time`: primeiro instante em que o analista/indicador poderia conhecer o rótulo;
- `range_anchor_time`: quando cada extremo da faixa foi confirmado;
- `classification_time`: quando a classificação macro foi efetivamente possível.

Não desenhar um pivot na barra original e tratá-lo como conhecido naquele momento. Se o indicador recalcula pivôs ou reancora ranges retrospectivamente, guardar snapshots/replay ou marcar a evidência como vulnerável a repaint.

### 11.2 Close versus wick e aceitação

O documento mantém `WICK`, `TRADE_THROUGH` e `CLOSE` como campos distintos. Fontes/indicadores oferecem opções diferentes; a documentação do Charting.com explicita variantes de confirmação, comprimentos de pivôs, sweeps e zonas P/D por preset. [S7] Um gráfico histórico que mostra uma linha rompida não revela sozinho qual regra foi usada nem quando o evento se tornou conhecido.

### 11.3 Anti-double-counting

Cada observação recebe um `underlying_observation_id`.

- Um mesmo par de swings pode produzir `HH/HL`, `external trend`, `BOS`, `weak high/low` e `liquidity target`; isso não equivale a cinco evidências independentes.
- Um sweep e uma reentrada na mesma máxima podem ser duas descrições da mesma sequência, não duas confirmações.
- Um range externo e um range interno podem conter o mesmo movimento observado; a hierarquia é uma relação, não multiplicação de evidência.
- P/D, BSL/SSL, IRL/ERL e EQ são rótulos de localização derivados dos mesmos anchors; não contam como evidência independente do range.

Só declarar uma evidência adicional se houver dados/observações distintos e uma hipótese explícita sobre o que ela acrescenta.

## 12. Exemplos sintéticos adversariais

Os casos abaixo são **lógicos e sintéticos**, não observações de mercado, replay ou backtest.

| ID | Cenário | Erro a evitar | Classificação/espera proposta |
|---|---|---|---|
| SMC-MAC-01 | Estrutura externa bullish HH/HL; dentro do pullback, swings internos formam LH/LL. | Chamar o primeiro lower low interno de reversão macro. | `DIRECIONAL_BULLISH` externamente + pullback interno bearish; avaliar depois a resolução interna. |
| SMC-MAC-02 | Uma quebra interna ocorre contra a macro, mas o swing externo protegido não foi violado pela regra escolhida. | Promover evento interno a mudança de estrutura externa. | Manter contexto macro anterior; não reclassificar sem condição externa. |
| SMC-MAC-03 | Um wick ultrapassa range high, mas fecha dentro da faixa. | Declarar aceitação de rompimento. | `BREAK_CANDIDATE` ou `FAILED/UNRESOLVED` conforme janela pré-registrada; `AGUARDAR_RESOLUCAO`. |
| SMC-MAC-04 | Vários fechamentos ocorrem fora da faixa e o reteste mantém o preço externo, conforme regra do teste. | Continuar rotulando o range como ativo por inércia. | Reclassificar para transição/direcional; registrar o fim da faixa anterior e a nova âncora. |
| SMC-MAC-05 | O mesmo preço fica em Discount quando se usa range diário e em Premium quando se usa range intraday menor. | Dizer que uma das classificações é universalmente correta ou somá-las como confluência. | Ambas são relativas aos seus `range_id`; hierarquia e conflito precisam ser explicitados. |
| SMC-MAC-06 | Preço cruza EQ repetidamente e não progride. | Forçar bias bullish porque está ligeiramente abaixo do 50%, ou bearish porque está acima. | `ROTACAO_NO_EQUILIBRIO`; `AGUARDAR_LOCALIZACAO`. |
| SMC-MAC-07 | Máximas próximas visualmente, mas pivôs ainda não confirmados ou dentro de tolerância desconhecida. | Rotular EQH/BSL como nível objetivo. | `POOL_INFERIDO`/`INDETERMINADO` até regra de tolerância e confirmação estarem disponíveis. |
| SMC-MAC-08 | Swing range alarga sucessivamente, com extremos cada vez mais distantes. | Rotular como compressão ou range horizontal. | `BROADENING/RANGE_EXPANSIVO`; limites frágeis; espera. |
| SMC-MAC-09 | Oscilação curta toca uma borda uma única vez e retorna poucos ticks. | Chamar de range bounce estabelecido. | `BOUNCE_ISOLADO`; não confirmar rotação. |
| SMC-MAC-10 | Swings formam um triângulo/coil, sem close/aceitação fora. | Antecipar a direção ou assumir rompimento iminente. | `COMPRESSAO/TRIANGULO`; `AGUARDAR_RESOLUCAO`. |
| SMC-MAC-11 | Um range menor se forma no interior do range externo, e seus extremos são rompidos, mas os externos permanecem intactos. | Dizer que o mercado inteiro mudou de direção. | Registrar evento no `child_range_id`; estrutura externa não muda automaticamente. |
| SMC-MAC-12 | O indicador só confirma o swing após duas barras à direita, mas a marcação aparece na barra do extremo. | Usar a marcação retroativa como sinal conhecido naquela barra. | Definir `first_available_time` após confirmação; antes disso, swing não estava disponível. |
| SMC-MAC-13 | Um breakout ocorre durante feed com lacuna/roll ou fora da série contínua corretamente ajustada. | Tratar o preço contínuo como confirmação inequívoca do contrato negociável. | `INDETERMINADO` até a qualidade e identidade do contrato serem verificadas em PH-03.7. |
| SMC-MAC-14 | Uma faixa foi escolhida depois de conhecido o extremo que melhor enquadra o movimento. | Otimizar anchors retrospectivamente e chamar P/D de evidência em tempo real. | Invalidar a classificação histórica; reconstruir com anchors disponíveis em cada instante. |

## 13. Aplicabilidade ao universo de futuros do projeto

A taxonomia de estrutura e localização é conceitualmente aplicável como pergunta de pesquisa aos seis grupos de contratos do projeto, mas **esta fase não demonstra equivalência de comportamento nem transfere limiares entre eles**. Contratos, sessões, liquidez, tick, gaps, roll, settlement, feed e qualidade de dados podem alterar a classificação observável.

A PH-03.7 deverá verificar, separadamente, os dados e características de CME BTC/MBT, CME NQ/MNQ, COMEX GC/MGC, CME ES/MES, ICE Brent B e COMEX SI/SIL. Até essa etapa, não se devem fixar tolerâncias de EQH/EQL, amplitude de range, normalização ATR, comprimento de pivô ou janela de aceitação como parâmetros universais.

Fontes de educação que usam ações ou FX podem ilustrar terminologia, mas não constituem evidência de validade, transferência ou edge nos futuros listados do projeto.

## 14. Hipóteses falsificáveis para fases posteriores

| ID | Hipótese | O que precisa ser medido | O que a refutaria | Estado |
|---|---|---|---|---|
| H-SMC-MAC-01 | Estrutura externa definida por swing confirmado é mais estável do que seleção visual discricionária. | Concordância entre avaliadores, repaint, atraso e frequência de reclassificação. | Não melhora a estabilidade ou piora a disponibilidade de sinal sem benefício justificável. | `NOT_TESTED` |
| H-SMC-MAC-02 | A combinação de rejeição bilateral e sobreposição distingue range formal de chop melhor que um par arbitrário de swings. | Falso positivo, falso negativo e estabilidade em múltiplos contratos. | A regra não se reproduz ou perde robustez por mercado/sessão. | `NOT_TESTED` |
| H-SMC-MAC-03 | Premium/Discount acrescenta informação de localização quando o dealing range é ancorado ex ante. | Métricas condicionais versus baseline sem P/D; sensibilidade à âncora. | Não acrescenta informação distinta ou o resultado depende de seleção retrospectiva dos anchors. | `NOT_TESTED` |
| H-SMC-MAC-04 | A taxonomia de pausa pode ser classificada com consistência por observadores ou algoritmo pré-definido. | Concordância, erros de classificação e estabilidade temporal. | Baixa concordância, parâmetros instáveis ou categorias sem separação observável. | `NOT_TESTED` |

Nenhuma hipótese acima constitui sinal ou resultado. As análises empíricas, quando autorizadas e houver dados, deverão pré-registrar critérios, treino/validação/OOS, custos, ablações, sensibilidade e tratamento de casos inconclusivos.

## 15. Testes, estado e limitações da PH-03.2

| Verificação | Resultado | Evidência / limite |
|---|---|---|
| Cobertura macro: regime, estrutura, localização, tempo e hipótese (`T-SCH-002`) | `PASS DOCUMENTAL` | Documento descreve tendência, estrutura externa/interna, faixa/dealing range, liquidez, localização, taxonomia lateral, espera, variáveis, cenários alternativos e invalidação. Não é teste de mercado. |
| Definições atribuídas vs variantes vs operacionalização | `PASS DOCUMENTAL` | S1–S9 identificadas e limitações descritas; não se adota um padrão universal. |
| Estados de espera da macro (PH-03.2A) | `PASS DOCUMENTAL NO ESCOPO DA MACRO` | Seis estados e condições observáveis de reavaliação documentados; não equivalem a gates de entrada. |
| `T-SCH-010` — espera/lateralização/bloqueio no dossiê SMC completo | `NOT RUN / PARCIAL` | Depende também de PH-03.3, PH-03.9 e revisão completa do dossiê. |
| Macro→micro (`T-SCH-004`) | `NOT RUN` | PH-03.4 ainda não executada. |
| Dados históricos, gráficos reais, tick/depth, replay, backtest, OOS, custos, estatística e edge | `NOT RUN` | Nenhuma amostra histórica ou desempenho foi medido nesta etapa. |
| Persistência | Pendente da verificação pós-gravação | Só passa após listagem e releitura do artefato e sincronização dos controles. |

**Limitação central:** o documento mostra que a linguagem SMC pode organizar contexto e localização sob regras explícitas, mas os rótulos dependem do swing/range escolhido. Uma classificação coerente não demonstra previsão, vantagem estatística, intenção institucional ou capacidade de execução. A aprovação do usuário será uma homologação documental, não validação empírica.

## 16. Fontes e referências consultadas

- **S1 — CMC Markets Funded, “Map market structure from swing highs and lows”.** https://cmcmarketsfunded.com/academy/smart-money-concepts/market-structure/ — confirmação de swing, estrutura bullish/bearish, protected low e distinção externo/interno; exemplo e regra próprios da fonte.
- **S2 — LuxAlgo Library, “Internal vs External Structure: Definition”.** https://www.luxalgo.com/library/concept/internal-vs-external-structure/ — grau relativo à faixa de referência, hierarquia e variação de pivôs.
- **S3 — LuxAlgo Library, “Trading Range: Definition & Indicators”.** https://www.luxalgo.com/library/concept/trading-range/ — limites, testes, equilíbrio, churn, falhas e exemplo de regra de detecção.
- **S4 — Kaiyn Capital, “Dealing Range”.** https://kaiyn.org/en/tutorial/ict-smc/dealing-range — anchors possíveis, Premium/Discount, IRL/ERL e narrativa ERL–IRL.
- **S5 — Edge of ICT, “2022 ICT Mentorship Episode 6” (2022-02-04).** https://edgeofict.com/learn/mentorship-2022/2022-ict-mentorship-episode-6 — sequência de displacement range, exemplos de liquidez interna/externa e Premium/Discount; consultar os timecodes no texto.
- **S6 — LuxAlgo Library, “Premium & Discount: Definition & Indicators”.** https://www.luxalgo.com/library/concept/premium-and-discount/ — convenção 50%, âncoras contestáveis, localização sem sinal direcional.
- **S7 — Charting.com, “Smart Money Concepts”.** https://charting.com/docs/guide/platform/indicators/smart-money-concepts — parâmetros/presets de pivôs, confirmação, EQH/EQL, sweeps, FVG e zonas P/D.
- **S8 — CME Group, “Trend and Continuation Patterns”.** https://www.cmegroup.com/education/courses/technical-analysis/trend-and-continuation-patterns — retângulos, triângulos, flags e pennants como padrões de consolidação/pausa, com ressalva de que não indicam sempre continuação.
- **S9 — Wiley Online Library, capítulo “Trends”, *A Complete Guide to the Futures Market* (primeira publicação 2016-12-27).** https://onlinelibrary.wiley.com/doi/10.1002/9781119209713.ch6 — definição genérica de tendência por mínimos/máximos relativos e limitações de linhas de tendência.

## 17. Relações documentais e próximo passo

- `DOC-SMC-00` v1.0: vocabulário/definições/variantes SMC, aprovado pelo usuário em 2026-12-25.
- `DOC-COMMON-01` v3.0: protocolo de pesquisa macro–micro e taxonomia comum.
- `DOC-COMMON-02` v3.0: template de dossiê operacional por escola.
- `DOC-COMMON-03` v3.0: ficha de evento e anti-double-counting.
- `DOC-COMMON-04` v3.0: estados de espera, bloqueio e não classificação.
- Próximo passo após revisão e autorização explícita: `PH-03.3 — Micro SMC`, sem iniciar PH-03.4 antes de completar a micro ou avançar setup antes das dependências.

---

**Fim de DOC-SMC-01 v1.0.**