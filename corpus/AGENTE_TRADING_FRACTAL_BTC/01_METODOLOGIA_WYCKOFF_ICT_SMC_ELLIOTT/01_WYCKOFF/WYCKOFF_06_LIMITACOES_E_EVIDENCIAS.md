---
document_id: DOC-WYCKOFF-06
project: AGENTE_TRADING_FRACTAL_BTC
phase_id: PH-02
subphase_id: PH-02.7
version: 1.0
created_at: 2026-12-25
status: READY_FOR_REVIEW
epistemic_status: EXTERNAL_EXCHANGE_FACTS_WITH_OPERATIONAL_INFERENCES_AND_UNTESTED_HYPOTHESES
owner: ChatGPT research
purpose: Avaliar limitações, evidências e transferibilidade operacional do modelo Wyckoff exclusivamente em instrumentos do segmento de futuros, cobrindo Bitcoin, NASDAQ-100, ouro (referência XAU), S&P 500, petróleo Brent e prata (referência XAG), sem produzir setup, regra de execução ou alegação de edge.
dependencies: [DOC-WYCKOFF-00 v1.0, DOC-WYCKOFF-01 v1.0, DOC-WYCKOFF-02 v1.0, DOC-WYCKOFF-03 v1.0, DOC-WYCKOFF-04 v1.0, DOC-WYCKOFF-05 v1.0, DOC-COMMON-01 v3.0, DOC-COMMON-02 v3.0, DOC-COMMON-03 v3.0, DOC-COMMON-04 v3.0]
required_inputs: [PROTOCOLO_DE_PESQUISA_MACRO_MICRO.md v3.0, TEMPLATE_DOSSIE_ESCOLA.md v3.0, TEMPLATE_EVENTO_E_TAXONOMIA.md v3.0, TEMPLATE_SETUP_E_INVALIDACAO.md v3.0, DOC-WYCKOFF-00 a DOC-WYCKOFF-05]
not_consulted_by_design: [SOT/Bot repositories and internal files, REGISTRO_OFICIAL_REPOSITORIOS_REFERENCIA.md, DOSSIE_INICIAL_CONCILIACAO_WYCKOFF_PO3_ICT_COM_SOT.md, GPT_CLOUD_CODE_RECOMMENDATION_HANDOFF_PROTOCOL_RHP.md]
next_step: PH-02.7 review/adversarial checklist; then PH-02.8 only after the applicable gate and explicit authorization.
---

# WYCKOFF 06 — LIMITAÇÕES E EVIDÊNCIAS MULTIMERCADO (FUTUROS)

## 1. Resultado executivo

A gramática Wyckoff de contexto, Trading Range, oferta/demanda, esforço/resultado, teste, aceitação/rejeição e transição de regime pode ser pesquisada em futuros. Entretanto, a observação não é diretamente intercambiável entre contratos. Para que o rótulo de um evento seja utilizável, a análise precisa fixar **bolsa/venue, produto, mês de vencimento, sessão, feed e regra de rolagem**.

A decisão operacional mais recente do usuário restringe este dossiê a **instrumentos do segmento de futuros**. Assim:

- **Dentro do escopo:** futuros listados/negociados em bolsa e, no caso de Bitcoin, contratos futuros datados. Um produto perpétuo oferecido na seção “Futures” de uma exchange cripto só pode entrar como subclasse separada, identificada como perpétuo/swap, com venue, funding e regras próprias; não será tratado como futuro datado.
- **Fora do escopo operacional:** spot, ações/ETFs à vista, índices à vista como instrumento de execução, CFDs, cotações OTC e volumes agregados desses mercados.
- Referências como XAU, XAG, NDX e SPX aparecem apenas para identificar o mercado de referência do contrato. Não são fonte substituta de volume, livro de ofertas ou execução do futuro.
- Para BTC CME, o BRR usado na liquidação é uma referência calculada a partir de mercados spot; isso é uma característica do mecanismo de liquidação, não uma autorização para substituir o futuro CME por spot na análise de execução.

**Conclusão principal:** conceitos Wyckoff são hipóteses de leitura, não evidência de intenção institucional. A centralização do livro de ordens de um contrato futuro melhora a proveniência do volume negociado naquele contrato/venue, mas não revela todos os participantes, ordens ocultas, posições fora da bolsa ou intenção dos agentes.

## 2. Classes epistemológicas utilizadas

