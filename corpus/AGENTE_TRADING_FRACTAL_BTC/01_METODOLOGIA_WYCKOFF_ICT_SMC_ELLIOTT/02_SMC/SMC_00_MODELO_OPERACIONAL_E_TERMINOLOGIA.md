---
document_id: DOC-SMC-00
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-03.1
version: 1.1
created_at: 2026-12-25T02:31:32-04:00
revised_at: 2026-12-25
status: READY_FOR_REVIEW
epistemic_status: SOURCE_DEFINITIONS + SOURCE_VARIANTS + RESEARCH_OPERATIONALIZATION + HYPOTHESES (NOT_TESTED)
owner: ChatGPT research
purpose: Establish the operational vocabulary and falsifiable research model for Smart Money Concepts (SMC), distinguishing observable price facts, source-attributed labels, divergent variants, and provisional operational rules.
dependencies: [DOC-GOV-001, DOC-GOV-002, DOC-GOV-003, DOC-GOV-004, DOC-GOV-005, DOC-GOV-006, DOC-GOV-007, DOC-GOV-008, DOC-COMMON-01, DOC-COMMON-02, DOC-COMMON-03, DOC-COMMON-04, DOC-WYCKOFF-00, DOC-WYCKOFF-01, DOC-WYCKOFF-02, DOC-WYCKOFF-03, DOC-WYCKOFF-04, DOC-WYCKOFF-05, DOC-WYCKOFF-06, DOC-WYCKOFF-07]
required_inputs: [APPROVED_PH-02_GATE, DOC-COMMON-01_v3.0, DOC-COMMON-02_v3.0, DOC-COMMON-03_v3.0, DOC-COMMON-04_v3.0, cited_external_sources]
not_consulted_by_design: [SOT/Bot repositories and internal files, GPT_CLOUD_CODE_RECOMMENDATION_HANDOFF_PROTOCOL_RHP.md, REGISTRO_OFICIAL_REPOSITORIOS_REFERENCIA.md, DOSSIE_INICIAL_CONCILIACAO_WYCKOFF_PO3_ICT_COM_SOT.md, PH-04_ict_artifacts, future_SMC_artifacts]
next_step: User review and explicit approval of DOC-SMC-00 v1.1; only then proceed to PH-03.2 (SMC macro).
---

# DOC-SMC-00 — MODELO OPERACIONAL E TERMINOLOGIA SMC

**Fase:** PH-03.1 — Modelo operacional e definições  
**Estado:** `READY_FOR_REVIEW`  
**Estado epistemológico:** definições atribuídas a fontes; variantes entre fontes/implementações; operacionalização de pesquisa proposta; hipóteses não testadas.  
**Gate predecessor:** PH-02/Wyckoff `APPROVED_BY_USER` em 2026-12-25, incluindo `DOC-WYCKOFF-07` v1.1.  
**Universo instrumental do projeto:** exclusivamente futuros listados — CME BTC/MBT, CME NQ/MNQ, COMEX GC/MGC, CME ES/MES, ICE Brent B e COMEX SI/SIL. XAU/XAG, NDX/SPX e BRR são referências; spot, cash equities/ETFs, CFDs e OTC não são instrumentos operacionais. Perpétuos cripto, quando forem objeto de pesquisa, serão subclasse separada por venue e regras próprias, nunca agregada automaticamente a futuros datados.

> Este artefato descreve e organiza uma linguagem de leitura de preço. Não é setup executável, sinal ao vivo, recomendação de operação, regra de risco nem evidência de vantagem estatística. Termos como “smart money”, “institucional”, “caça a stops” e “ordens remanescentes” não serão tratados como fatos observados apenas porque um padrão de candles recebeu um rótulo SMC.

> **Revisão v1.1 (2026-12-25):** acrescenta a fronteira com PO3/AMD (§4.14), localiza os trechos das fontes, confere a documentação da CME e marca o que não foi verificado (§10), retira a fonte não citada, corrige a atribuição da divisão premium/discount e adota os estados do template comum. Continua `READY_FOR_REVIEW`.

---

## 1. Pergunta operacional e conclusão preliminar

**Pergunta:** quais observações de estrutura, localização, liquidez inferida e deslocamento de preço compõem o vocabulário SMC; quais sequências e pré-condições as fontes associam a esses rótulos; e como torná-los identificáveis, datáveis, invalidáveis e testáveis sem look-ahead?

**Conclusão preliminar da revisão de fontes:** SMC funciona, nas fontes examinadas, como uma família informal de conceitos de price action centrados em estrutura de mercado, níveis onde se supõe que possam se concentrar ordens condicionais, deslocamentos e zonas derivadas de candles. Não foi encontrada uma especificação normativa comum emitida por bolsa, regulador ou entidade acadêmica que padronize os termos, os algoritmos ou seus limiares. Fontes educativas e indicadores usam vocabulário semelhante, mas variam nas regras de detecção. Portanto:

1. “SMC” será tratado como **família de vocabulários e práticas de análise**, não como método único com autoridade conceitual central.
2. O desenho de candles/swing pode ser observável; a identidade de quem negociou, a intenção institucional e o conjunto real de stops não são inferíveis com certeza a partir de OHLC.
3. BOS, CHoCH, sweep, OB e FVG são rótulos dependentes de critérios explícitos; nenhum deles, isoladamente, comprova reversão, continuação ou existência de ordens institucionais.
4. O documento preserva variantes e propõe uma operacionalização de referência para futura pesquisa. A operacionalização não é apresentada como regra original universal do SMC e ainda não foi validada nos futuros do projeto.

A Titan FX descreve SMC como estrutura, order blocks, FVG e liquidez, ressalvando que os gráficos não revelam quem colocou as ordens e que não há definição formal por bolsa ou órgão acadêmico. A KCM Academy também chama os rótulos de informais e reconhece divergências entre educadores. Essas fontes sustentam a cautela de padronização, não a validade de edge. [S1][S2]

## 2. Escopo e fronteiras

### 2.1 Incluído nesta etapa

- Estrutura por swing e subestrutura (internal/swing structure).
- BOS e CHoCH; referência a MSS apenas como termo de fronteira, sem fundi-lo automaticamente com CHoCH.
- Liquidez inferida, BSL/SSL, equal highs/equal lows e níveis de referência.
- Sweep/raid/failed breakout, inducement e displacement.
- Order Block (OB), Fair Value Gap (FVG), retorno, reteste e variantes de mitigation.
- Premium/discount/equilibrium quando derivados de um dealing range explicitamente delimitado.
- Relações de dependência entre rótulos e regra anti-double-counting.
- Estados de espera e bloqueio que o modelo deverá respeitar, sem antecipar a análise macro/micro completa das próximas subetapas.

### 2.2 Fora desta etapa

- História, biografias, linhagens, cronologia ou marketing de escolas e educadores.
- Construção de estratégia, entrada, stop, alvo, sizing, alavancagem, execução ou recomendação de trade.
- Julgamento de qualidade de um indicador comercial específico, além da análise de que seus parâmetros representam escolhas de implementação.
- Definição final da estrutura macro, mapa completo de eventos micro, ponte macro→micro, modelos de continuação/reversão e revisão adversarial global: esses são objetos de PH-03.2 a PH-03.9.
- Fusão com ICT. Fontes podem compartilhar termos, mas o dossiê ICT pertence à PH-04. Não transferir para SMC, sem identificação, conceitos proprietários ou prescrições de ICT.
- Integração com SOT/Bot, leitura de repositórios, arquitetura ou handoff.

## 3. Modelo conceitual mínimo

A cadeia de leitura sugerida por diversas fontes pode ser representada, apenas como **esqueleto descritivo**:

`estrutura/contexto → níveis de referência e pools inferidos → possível sweep ou breakout → deslocamento/rompimento estrutural → zonas OB/FVG candidatas → retorno/reteste → resultado observado`.

Essa sequência não é obrigatória nem universal. Algumas leituras começam por estrutura e zonas; outras enfatizam o sweep antes da mudança estrutural. Nem todo contexto contém inducement, sweep, OB válido ou FVG; o preço pode continuar sem retornar à zona. Não converter essa cadeia em uma sequência causal comprovada.

| Camada | Pergunta | Exemplos de observação | Limite da inferência |
|---|---|---|---|
| Estrutura | Que swings foram confirmados e qual referência foi rompida? | Máximas/mínimas, pivôs, fechamento ou excursão além de nível. | O rótulo BOS/CHoCH depende do algoritmo e do swing escolhido. |
| Liquidez/localização | Que níveis podem concentrar ordens condicionais? | Máximas/mínimas anteriores, EQH/EQL, máximas/mínimas de sessão. | Pool de stops é inferência; não é mapa completo de ordens. |
| Evento | Houve excursão, retorno, deslocamento ou quebra? | Pavio, fechamento, amplitude, sequência temporal. | Sweep não prova caça deliberada a stops; displacement não prova identidade do participante. |
| Zona | Que região foi derivada do movimento? | Candle oposto selecionado (OB), não sobreposição de três candles (FVG). | Zona não comprova ordem institucional nem garante reação/preenchimento. |
| Consequência | O preço aceitou, rejeitou, retomou ou invalidou? | Fechamentos subsequentes, sequência de swings, retorno à faixa. | Precisa ser mensurada sem hindsight; não é prova retroativa da narrativa. |

## 4. Vocabulário e definições atribuídas às fontes

As definições abaixo sintetizam fontes identificadas; não são proclamadas como consenso universal. Todas se apoiam apenas em fontes de nível `EDUCACIONAL`; não há fonte `ORIGINAL_DA_ESCOLA` (protocolo comum v3.1, §5.3), portanto são variantes atribuídas.

### 4.1 Market Structure — swing highs/lows, HH/HL/LH/LL

**Definição atribuída:** estrutura é descrita por pontos de inflexão locais. Em movimento ascendente, sucessões de máximas e mínimas mais altas (HH/HL); em movimento descendente, máximas e mínimas mais baixas (LH/LL). Implementações podem separar estrutura interna, de resposta rápida, e estrutura swing, de horizonte mais amplo. [S1][S3]

**Observação bruta:** extremos locais formados por barras/preços; a confirmação depende da regra de pivô e só ocorre depois de informação suficiente.

**Variantes relevantes:**
- pivô de `n` barras à esquerda/direita;
- pivô fractal/zigzag ou outro algoritmo;
- confirmação após `R` barras versus detecção dinâmica que pode mover o extremo;
- uso de wick/high-low versus close;
- estrutura interna versus swing;
- seleção manual do “swing significativo” ou “protected high/low”.

**Risco temporal:** um pivô que exige barras à direita só é conhecido após essas barras se formarem. Não marcar o pivô como conhecido antes da confirmação. Um indicador que desenha pivôs retroativamente pode tornar a leitura histórica visualmente mais limpa do que a leitura disponível em tempo real.

### 4.2 BOS — Break of Structure

**Definição atribuída:** quebra de swing anterior na direção estrutural predominante, frequentemente interpretada como possível continuação. Exemplo comum: em estrutura ascendente, superação da máxima swing anterior; em estrutura descendente, perda da mínima anterior. [S1][S3]

**Variantes:** cruzamento intrabar ou wick; fechamento completo além do swing; distância mínima além do nível; break de swing interno ou externo; break do último extremo versus extremo “protegido”; uso ou não de displacement posterior.

**Proposta para pesquisa:** registrar como evento candidato quando uma referência swing previamente confirmada é ultrapassada; manter campos separados para `wick_crossed`, `traded_through`, `close_beyond` e `distance_beyond_ticks`. A variável primária de confirmação (wick, negócio ou fechamento) será pré-registrada por experimento. Não declarar uma variante como definição canônica.

**Não implica:** continuação garantida, reversão da estrutura macro, deslocamento institucional ou liquidez suficiente para execução.

### 4.3 CHoCH — Change of Character

**Definição atribuída:** primeira quebra relevante contra a direção estrutural anteriormente considerada dominante, tratada como alerta de possível mudança de comportamento, não como reversão confirmada. Uma fonte didática recomenda fechamento para além do swing e explicita que traders divergem sobre wick ou close. [S1]

**Variantes:** nível a romper (último HL/LH, último swing interno, protegido); exigência de fechamento; primeiro rompimento contra a tendência versus mudança já confirmada por sequência posterior; nomenclatura CHoCH/ChoCH/CHOC.