| Classe | Significado neste documento |
|---|---|
| FATO DE BOLSA | Especificação, horário, unidade, liquidação ou regra publicada pelo CME Group/ICE. |
| INFERÊNCIA OPERACIONAL | Consequência plausível da mecânica do contrato para leitura de preço, volume, sessão ou eventos Wyckoff. |
| HIPÓTESE NÃO TESTADA | Relação que precisa de replay/backtest/dados adequados antes de ser aceita. |
| NÃO EVIDENCIADO | Alegação que não pode ser feita a partir das fontes consultadas, por exemplo, “instituições acumularam” apenas porque houve um Spring com volume. |

Os fatos de bolsa abaixo foram consultados em fontes oficiais em 25-12-2026. Especificações e horários podem ser alterados pelas bolsas; antes de qualquer estudo por data, usar a versão vigente da página/circular do contrato.

## 3. Universo de futuros e identidade dos contratos

### 3.1 Matriz dos seis mercados

| Mercado de referência | Contrato futuro principal | Contrato menor (quando aplicável) | Unidade/multiplicador publicado | Liquidação e característica crítica |
|---|---|---|---|---|
| Bitcoin | CME Bitcoin Futures — BTC | CME Micro Bitcoin Futures — MBT | BTC: 5 BTC; MBT: 0,10 BTC; cotação em USD por BTC | Financeira, vinculada ao CME CF Bitcoin Reference Rate (BRR); calendário e horários próprios de cripto. [SRC-01, SRC-02, SRC-03] |
| NASDAQ-100 | CME E-mini Nasdaq-100 — NQ | CME Micro E-mini Nasdaq-100 — MNQ | NQ: US$ 20 × índice; MNQ: US$ 2 × índice | Financeira; contratos trimestrais; último dia de negociação e settlement por regra CME. [SRC-04, SRC-05, SRC-12] |
| Ouro (referência XAU) | COMEX Gold — GC | COMEX Micro Gold — MGC | GC: 100 troy oz; MGC: 10 troy oz; USD por troy oz | Entregável/fisicamente liquidável; datas de aviso/entrega e último negócio importam. [SRC-06, SRC-07] |
| S&P 500 | CME E-mini S&P 500 — ES | CME Micro E-mini S&P 500 — MES | ES: US$ 50 × índice; MES: US$ 5 × índice | Financeira; contratos trimestrais; settlement final por Special Opening Quotation (SOQ). [SRC-08, SRC-09, SRC-12] |
| Petróleo Brent | ICE Brent Crude Futures — B (código lógico BRN em algumas telas) | Não presumir microcontrato equivalente | 1.000 barris; USD/barril; variação mínima de US$ 0,01/barril (= US$ 10 por contrato) | Contrato baseado em EFP, com opção de cash settlement contra ICE Brent Index; vencimento ocorre antes do mês de entrega. [SRC-10, SRC-11] |
| Prata (referência XAG) | COMEX Silver — SI | COMEX Micro Silver — SIL | SI: 5.000 troy oz; SIL: 1.000 troy oz; USD por troy oz | Entregável/fisicamente liquidável; calendário de vencimentos e regras de entrega próprios. [SRC-13, SRC-14] |

**Não confundir tamanho do contrato com liquidez.** NQ e MNQ, ES e MES, GC e MGC, SI e SIL, BTC e MBT são produtos/símbolos distintos. Cada contrato tem seu próprio livro, fluxo, spread, profundidade, volume e composição de participantes. Não somar volume entre os tamanhos como se fosse uma única série sem conversão, regra explícita e validação.

### 3.2 Convenção de identificação obrigatória

Toda amostra deve guardar, no mínimo:

`exchange/venue + root symbol + delivery month + delivery year + contract type + trading date + session + timestamp timezone + data vendor/feed`.

Exemplo conceitual: `CME Globex / NQ / Mar-2027 / dated future / trade date / ETH ou RTH / America-Chicago / feed identificado`.

Um ticker contínuo de plataforma, como `NQ1!`, `ES1!`, `GC1!`, `SI1!` ou equivalente, não identifica sozinho qual contrato físico foi negociado em cada candle. O ticker contínuo deve ser acompanhado da regra de composição/rolagem e do contrato real por trás da barra.

## 4. Sessões, pausas, feriados e tempo

### 4.1 Horários normais publicados

| Grupo | Sessão publicada pela bolsa | Consequência para a leitura |
|---|---|---|
| NQ/MNQ e ES/MES (CME Globex) | Em regra, domingo 18:00 ET até sexta 17:00 ET, com pausa diária 17:00–18:00 ET. A página do produto também apresenta os equivalentes em CT. | Separar overnight de períodos de maior participação ligada à sessão regular das ações dos EUA. A abertura/fechamento do mercado à vista pode concentrar volume e volatilidade, mas o instrumento analisado continua sendo o futuro. [SRC-04, SRC-05, SRC-08, SRC-09] |
| GC/MGC e SI/SIL (CME Globex) | Em regra, domingo–sexta, 18:00–17:00 ET, com pausa diária de 60 minutos iniciada às 17:00 ET; a bolsa também publica CT. | Registrar a sessão em que o volume ocorreu e não comparar automaticamente a sessão asiática, europeia e norte-americana. [SRC-06, SRC-07, SRC-13, SRC-14] |
| BTC/MBT (CME Globex) | Especificações atuais indicam 24/7, exceto manutenção: sábado 02:00–04:00 CT e segunda–sexta 16:00–16:02 CT. | Não impor um “fechamento diário” igual ao dos futuros tradicionais; distinguir manutenção, trade date, referência de settlement e atividade de fim de semana. [SRC-01, SRC-02] |
| Brent B (ICE Futures Europe) | A ICE publica janelas em horário local de Nova York, Londres e Singapura; a janela London exibida é 01:00–23:00, com pre-open e abertura de domingo específicos. A ICE alerta que o horário equivalente muda com diferenças de DST entre EUA e Reino Unido. | Guardar sempre horário local de bolsa e timezone. Não converter por offset fixo para Mato Grosso do Sul sem considerar a data e as mudanças de horário de verão das praças envolvidas. [SRC-10, SRC-11] |

Horários acima são referências normais, não garantia de abertura/negociação em feriados ou sessões especiais. A página oficial do CME publica calendário separado para cada ano e alerta que a programação pode mudar e ser finalizada próximo ao feriado. A ICE igualmente publica avisos/circulares próprios. Logo, o calendário tem de ser anexado à amostra; não interpolar candles em períodos fechados. [SRC-15]

### 4.2 NASDAQ cash session não é a sessão do NQ

A Nasdaq anunciou que o mercado de ações passaria a 23/5 a partir de 06-12-2026, com nova janela noturna e uma pausa diária. Isso é informação contextual sobre o mercado de ações subjacente e pode alterar sobreposição/participação, mas **não substitui a tabela oficial de horários do futuro NQ/MNQ na CME Globex**. A série NQ continua sendo a série do contrato futuro e deve usar as regras da CME. [SRC-16, SRC-04, SRC-05]

### 4.3 Gaps e transições de sessão

No futuro, um gap pode ser:

- movimento ocorrido durante uma pausa em que o contrato não negociou;
- repricing na reabertura após notícia, evento macro ou mudança de risco;
- diferença entre o último preço negociado e a primeira negociação após manutenção/feriado;
- artefato de feed, candle ou stitching de contratos diferentes.

Não classificar automaticamente gap como imbalance, Spring, UTAD ou esforço/demanda. Primeiro confirmar se os timestamps, o contrato e a sessão são contínuos e se o período estava aberto.

## 5. Microestrutura, volume e proveniência dos dados

### 5.1 Centralização por contrato e venue

Futuros listados concentram a negociação do contrato específico na bolsa/venue onde ele está listado e liquidado. Isso permite relacionar o volume transacionado e o livro público a esse contrato/venue. Não significa que exista um único livro global para “ouro”, “prata”, “Brent”, “NASDAQ” ou “Bitcoin”: contratos de bolsas diferentes e produtos de tamanhos diferentes têm livros separados.

Para CME, o feed Market by Order (MBO) apresenta profundidade completa e informação por ordem/posição na fila; Market by Price (MBP) agrega quantidades por nível e limita a visualização a até 10 níveis. Uma captura MBP não permite reconstruir com a mesma precisão a fila individual nem o tamanho de cada ordem. Não afirmar que o DOM exibido por uma plataforma é “todo o mercado” sem verificar produto, profundidade, feed e venue. [SRC-17]

### 5.2 O que o volume de futuros permite e não permite