**Regra de contenção:** CHoCH será classificado como **aviso/transição candidata**. Confirmação de uma nova tendência exige desenvolvimento subsequente definido no dossiê macro/micro; não classificar como reversão só pelo primeiro contra-rompimento.

### 4.4 MSS — Market Structure Shift

As fontes consultadas usam MSS de modo menos estável que BOS/CHoCH. Em algumas implementações, MSS é tratado como deslocamento/rompimento com maior força; em outras, sobrepõe-se a CHoCH ou a uma quebra de estrutura acompanhada de displacement. A PH-03.1 não adota equivalência automática.

**Tratamento:** `MSS` fica como rótulo variante a mapear em subetapas futuras ou em fontes específicas. Cada uso deverá declarar a definição, a sequência exigida e a diferença operacional em relação a CHoCH. Não importar a taxonomia ICT para SMC sem proveniência própria.

### 4.5 Liquidez; BSL e SSL

**Definição atribuída:** no vocabulário SMC, “liquidez” é frequentemente usada para indicar preços onde se presume que possam estar concentradas ordens condicionais, especialmente stops. Buy-side liquidity (BSL) é normalmente localizada acima de máximas; sell-side liquidity (SSL), abaixo de mínimas. EQH/EQL e extremos anteriores são tratados por praticantes como locais candidatos a acumulação de ordens. A própria fonte ressalva que as ordens não são visíveis no gráfico e os níveis são inferidos. [S1]

**Distinção obrigatória:** liquidez microestrutural em sentido técnico (capacidade de negociar, spread, profundidade, volume executado, impacto) não é sinônimo de “pool de stops” em SMC. Usar `pool inferido` para a segunda acepção e reservar “liquidez observada/medida” para dados verificáveis.

**Limite de inferência:** uma linha sobre máximas anteriores não demonstra que existam ali determinada quantidade de stops, ordens institucionais, stops de varejo ou intenção coordenada.

### 4.6 Equal Highs / Equal Lows (EQH/EQL)

**Definição atribuída:** duas ou mais máximas/mínimas em níveis próximos, com tolerância, potencialmente usados como referência de liquidez. Indicadores oferecem parâmetros de barras de confirmação e detecção. [S3]

**Proposta de pesquisa:** definir tolerância em ticks ou medida normalizada de volatilidade; definir quantidade e independência dos pivôs; registrar timeframe e janela; não inferir pool real de ordens. Tolerância não será universal entre BTC, índices e commodities.

### 4.7 Sweep / Raid / Failed Breakout

**Definição atribuída:** excursão temporária além de uma referência de máxima/mínima, seguida de retorno para dentro da faixa/nível, interpretada no vocabulário SMC como possível varredura de liquidez. Uma implementação educativa usa extremos recentes, excursionamento mínimo e fechamento de volta dentro da faixa; essa parametrização é própria daquele indicador, não universal. [S1]

**Distinções:**
- `sweep` no SMC é rótulo inferido sobre uma sequência de preço; `failed breakout` descreve de forma mais neutra uma tentativa que não se sustenta;
- `Spring` e `UT/UTAD` são termos de Wyckoff com pré-condições e contexto próprios; não são sinônimos automáticos de sweep;
- `inducement` não é sinônimo de sweep: pode ser descrito por algumas fontes como swing local que antecede/atrai atenção para uma zona, sem que exista uma varredura posterior obrigatória;
- um sweep não determina reversão; pode haver retorno e, depois, retomada da direção original.

**Operacionalização candidata:** escolher referência `R` antes do evento; registrar lado (acima/abaixo), excursão em ticks, tempo fora, maior extensão, fechamento/retorno dentro, horizonte máximo para retorno e aceitação posterior. Distinguir pelo menos: (a) wick ultrapassa e candle fecha dentro; (b) negócio ocorre além e preço retorna em janela posterior; (c) fecha fora e depois reentra; (d) permanece fora/aceita. Não agrupar essas variantes.

### 4.8 Inducement

**Definição atribuída:** fontes educativas descrevem inducement como um swing menor ou nível intermediário que pode atrair participantes/ordens antes de o preço alcançar uma zona principal (por exemplo, OB). Essa explicação é uma interpretação da sequência, não um observável direto de intenção. [S2]

**Status conceitual:** definição variável, sem limiar uniforme identificado. Não assumir que todo topo/fundo interno é inducement; não pressupor um agente “induzindo” participantes de forma deliberada.

**Tratamento nesta pesquisa:** um inducement em estado `CANDIDATO` é hipótese opcional. Requer critério pré-registrado de swing, posição relativa à zona-alvo e consequência observável. Não será pré-condição universal para BOS, CHoCH, OB, FVG ou sweep.

### 4.9 Displacement

**Definição operacional ampla:** deslocamento direcional relativamente forte, por vezes usado para distinguir um rompimento/impulso relevante de uma oscilação curta. Fontes SMC associam movimento forte a formação de OB e FVG, mas os limiares são variáveis. [S1][S2]

**Variáveis possíveis:** range do candle ou sequência; corpo/range; proporção do fechamento no extremo; deslocamento líquido; velocidade; comparação com ATR/range recente; ticks; volume negociado; quebra estrutural concomitante.

**Proposta:** não utilizar expressões como “forte”, “impulsivo” ou “deslocamento institucional” sem definição mensurável. Pré-registrar normalização adequada ao instrumento/contrato/sessão e testar sensibilidade dos limiares. Candles extensos também podem resultar de notícia, gap, mudança de sessão, baixa profundidade, rolagem ou feed; a amplitude não identifica por si só o participante.

### 4.10 Order Block (OB)

**Definição atribuída:** zona da última vela de direção oposta antes de um movimento direcional considerado forte (a variante de grupo de velas está `[NÃO VERIFICADO]` nas fontes consultadas). Uma abordagem exige que o movimento subsequente rompa um swing (BOS); há versões que usam a vela inteira (high-low) e versões que usam apenas o corpo (open-close). [S1]