**Permite, com dados corretos:** medir contratos negociados no produto/mês de vencimento; observar volume e open interest publicados; comparar atividade por sessão; avaliar esforço/resultado como hipótese; verificar mudanças de participação entre contrato corrente e próximo vencimento.

**Não permite sozinho:** identificar o titular de cada posição; saber se uma instituição acumulou/distribuiu; inferir intenção de ordens não exibidas; observar integralmente posições OTC, opções, cash equities, swaps, spreads de outras bolsas ou hedge fora daquele livro; concluir que volume comprador/vendedor equivale a fluxo direcional líquido sem método de classificação.

Volume negociado e open interest são variáveis diferentes. Volume conta contratos transacionados no período; open interest representa contratos ainda abertos segundo a metodologia da bolsa. Uma leitura Wyckoff que use ambos deve registrar explicitamente a fonte, o horário e a diferença entre as duas medidas.

### 5.3 Feed, timestamp e barra

Requisitos mínimos do feed:

1. identificar se o dado é exchange-native, redistribuído, atrasado ou sintético;
2. preservar horário do evento e horário de recepção quando disponíveis;
3. normalizar timezone sem apagar o timezone original da bolsa;
4. identificar negócios cancelados/corrigidos, condições especiais e agregações;
5. diferenciar bid/ask, negócio executado, volume total, delta estimado e profundidade;
6. registrar se o candle é construído a partir de negócios, intervalos ou dados comprimidos;
7. manter o mesmo fornecedor/feed ao comparar janelas, ou registrar a quebra de série.

Delta/CVD e footprint dependem da metodologia do fornecedor para classificar agressão e agregar negócios. Não os tratar como volume oficial separado do fluxo de trades sem documentar a fonte e o algoritmo.

## 6. Rolagem, vencimento e séries contínuas

### 6.1 Regra geral

A rolagem transfere exposição do contrato próximo para o vencimento seguinte. O CME descreve que participantes observam volume dos vencimentos corrente e seguinte para decidir quando migrar; o processo envolve zerar/compensar um contrato e abrir o outro. A data/horário de rolagem não deve ser presumida igual entre todos os mercados. [SRC-18]

### 6.2 Risco para a leitura Wyckoff

Uma série contínua pode trocar de contrato no meio de um Trading Range. O diferencial entre vencimentos pode criar descontinuidade, gap ou alteração artificial de níveis históricos, especialmente se a série for back-adjusted. A mudança de volume pode refletir migração de liquidez e não uma nova fase de acumulação/distribuição.

Por isso:

- toda ficha de evento deve identificar o contrato real e o vencimento;
- analisar o contrato antigo e o novo em separado durante a janela de transição;
- registrar o spread calendário entre os vencimentos;
- manter, quando disponíveis, série não ajustada e série contínua ajustada, sem substituir uma pela outra;
- declarar método de rolagem: data fixa, volume relativo, open interest, último dia de negociação ou regra do fornecedor;
- excluir ou classificar como `ROLL_TRANSITION` sinais que dependam de um salto artificial da série contínua;
- não comparar níveis absolutos de uma série back-adjusted com níveis de um contrato real sem restaurar a transformação.

### 6.3 Regras por família

- **BTC CME:** contratos mensais e trimestrais; financeiramente liquidados; último negócio vinculado ao calendário do mês de contrato. O contrato MBT é separado do BTC. [SRC-01, SRC-02, SRC-03]
- **NQ/MNQ e ES/MES:** contratos trimestrais (março, junho, setembro, dezembro); financeiramente liquidados. A expiração e o settlement final devem ser tratados com o procedimento oficial do índice/contrato, não com uma simples barra de fechamento do futuro. [SRC-05, SRC-09, SRC-12]
- **GC/MGC e SI/SIL:** contratos entregáveis. Datas de first notice/delivery, último dia de negociação e meses listados são materiais; uma série que se aproxima de entrega pode ter dinâmica de rolagem distinta da sessão normal. [SRC-06, SRC-07, SRC-13, SRC-14]
- **ICE Brent B:** o último dia de negociação ocorre no último dia útil do segundo mês anterior ao mês de contrato, segundo a regra publicada; o contrato se baseia em EFP com opção de cash settlement. A curva mensal e o spread entre vencimentos são parte da identificação do contrato. [SRC-10, SRC-11]

## 7. Limitações específicas por mercado

### 7.1 Bitcoin — CME BTC/MBT e futuros perpétuos separados

**Fato:** o BTC CME representa 5 bitcoins; o MBT, 0,10 bitcoin. Ambos são cotados em USD e têm settlement financeiro ligado ao BRR. As especificações atuais permitem negociação 24/7 com pausas de manutenção. [SRC-01, SRC-02, SRC-03]

**Limitação:** o BRR é uma referência de settlement construída a partir de atividade de mercados spot de Bitcoin. Não é volume negociado no futuro CME. Portanto, não usar BRR como proxy para volume/ordem do BTC CME nem somar volume CME a volume de exchanges spot/perpétuas.

**Se o instrumento observado for um perpétuo em exchange cripto:** registrar exchange, contrato, moeda de margem, funding, mark/index price, regras de liquidação, manutenção, profundidade e volume dessa venue. Perpétuo não tem vencimento convencional; funding e preço de referência substituem parte da mecânica temporal do futuro datado. Não misturar série perpétua com CME BTC/MBT nem importar automaticamente seu calendário.

**Inferência operacional:** janelas de fim de semana, maintenance e janelas de settlement podem alterar ritmo, volume e gaps. O mesmo padrão visual não comprova a mesma relação esforço/resultado em CME e em outra exchange.

### 7.2 NASDAQ-100 — NQ/MNQ

**Fato:** NQ é US$ 20 vezes o Nasdaq-100; MNQ é US$ 2 vezes o índice. São contratos financeiros com negociação no CME Globex, manutenção diária e ciclo trimestral. [SRC-04, SRC-05]

**Limitação:** o valor do índice é referência de cálculo do contrato; o índice NDX não possui livro próprio de futuros nem volume negociado como contrato. O volume analisável é o do NQ ou do MNQ escolhido. Não misturar volume do contrato cheio e do micro como se fosse fluxo de um único livro.

**Inferência operacional:** separar overnight, janela de maior sobreposição com ações norte-americanas e settlement. Resultados corporativos e dados macro podem produzir deslocamentos e reprecificação sem uma estrutura Wyckoff previamente desenvolvida. A janela da Nasdaq cash equities 23/5 não redefine a sessão CME do futuro.

### 7.3 Ouro — GC/MGC (XAU como referência)

**Fato:** GC representa 100 troy ounces; MGC representa 10 troy ounces. Os contratos são cotados em USD por onça troy e são entregáveis. O horário CME inclui pausa diária; meses listados e término de negociação diferem do mercado de índices. [SRC-06, SRC-07]

**Limitação:** XAU/USD é uma notação de referência do ouro em mercado à vista/OTC, não o símbolo do futuro COMEX. Neste estudo, XAU é rótulo do mercado de referência; toda observação operacional deve especificar GC ou MGC e vencimento.

**Inferência operacional:** spreads entre vencimentos, custos de carregamento, settlement e proximidade de entrega podem afetar curva e volume. Um sinal em MGC não deve ser considerado confirmado por volume de GC sem protocolo de conversão/agregação.

### 7.4 S&P 500 — ES/MES

**Fato:** ES é US$ 50 vezes o S&P 500; MES é US$ 5 vezes o índice. Ambos são contratos financeiros e trimestrais. No vencimento, o settlement final pode usar SOQ calculada a partir de preços de abertura dos componentes. [SRC-08, SRC-09, SRC-12]

**Limitação:** SOQ não é simplesmente o último preço negociado do futuro nem necessariamente igual ao valor de abertura instantâneo do índice, pois os componentes podem abrir em momentos diferentes. Eventos de vencimento e rebalanceamento não devem ser classificados como eventos de oferta/demanda ordinários sem controle temporal.

**Inferência operacional:** comparar ES e MES exige livros e volumes independentes. Abertura do mercado cash e dados macro são marcadores de sessão; não converter automaticamente uma leitura de ES para NQ ou vice-versa.

### 7.5 Petróleo Brent — ICE Brent Crude Futures (B)

**Fato:** o contrato ICE Brent tem 1.000 barris, denominação USD/barril, tick mínimo de US$ 0,01 por barril (US$ 10 por contrato), séries longas de vencimentos e settlement diário calculado por média ponderada de negócios em janela de dois minutos a partir de 19:28 London. O contrato é baseado em EFP e pode ser cash-settled contra o ICE Brent Index. [SRC-10, SRC-11]