**Variantes a preservar:**
- última vela contrária individual versus cluster;
- range total da vela versus corpo;
- exigir BOS, displacement, ambos ou apenas movimento forte;
- selecionar swing interno ou swing maior para o rompimento qualificador;
- primeira visita versus visitas repetidas;
- invalidação por wick atravessando a zona, negócio, fechamento além da borda oposta ou quebra estrutural;
- mitigação por toque, entrada parcial, 50%, atravessamento completo, ou uso do termo para zona já violada.

A Titan FX observa explicitamente que a terminologia `mitigation` é usada de maneiras diferentes por traders e indicadores; portanto, não interpretar a palavra sem a definição da fonte. [S1]

**Regra temporal:** a vela só pode ser marcada como OB qualificado depois de o deslocamento/BOS necessário ocorrer. Antes disso, o OB fica no estado `CANDIDATO`. Quando a zona é desenhada retroativamente a partir da vela anterior, o documento deve registrar o timestamp real em que a condição confirmadora se tornou conhecida.

**Limite de inferência:** o gráfico mostra a vela e a zona construída pelo analista; não demonstra que instituições abriram posições nela, que ordens remanescentes estejam à espera, nem que a região vá gerar suporte/resistência.

### 4.11 Fair Value Gap (FVG)

**Definição atribuída:** faixa entre a máxima da primeira vela e a mínima da terceira (bullish), ou entre a mínima da primeira e a máxima da terceira (bearish), quando os ranges das velas 1 e 3 não se sobrepõem após o deslocamento da vela central. [S1]

Com três candles consecutivos concluídos `C1`, `C2`, `C3` no mesmo timeframe:
- Bullish: `High(C1) < Low(C3)`; zona candidata `[High(C1), Low(C3)]`.
- Bearish: `Low(C1) > High(C3)`; zona candidata `[High(C3), Low(C1)]`.

O nome “fair value gap” não significa necessariamente que nenhum negócio tenha ocorrido em toda a zona: o candle central negociou através do movimento. É diferente de um gap clássico entre sessões/barras sem negociação naquele intervalo. A fonte também destaca que FVG pode não ser preenchido. [S1]

**Variantes:** mínimo de ticks/percentual/ATR; timeframe de formação; incluir apenas candle central com range/body acima de limite; FVG completo versus consequent encroachment/50%; mitigação parcial versus completa; invalidação por wick/close; uso de gaps aninhados e múltiplos timeframes.

**Proposta de pesquisa:** começar com a geometria de três velas concluídas e zona definida pelas desigualdades acima; medir largura, tempo de retorno, profundidade de preenchimento e consequência subsequente. Limiar adicional só poderá ser adotado com pré-registro e análise de sensibilidade. Não pressupor preenchimento, reversão ou “ineficiência obrigatoriamente corrigida”.

### 4.12 Retest, mitigation e breaker

`Retest` pode significar retorno do preço a um swing rompido, uma zona OB/FVG ou nível anteriormente atravessado. É preciso identificar o objeto testado e a regra de aceitação/rejeição.

`Mitigation` é semanticamente instável nas fontes consultadas: pode significar retorno/toque de OB ou zona já atravessada/inutilizada por uma implementação. Guardar a palavra original, mas codificar o evento com termos neutros: `zone_touched`, `zone_entered`, `50pct_reached`, `zone_fully_traversed`, `close_beyond_far_edge`.

`Breaker block` e termos vizinhos devem receber definição de fonte própria quando forem tratados na PH-03.3; não inferir que todo OB rompido automaticamente se tornou breaker nem introduzir regra por associação de nome.

### 4.13 Premium, Discount e Equilibrium

**Definição atribuída:** algumas apresentações de SMC dividem um dealing range selecionado pela metade; acima do ponto médio fica a região premium, abaixo discount e no meio equilibrium [S2]. Uma implementação descreve essas zonas como indicação de preço caro ou barato [S3]. A leitura depende de qual swing high/low delimita o range.

**Variantes que alteram a leitura:** âncoras do dealing range (swing externo, interno, último impulso, range de sessão, range semanal); uso do high-low total ou de limites ajustados; referência estática ou móvel; ponto médio simples ou outras formas de equilíbrio.

**Proposta:** exigir identificadores explícitos para as âncoras do range e timestamp de seleção. Sem âncoras reproduzíveis, registrar premium/discount como `INDETERMINADO`. Não concluir que discount significa compra vantajosa ou premium significa venda vantajosa sem contexto, risco e validação.

### 4.14 Fronteira com Power of Three (PO3/AMD)

**Descrição atribuída (fonte educacional):** S2 apresenta o `power of three` como três fases de uma sessão — accumulation (faixa estreita), manipulation (movimento falso que varre stops de um lado) e distribution (movimento principal no sentido oposto) — no contexto ICT, e afirma que a fase de manipulação é o liquidity sweep. A definição original da escola ICT é `[NÃO VERIFICADO]`; PO3/AMD pertence à PH-05.

**Tratamento:** esta pesquisa não adota a equivalência afirmada pela S2.
- Um sweep é um evento; PO3 é uma sequência de fases com referência temporal. Sweep observado não implica ciclo PO3, e lateralização não é automaticamente `accumulation`.
- `manipulation` é rótulo da fonte; não registra intenção observada.
- `Distribution` de PO3 não é `Distribution` de Wyckoff.
- Sweep, fase PO3 e Spring/UTAD atribuídos ao mesmo movimento compartilham um `underlying_observation_id` e não contam como confirmações independentes.

Relação provisória entre `sweep` (SMC) e `manipulation` (PO3): `SEMELHANÇA PARCIAL`, a revisar em PH-05 e PH-07.

---

## 5. Matriz de variantes que devem permanecer visíveis