**Limitação:** “Brent” pode designar benchmark/avaliação física e uma família de contratos; neste documento o instrumento operacional é o futuro ICE B. O vencimento, calendário físico subjacente e spreads de curva importam. A proximidade do settlement e do vencimento pode concentrar atividade específica e não deve ser interpretada automaticamente como clímax Wyckoff.

**Inferência operacional:** inventários, notícias de oferta, geopolítica, mudanças de qualidade/origem e estrutura de curva podem produzir movimentos e gaps não comparáveis aos de índices acionários ou metais. A curva (calendar spreads) pode carregar informação que uma série isolada do front month não mostra; isso não autoriza inferir intenção institucional sem evidência.

### 7.6 Prata — SI/SIL (XAG como referência)

**Fato:** SI representa 5.000 troy ounces; SIL, 1.000 troy ounces. Ambos são cotados em USD por onça troy e entregáveis; os ticks, tamanhos e calendários diferem. [SRC-13, SRC-14]

**Limitação:** XAG/USD é referência spot/OTC e não é o futuro COMEX. A análise deve nomear SI ou SIL, mês/ano e feed. SI e SIL não compartilham livro e suas métricas de volume não podem ser intercambiadas.

**Inferência operacional:** prata pode apresentar variações de volatilidade e liquidez distintas do ouro; não assumir correlação estável nem transportar automaticamente o mesmo limiar de esforço/resultado GC→SI ou MGC→SIL.

## 8. O que é transferível no modelo Wyckoff — e o que exige adaptação

| Elemento Wyckoff | Transferibilidade conceitual | Condição/limite para futuros |
|---|---|---|
| Tendência, Trading Range, suporte/resistência e localização | Alta como gramática de preço | Definir contrato, vencimento e sessão; evitar níveis artificiais de série contínua. |
| Esforço versus resultado | Condicional | Usar volume executado do mesmo contrato/venue, normalizado por sessão, horário, dia e vencimento; não confundir volume com open interest. |
| PS/PSY, SC/BC, AR e ST | Condicional | Não exigir clímax universal; testar em cada futuro; distinguir leilão/abertura, notícia e roll. |
| Spring, Test, UT/UTAD | Condicional | Exigir localização no range, penetração/reentrada, comportamento posterior e critérios explícitos; evitar chamar todo rompimento falho de Spring/UTAD. |
| SOS/SOW, LPS/LPSY, BU | Condicional | Avaliar aceitação, continuidade e reteste no mesmo contrato; evitar sinais decorrentes de troca de vencimento. |
| Volume spread analysis | Condicional e feed-dependente | Volume de contratos, tick size, escala do contrato, distribuição por sessão e qualidade do feed devem ser controlados. |
| Intenção institucional/acumulação/distribuição | Não inferível isoladamente | Não afirmar intenção ou identidade do agente a partir de preço, volume ou footprint público. |
| Equivalência de um padrão entre BTC, NQ, ES, GC, SI e Brent | Não presumida | Requer validação separada por contrato, venue, regime e período. |

A forma visual do evento pode ser descrita de maneira uniforme, mas a interpretação precisa ser condicional. Se faltar volume confiável, identificação do contrato, continuidade temporal ou contexto macro, o resultado correto pode ser `INDETERMINADO`, `NÃO CLASSIFICAR`, `AGUARDAR_MACRO` ou `BLOQUEAR_MICRO`.

## 9. Protocolo mínimo para futuras observações e estudos

Cada caso incluído na pesquisa deve guardar:

1. mercado/família, bolsa, produto e símbolo;
2. vencimento do contrato e flag de contrato próximo/roll;
3. contrato cheio ou micro;
4. sessão, timezone original e data de trade da bolsa;
5. OHLC, volume executado, open interest (se disponível), spread e profundidade conforme feed;
6. fonte, fornecedor, tipo de feed, atraso, lacunas e método de agregação;
7. calendário de feriados, manutenção, settlement e eventos relevantes;
8. série real de contrato e, separadamente, série contínua ajustada/não ajustada;
9. classificação Wyckoff proposta, pré-condições, observáveis, confirmação, enfraquecimento, invalidação e alternativas;
10. grau de confiança epistemológica e motivo para `NÃO CLASSIFICAR` quando aplicável.

Para comparar volume, priorizar a mesma faixa horária e o mesmo tipo de sessão, com normalização por histórico do próprio contrato. Não usar um único múltiplo de volume para todos os mercados. Para comparar preço, preferir retornos/variações normalizados e volatilidade realizada por contrato; níveis brutos e ticks não são comparáveis entre produtos.

## 10. Anti-double-counting e fontes de evidência

Uma mesma negociação pode aparecer simultaneamente em volume por negócio, candle, footprint, delta, CVD e perfil de volume. Essas representações não são observações independentes. Da mesma forma, o mesmo movimento visto em NQ e em um índice de referência correlacionado não representa duas confirmações independentes do evento subjacente.

Manter uma chave de observação que permita deduplicar pelo menos: contrato, timestamp/evento, origem do feed e transação subjacente quando disponível. Se fontes não puderem ser ligadas à mesma transação, marcar a possível sobreposição; não contar automaticamente como replicação.

Ordem de evidência recomendada para pesquisa futura: especificação e trade data da bolsa; dados de livro da mesma venue; relatórios oficiais de volume/open interest/settlement; feed do fornecedor com metodologia documentada; material secundário apenas como explicação, não substituto de dados primários.

## 11. Hipóteses falsificáveis — ainda não testadas

- **H-FUT-01:** frequência e resultado posterior de eventos Wyckoff variam por produto, contrato e sessão; um rótulo não terá desempenho uniforme entre as seis famílias.
- **H-FUT-02:** uma parcela de “picos de volume” em séries contínuas coincide com rolagem, vencimento, settlement ou alteração do feed e diminui quando a amostra é reconstruída por contrato individual.
- **H-FUT-03:** comparação de esforço/resultado normalizada por sessão e contrato classifica eventos de modo diferente da comparação com volume bruto agregado do dia.
- **H-FUT-04:** BTC CME e um futuro perpétuo de exchange cripto têm regimes temporais, funding/settlement, liquidez e volume diferentes o bastante para exigir subestudos separados.
- **H-FUT-05:** eventos próximos à janela de settlement/expiração de índices, metais ou Brent exigem uma classe de contexto própria para reduzir falsos positivos de clímax/absorção.

Nenhuma hipótese acima foi testada neste documento. Não houve replay, backtest, walk-forward, out-of-sample, análise estatística, simulação de custos ou estimação de edge.

## 12. Limitações e pendências explícitas

1. Os contratos CME/ICE aqui usados são referências de futuros listados para definir a estrutura do mercado. O broker/feed que o usuário usa para cada produto ainda precisa ser mapeado por símbolo exato e venue antes de uma pesquisa intracontrato específica.
2. O rótulo “NASDAQ” foi operacionalizado como futuros Nasdaq-100 NQ/MNQ, e não Nasdaq Composite. Se o usuário operar outro futuro de índice Nasdaq, será necessário abrir distinção própria.
3. Para Bitcoin, falta identificar se o contrato efetivamente observado pelo usuário é CME BTC/MBT ou um perpétuo/dated future de uma exchange cripto. Não misturar sem mapeamento.
4. Não foram baixados dados históricos, livro de ordens ou arquivos tick-by-tick; liquidez relativa, slippage e qualidade do feed não foram medidos neste trabalho.
5. Horários, contratos listados, regras de entrega e settlement podem mudar; registrar circular e versão vigente para toda data de teste.
6. O estudo não define horário de operação, direção, entrada, stop, alvo, posição, risco, alavancagem ou execução.
7. A conclusão metodológica não é validação estatística, rentabilidade, vantagem ou garantia de que Wyckoff funciona em qualquer futuro.

## 13. Fontes externas consultadas

Fontes de produto são primárias (CME Group/ICE). Data de acesso: 25-12-2026.