| Dimensão | Variante A | Variante B / alternativas | Por que importa | Tratamento provisório |
|---|---|---|---|---|
| Pivot | Fractal com `L/R` barras | Zigzag, swing manual, pivô adaptativo | Muda quais níveis existem e quando são conhecidos. | Pré-registrar algoritmo e atraso de confirmação. |
| Break estrutural | Wick/negócio além do swing | Fechamento além do swing | Pode mudar o instante e a quantidade de BOS/CHoCH. | Armazenar ambos; selecionar variante por teste. |
| Swing de referência | Internal | Swing/external/protected | Muda sensibilidade e hierarquia. | Separar classes; não somar como votos independentes. |
| CHoCH | Primeiro contra-rompimento | Contra-rompimento + deslocamento/continuação | Altera aviso versus confirmação. | CHoCH inicial fica candidato/alerta. |
| Liquidez | Máximas/mínimas isoladas | EQH/EQL, sessão, dia/semana | Muda universo de níveis candidatos. | Identificar a origem do nível. |
| Sweep | Wick e fechamento de volta | Negócio fora e reentrada posterior | Critérios temporais distintos. | Campos separados e janela pré-definida. |
| Inducement | Não exigido | Swing pré-OB/pool intermediário | Definição subjetiva, risco de atribuir intenção. | Opcional; não é pré-condição universal. |
| Displacement | Amplitude visual | Threshold normalizado por volatilidade/ticks | “Forte” varia por ativo/sessão. | Sem limiar universal; pré-registro. |
| OB | Última vela contrária | Cluster de velas | Altera limites e número de zonas. | Preservar a variante da fonte. |
| OB range | Wick-high/low | Corpo open/close | Altera toque, reteste e invalidação. | Registrar limites de ambos se necessário. |
| Mitigation | Toque/retorno | 50%, full fill, close through | Mesmo rótulo pode indicar eventos opostos. | Codificar eventos neutros distintos. |
| FVG | Geometria 3 velas | Geometria + filtro de tamanho/impulso | Altera frequência e zonas retidas. | Base geométrica primeiro; filtros em testes separados. |
| FVG fill | Primeiro toque | 50%, total, fechamento dentro/através | “Preenchido” é variável, não propriedade binária única. | Medir profundidade e instante. |
| Premium/discount | Range swing externo | Range interno, último impulso ou sessão | Muda ponto médio e classificação espacial. | Registrar âncoras e tempo de seleção. |

## 6. Observável, inferência e hipótese: fronteira epistemológica

| Categoria | Exemplos | Como registrar |
|---|---|---|
| `[OBSERVAÇÃO]` | High/low/close, pivô conforme algoritmo, trade acima do nível, spread, volume executado, timestamp, book visível. | Dados, instrumento, venue/feed, timeframe, unidade e carimbo temporal. |
| `[RÓTULO_SMC]` | BOS, CHoCH, BSL/SSL, sweep, inducement, OB, FVG, mitigation. | Fonte/implementação e regra exata que atribuiu o rótulo. |
| `[INFERÊNCIA]` | “Há stops acima da máxima”; “grande participante acumulou no OB”; “o preço foi buscar liquidez”. | Expressar como interpretação e listar explicações alternativas. |
| `[HIPÓTESE]` | Depois do sweep + CHoCH, aumenta a frequência de reversão; primeira visita ao OB reage mais que visitas posteriores. | Variáveis, universo, janela, comparação, refutação e plano de teste. |
| `[RESULTADO_TESTADO]` | Frequência/retorno observados sob regra pré-registrada em amostra especificada. | Só preencher após execução real com dados, custos e validação apropriada. |
| `[NÃO_VERIFICADO]` | Intenção, identidade, ordens ocultas, stops não exibidos, edge, transferibilidade. | Manter explicitamente desconhecido até evidência apropriada. |

A existência de stop-loss clustering foi documentada em pesquisa de alta frequência de câmbio OTC por Osler (Federal Reserve Bank of New York Staff Report 150, julho de 2002), que encontrou movimentos mais rápidos em níveis nos quais stops haviam sido documentados. Esses agrupamentos estão junto a **números redondos** (terminações 00/50), não a máximas/mínimas de swing; os dados são cotações minuto a minuto de três pares de moedas, de janeiro de 1996 a abril de 1998; e o próprio estudo ressalva que a análise estatística não prova causalidade (p. 3 e 5). Isso oferece evidência contextual de que ordens stop podem contribuir para cascatas em **aquele conjunto de dados de FX**; não demonstra que cada máxima/mínima de CME BTC, NQ, ES, GC, SI ou ICE Brent contenha stops, não prova intenção deliberada e não valida as regras SMC. [S4]

Há uma ressalva microestrutural importante para os futuros CME: a CME explica que uma stop order aceita não entra imediatamente no book; ela é ativada por uma negociação ao preço de disparo, e só então se torna stop-limit no livro ou stop com proteção em formato de ordem de mercado. Portanto, um book público antes do gatilho não precisa mostrar todos os stops que os praticantes imaginam agrupados num nível. Esta descrição é específica aos tipos de ordem CME documentados, não uma regra para todas as venues. [S5]

## 7. Proposta de operacionalização-base para pesquisas posteriores

A proposta abaixo é uma **baseline de mensuração**, não uma recomendação de trading nem uma regra oficial SMC. Seu objetivo é permitir comparar variantes sem look-ahead.

1. **Congelar a referência:** cada swing/nível recebe `reference_id`, tipo, timeframe, regra de detecção, confirmação disponível e timestamp em que se tornou conhecido.
2. **Guardar múltiplas definições:** wick-cross e close-beyond, pivô curto e longo, body-OB e full-range OB devem poder coexistir como colunas/famílias diferentes, sem fundir resultados.
3. **Estados de evento (DOC-COMMON-03):** `CANDIDATO → EM_FORMACAO → CONFIRMADO / NAO_CONFIRMADO`; `CONFIRMADO` pode passar a `INVALIDADO`; permitir `INDETERMINADO` quando o feed, OHLC ou sequência intrabar não permitem classificar.
4. **Registrar cronologia:** `event_start_ts`, `confirmation_ts`, `zone_created_ts`, `first_return_ts`, `invalidation_ts` e o último dado conhecido na decisão. Nunca datar um OB/FVG antes de sua formação/qualificação estar concluída.
5. **Separar evento de interpretação:** um retorno à região de um OB é `zone_return`; chamar de mitigação só se a fonte e o estudo definirem isso.
6. **Não exigir toda a cadeia:** inducement, sweep, OB e FVG não são requisitos universais uns dos outros. Ausência deve ser registrada, não preenchida por narrativa posterior.
7. **Medir consequência em horizonte pré-definido:** reação, continuação, rompimento, retorno, invalidação e excursionamento adverso/favorável são resultados; não equivalem a confirmação retroativa da intenção.
8. **Manter o denominador:** registrar também níveis/eventos que falharam, não foram tocados ou não tiveram consequência. Selecionar somente desenhos que “funcionaram” criaria viés retrospectivo.

### 7.1 Identidade da observação e anti-double-counting

Um mesmo movimento pode: ultrapassar uma máxima, ser rotulado sweep, fechar de volta, quebrar estrutura interna, gerar CHoCH, produzir displacement, deixar FVG e fazer surgir um OB. Isso pode ser uma sequência útil de descrições, mas não representa automaticamente sete confirmações independentes.

Campos mínimos:
- `underlying_observation_id`: movimento/evento subjacente;
- `reference_id`: nível de referência;
- `event_id`: classificação específica;
- `parent_event_id` e `derived_from_observation_ids`: dependência;
- `source_label` e `operationalization_id`;
- `timeframe_id`, `venue`, `contract`, `feed_id`.

O exemplo didático da Traders MBA mostra explicitamente como um mesmo trecho sintético pode satisfazer uma regra de sweep e depois uma quebra estrutural; contar ambos como sinais independentes inflaria a evidência. Trata-se de exemplo lógico, não de resultado de mercado. [S6]

## 8. Macro, lateralizações e estados de espera: compromissos para PH-03.2

PH-03.1 não conclui a análise macro. Ainda assim, o modelo SMC precisa evitar que um marcador micro isolado crie direção quando o estado maior não está resolvido. A etapa PH-03.2 deverá verificar, sem forçar vocabulário de outra escola:

- estrutura externa versus interna e a hierarquia entre swings;
- tendência versus range/dealing range;
- limites, âncoras e equilíbrio do range;
- pool externo versus referências internas;
- localização do preço (borda superior, centro/equilíbrio, borda inferior, fora/indeterminado);
- range bounce repetido versus rejeição pontual;
- compressão/coil, triângulo, canal, consolidação pós-impulso, broadening, ranges aninhados e chop;
- tentativa de rompimento, aceitação, rejeição e reentrada.

Estados de espera já definidos na gramática comum devem continuar disponíveis: `AGUARDAR_MACRO`, `AGUARDAR_LOCALIZACAO`, `AGUARDAR_BORDA`, `AGUARDAR_RESOLUCAO`, `AGUARDAR_RETESTE` e `SEM_LEITURA_OPERACIONAL`. A micro deverá ser bloqueada ou não classificada quando a localização estiver no centro de um range sem vantagem, houver chop sem swings reproduzíveis, compressão sem resolução, rompimento sem critério de aceitação, conflito não resolvido ou dados insuficientes. Se a literatura SMC consultada não definir um caso, registrar `NÃO DEFINIDO`; não importar uma regra Wyckoff ou ICT.

## 9. Implicações específicas para dados de futuros

A estrutura conceitual não elimina a necessidade de identificar o contrato e a fonte de dados.

- **Contrato/venue:** registrar contrato cheio ou micro separadamente (BTC/MBT, NQ/MNQ, ES/MES, GC/MGC, SI/SIL), mês de vencimento e venue. Não somar automaticamente volume, depth ou eventos do contrato cheio e micro.
- **Futuros datados:** preços e volumes pertencem a contratos com vencimento; documentar roll, settlement, calendário, sessão, manutenção e eventuais gaps. Não tratar continuous series ajustada como se fosse sequência de negócios executáveis de um único contrato.
- **Brent:** distinguir futuro ICE Brent B de assessments/benchmarks físicos e de feeds OTC/CFD. A análise de stop cluster ou swing em avaliação externa não equivale à liquidez executável do contrato ICE.
- **Volume:** especificar volume de negócios do contrato, volume consolidado, delta/agressão, open interest ou proxy. Não chamar essas medidas genericamente de “liquidez institucional”.
- **Order book:** especificar MBP/MBO, profundidade, cobertura, atualização e latência. Stops ainda não ativados podem não aparecer no book CME, conforme a regra de ordem documentada pela bolsa. [S5]
- **BTC:** não misturar CME BTC/MBT com perpétuos de uma exchange cripto; venue, calendário, funding, tick, multiplicador e microestrutura são diferentes. A pesquisa atual não inclui perpétuos como se fossem intercambiáveis.
- **Timeframes:** manter timezone, sessão de origem, regra de construção de candles e fechamento. Uma barra agregada de outra sessão/feed pode mudar pivôs, FVG, OB e timestamp de confirmação.

Os detalhes específicos por família instrumental e a transferibilidade serão tratados principalmente em PH-03.7. Este documento não afirma que os mesmos parâmetros SMC funcionam igualmente nos seis futuros.

## 10. Fontes: proveniência, qualidade e limitações

Nível segundo o protocolo comum v3.1, §5.3. “Trecho” indica a seção ou página conferida em 2026-12-25; fontes educacionais e de implementação não sustentam eficácia.