| ID | Fonte | Uso |
|---|---|---|
| SRC-01 | CME Group — Bitcoin Futures Contract Specs: https://www.cmegroup.com/markets/cryptocurrencies/bitcoin/bitcoin/specs | Multiplicador, horário 24/7 com manutenção, mês listado, settlement financeiro e último negócio. |
| SRC-02 | CME Group — Micro Bitcoin Futures Contract Specs: https://www.cmegroup.com/markets/cryptocurrencies/bitcoin/micro-bitcoin/specs | Multiplicador MBT, tick, horário e settlement. |
| SRC-03 | CME Group — What are Bitcoin Futures?: https://www.cmegroup.com/education/courses/event-contracts-underlying-markets/what-are-bitcoin-futures | BRR como referência de settlement; explicação da cotação/contrato. |
| SRC-04 | CME Group — E-mini Nasdaq-100 Futures Contract Specs: https://www.cmegroup.com/markets/equities/nasdaq/e-mini-nasdaq-100/specs | Multiplicador, sessão CME, código NQ. |
| SRC-05 | CME Group — Micro E-mini Nasdaq-100 Futures Contract Specs: https://www.cmegroup.com/markets/equities/nasdaq/micro-e-mini-nasdaq-100/specs | Multiplicador MNQ, tick, vencimentos e settlement. |
| SRC-06 | CME Group — Gold Futures Contract Specs: https://www.cmegroup.com/markets/metals/precious/gold/specs | Multiplicador GC, cotação, horário e entrega. |
| SRC-07 | CME Group — Micro Gold Futures Contract Specs: https://www.cmegroup.com/markets/metals/precious/e-micro-gold/specs | Multiplicador MGC, tick, meses e entrega. |
| SRC-08 | CME Group — E-mini S&P 500 Futures Contract Specs: https://www.cmegroup.com/markets/equities/sp/e-mini-sandp500/specs | Multiplicador ES e horário CME. |
| SRC-09 | CME Group — Micro E-mini S&P 500 Futures Contract Specs: https://www.cmegroup.com/markets/equities/sp/micro-e-mini-sandp500/specs | Multiplicador MES, vencimento e settlement financeiro. |
| SRC-10 | ICE — Brent Crude Futures: https://www.ice.com/products/219/Brent-Crude-FuturesProduct | Unidade, tick, moeda, expiry, settlement e horários. |
| SRC-11 | ICE — Brent Crude Futures (contract and trading hours): https://www.ice.com/products/219/Brent-Crude-Future | Settlement period, sessão local e diferença de DST. |
| SRC-12 | CME Group — Final Settlement Procedures: https://www.cmegroup.com/trading/equity-index/settlement.html | SOQ/settlement final de futuros de índices, incluindo Nasdaq-100 e S&P 500. |
| SRC-13 | CME Group — Silver Futures Contract Specs: https://www.cmegroup.com/markets/metals/precious/silver/specs | Unidade SI, tick, horário, meses e entrega. |
| SRC-14 | CME Group — Micro Silver Futures Contract Specs: https://www.cmegroup.com/markets/metals/precious/1000-oz-silver/specs | Unidade SIL, tick, horário, meses e entrega. |
| SRC-15 | CME Group — Holiday and Trading Hours: https://www.cmegroup.com/trading-hours | Calendário de feriados, sessões e ressalva de atualização. |
| SRC-16 | Nasdaq Trader — The Nasdaq Stock Market Moves to 23/5 Trading on December 6 (04-12-2026): https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-77 | Contexto de sessão do mercado cash; não substitui horários CME do NQ. |
| SRC-17 | CME Group — Market by Order (MBO) FAQ: https://www.cmegroup.com/articles/faqs/market-by-order-mbo.html | Diferença entre MBO full depth e MBP agregado/limitado. |
| SRC-18 | CME Group — Understanding Futures Expiration & Contract Roll: https://www.cmegroup.com/education/courses/introduction-to-futures/understanding-futures-expiration-contract-roll | Conceito de roll e transição entre vencimentos por volume/expiração. |
| SRC-19 | CME Group — Understanding Equity Index Daily & Final Settlement: https://www.cmegroup.com/education/courses/introduction-to-equity-index-products/understanding-equity-index-daily-and-final-settlement | Settlement diário e final e VWAP da janela de settlement. |

## 14. Estado da pesquisa

- `DOC-WYCKOFF-06`: `READY_FOR_REVIEW`; contribuição documental, não setup executável.
- `T-SCH-007`: proposta de `PASS DOCUMENTAL` após verificação do conteúdo e das fontes.
- `T-MKT-001–006`: proposta de `PASS DOCUMENTAL` nos critérios documentais definidos; não representam validação empírica.
- `T-SCH-008` e `T-SCH-009`: não concluídos; revisão adversarial/checklist específica ainda pendente.
- Sem backtest, replay, OOS, teste estatístico, medição de slippage ou alegação de edge.
- Nenhum documento ou repositório SOT/Bot foi consultado; nenhum arquivo GitHub foi escrito.