| ID | Fonte | Nível | Trecho localizado | O que sustenta | Limitações |
|---|---|---|---|---|---|
| S1 | Titan FX Research, “Smart Money Concepts (SMC) Explained: Order Blocks, Fair Value Gaps and Liquidity Sweeps”. https://research.titanfx.com/technical-analysis/candlestick-chart/what-is-smart-money-concepts | `EDUCACIONAL` (broker) | §1 (ausência de definição formal; inferência a partir do preço); §2 (BOS/CHoCH; wick × close); §3 (OB; vela inteira × corpo; BOS; invalidação; mitigation ambígua); §4 (FVG); §5 (BSL/SSL; sweep); §7 (defaults do indicador: 3 velas; 20 barras; 1,0 pip); §8 (limitações) | Vocabulário, variantes e um exemplo de parametrização. | Não é norma nem estudo; parte descreve indicador próprio com defaults de FX. |
| S2 | KCM Trade Academy, “Smart Money Concepts (SMC): A Beginner’s Guide to ICT Trading Terms” (atualização exibida: 2026-10-27). https://academy.kcmtrade.com/guides/smart-money-concepts | `EDUCACIONAL` (broker) | “What are smart money concepts?” (rótulos informais); “What is the difference between SMC and ICT trading?” e “What is an ICT trading strategy?” (PO3); “What are the core smart money concepts?” (BOS/CHoCH, liquidez, inducement); “What are premium and discount zones?” (50%) | Uso do vocabulário e variação entre educadores. | Promocional; aproxima SMC de ICT e equipara manipulation a sweep, o que este documento não adota. |
| S3 | LuxAlgo, “Smart Money Concepts (SMC)” (publicação exibida: 2022-10-11). https://www.luxalgo.com/library/indicator/smart-money-concepts-smc/ | `EDUCACIONAL` (implementação) | Descrição; “How to Trade…” (BOS/CHoCH, internal × swing, OB, EQH/EQL, caro/barato); “Settings” (barras de confirmação de EQH/EQL; threshold e timeframe de FVG) | Que uma implementação parametriza esses rótulos. | Página de produto; não informa valores de tolerância/threshold nem a divisão em 50%. |
| S4 | C. L. Osler, *Stop-Loss Orders and Price Cascades in Currency Markets*, FRBNY Staff Report 150 (série: julho/2002; capa do PDF: junho/2002). https://www.newyorkfed.org/research/staff_reports/sr150 | `ESTUDO_EMPIRICO` | Resumo (p. 1); p. 3 (números redondos; pares DEM, JPY, GBP; 1996-01 a 1998-04); p. 5 (causalidade não provada) | Movimentos mais rápidos perto de agrupamentos de stops documentados na amostra. | FX OTC; agrupamento em números redondos, não em swings; não testa SMC; não transfere para CME/ICE. |
| S5 | CME Group, “Futures Order Types” (publicação exibida: 2018-10-24). https://www.cmegroup.com/education/courses/futures-trading-mechanics-and-regulation/futures-order-types | `BOLSA_REGULADOR` (curso da bolsa, não é o rulebook) | Seção “Stop Order” (stop aceita não entra no book; ativação por negócio; stop-limit × stop com proteção) | Ativação de stop orders no CME Globex. | Material didático; para um contrato específico, conferir rulebook e broker. Não trata de outras venues. |
| S6 | S. Kotecha, Traders MBA, “Smart Money Concepts (SMC) Explained: Market Structure, Liquidity and Chart Zones”. https://traders.mba/education/smart-money-concepts-smc-trading-explained/ | `EDUCACIONAL` | “The main SMC concepts”; “Worked sequence from a chart” (dependência entre eventos); “Displacement…”; “A reproducible SMC research process” | Regras explícitas e exemplo de double-counting. | Exemplo fictício; sem validação de desempenho. |

A fonte S7 da v1.0 (Inter Invest) foi retirada: não era citada no corpo e a URL retornou HTTP 404 em 2026-12-25.

Não verificados: variante de OB por grupo de velas; definição original ICT de PO3.

### 10.1 Síntese sobre força das evidências

- As fontes educativas dão suporte à existência e ao uso corrente de um vocabulário semelhante, mas divergem sobre regras de marcação.
- A documentação do LuxAlgo demonstra que uma implementação real parametriza internal/swing, confirmação de EQH/EQL, timeframe e thresholds de FVG; ela não torna esses parâmetros universais. [S3]
- A literatura de stops em FX fornece mecanismo possível para movimentos em níveis com stops documentados naquele mercado, mas não valida o mapa de liquidez inferido por SMC nos futuros deste projeto. [S4]
- A documentação de tipo de ordem CME afeta a interpretação de livro: stops não ativados podem não estar visíveis no book. [S5]
- As fontes revisadas nesta etapa não fornecem demonstração empírica de edge de um modelo unificado SMC nos futuros CME BTC/MBT, NQ/MNQ, ES/MES, GC/MGC, SI/SIL ou ICE Brent B.

## 11. Hipóteses falsificáveis para subetapas posteriores

As hipóteses abaixo são propostas; nenhuma foi testada nesta entrega.

| ID | Hipótese | Variáveis | Condição de refutação | Dependência |
|---|---|---|---|---|
| H-SMC-001 | Fechamento além de pivô confirmado separa continuidades mais persistentes de excursões apenas por wick, em determinado horizonte. | wick/close, pivô, retorno, horizon, instrument/contract/session. | Ausência de diferença reproduzível ou resultado inverso após custos/robustez. | PH-03.2/03.3, PH-11. |
| H-SMC-002 | Sweep definido por excursão + reentrada tem distribuição de consequências diferente de breakout aceito. | referência, excursion ticks, return window, close outside/inside, acceptance. | Distribuições não se distinguem de modo estável. | PH-03.3/03.6, PH-11. |
| H-SMC-003 | OB qualificado por displacement + BOS tem comportamento distinto de última vela contrária sem quebra estrutural. | OB boundaries, impulse, BOS, first return, retest count, invalidation. | Nenhuma diferença robusta após pré-registro e custos. | PH-03.3/03.5, PH-11. |
| H-SMC-004 | FVG com largura/volatilidade mínima pré-definida apresenta perfil de retorno diferente de gaps geométricos abaixo do threshold. | gap width, ATR/ticks, timeframe, fill depth, post-return excursion. | Relação ausente, instável ou dependente de ajuste posterior. | PH-03.3/03.7, PH-11. |
| H-SMC-005 | Primeira visita a OB/FVG difere de visitas posteriores na consequência medida. | visit_number, zone age, touch depth, return horizon, context. | Não há diferença ou direção varia sem estabilidade. | PH-03.3, PH-11. |
| H-SMC-006 | A inclusão de inducement acrescenta informação independente além de swing/pool/sweep e estrutura. | inducement rule, underlying_observation_id, incremental predictive value. | Informação totalmente redundante ou inexistente fora da amostra. | PH-03.3/03.4 e anti-double-counting. |

## 12. Limitações e casos `INDETERMINADO`

Manter `INDETERMINADO` quando:
- o swing de referência só pode ser escolhido retrospectivamente;
- o timeframe/bar ainda está aberto ou seu high/low/close final não era conhecido;
- a definição de BOS/CHoCH (wick, negócio, close; internal/swing) não foi declarada;
- há gap, feed incompleto, timestamp desalinhado, latência ou roll que altera a leitura;
- uma vela OHLC não revela a ordem intrabar dos eventos necessários;
- o candidato OB não teve confirmação posterior suficiente;
- FVG é identificado por indicador sem regra/threshold conhecido;
- o range/dealing range para premium/discount não tem âncoras reproduzíveis;
- a interpretação exige supor ordens ocultas, participantes específicos ou intenção;
- sweep/raid e failed breakout não podem ser separados por critérios previamente definidos;
- um mesmo movimento produz vários rótulos dependentes e não há identidade subjacente confiável.

**Falsos positivos previsíveis:** wick isolado além de swing; breakout aceito chamado de sweep; candle oposto comum chamado OB apenas porque o preço subiu depois; pivô desenhado retroativamente; qualquer não sobreposição de candles chamada de FVG sem considerar tick/size/threshold; zona preenchida reinterpretada como “mitigada” após observar o resultado; qualquer máxima semelhante chamada de pool de stops; qualquer contra-rompimento chamado reversão.

## 13. Estado dos testes e critérios de aceite desta etapa

| Teste | Resultado desta entrega | Evidência/limite |
|---|---|---|
| T-SCH-001 — modelo operacional e terminologia | `PASS DOCUMENTAL` | Este documento tem modelo operacional, definições atribuídas, fontes, variantes, observáveis e limites. Não inclui história/biografia. Pass documental, não validação de mercado. |
| T-MET-001 — conceitos não equivalentes automaticamente | `PASS DOCUMENTAL` | Sweep, inducement, Spring e UTAD (§4.7) e PO3 (§4.14) são distinguidos; a equivalência afirmada pela S2 não é adotada. |
| T-EPI-001/002/003/004 — epistemologia e fontes | `PASS DOCUMENTAL` no escopo deste artefato | Fontes secundárias/implementação/estudo empírico estão tipadas; limites de transferência expressos; nenhuma hipótese foi chamada de resultado. Itens `[NÃO VERIFICADO]` listados em §10. |
| T-SCH-004 — ponte macro→micro | `NOT RUN` | Depende de `DOC-SMC-03` / PH-03.4. |
| T-SCH-010 — lateralizações, espera e bloqueio no dossiê completo | `NOT RUN / PARCIAL` | PH-03.1 identifica o requisito; avaliação específica SMC macro/micro será feita em PH-03.2/03.2A/03.3 e revisão PH-03.9. Não é PASS do dossiê. |
| Replay/backtest/OOS/custos/edge | `NOT RUN` | Nenhum dado de mercado ou amostra histórica real foi analisado/testado nesta etapa. |

**Limite de saída:** PH-03.1 está documentalmente concluída para revisão; PH-03 como um todo permanece `IN_PROGRESS`. Este documento não libera PH-03.2 sem revisão/homologação do DOC-SMC-00 v1.1.

## 14. Checklist de revisão

- [x] SMC descrito como família informal de conceitos, sem autoridade única presumida.
- [x] História, biografia e cronologia excluídas.
- [x] Observação, rótulo, inferência, hipótese e resultado testado separados.
- [x] BOS/CHoCH, pivô e internal/swing structure com variantes explícitas.
- [x] Liquidez inferida separada de liquidez microestrutural observável.
- [x] Sweep separado de inducement, Spring e UTAD.
- [x] OB, FVG e mitigation com limites/variantes documentados.
- [x] Look-ahead e timestamps de confirmação endereçados.
- [x] Anti-double-counting pela observação subjacente incluído.
- [x] Futuros do universo permitido delimitados; perpétuos separados.
- [x] Fontes e limites de transferência rastreáveis.
- [x] Testes dependentes de etapas futuras mantidos `NOT RUN`.
- [ ] Homologação explícita do usuário deste documento v1.1.

## 15. Referências cruzadas e próximo passo

- `DOC-COMMON-01` — protocolo de pesquisa macro/micro e taxonomia comum.
- `DOC-COMMON-02` — template de dossiê operacional de escola.
- `DOC-COMMON-03` — template de evento/taxonomia.
- `DOC-COMMON-04` — template de setup e invalidação.
- `DOC-WYCKOFF-00` a `DOC-WYCKOFF-07` — dossiê individual Wyckoff aprovado como pacote PH-02; referência de processo, não autoridade para redefinir conceitos SMC.
- `DOC-SMC-01` a `DOC-SMC-07` — etapas futuras ainda não produzidas.

**Próximo passo único:** revisão e homologação explícita do usuário sobre `DOC-SMC-00 v1.1`. Após aprovação, iniciar `PH-03.2 — Macro SMC`, preservando variantes e critérios pré-registráveis.

---

## Referências externas

[S1] Titan FX Research, *Smart Money Concepts (SMC): Order Blocks, FVG & Liquidity*, https://research.titanfx.com/technical-analysis/candlestick-chart/what-is-smart-money-concepts — definições e limitações de BOS/CHoCH, OB, FVG, liquidez/sweep, tratamento da ambiguidade de mitigation e limites de leitura institucional; acesso em 2026-12-25.

[S2] KCM Trade Academy, *Smart Money Concepts (SMC): A Beginner’s Guide to ICT Trading Terms*, https://academy.kcmtrade.com/guides/smart-money-concepts — informalidade dos rótulos, variação entre educadores, exemplo de inducement; última atualização exibida em 2026-10-27; acesso em 2026-12-25. Fonte usada apenas para definições de termos comuns, sem fundir SMC e ICT.

[S3] LuxAlgo, *Smart Money Concepts (SMC)*, https://www.luxalgo.com/library/indicator/smart-money-concepts-smc/ — documentação de uma implementação comercial; publicação da ficha indicada em 2022-10-11; acesso em 2026-12-25.

[S4] Carol L. Osler, *Stop-Loss Orders and Price Cascades in Currency Markets*, Federal Reserve Bank of New York Staff Report No. 150, July 2002, https://www.newyorkfed.org/research/staff_reports/sr150 — dados de FX; escopo não transferível automaticamente para os futuros desta pesquisa.

[S5] CME Group, *Futures Order Types*, https://www.cmegroup.com/education/courses/futures-trading-mechanics-and-regulation/futures-order-types — regra de ativação de stop orders CME; acesso em 2026-12-25.

[S6] Traders MBA, *Smart Money Concepts (SMC) Explained: Market Structure, Liquidity and Chart Zones*, https://traders.mba/education/smart-money-concepts-smc-trading-explained/ — vocabulário observável e exemplo lógico sintético de dependência entre eventos; acesso em 2026-12-25.
