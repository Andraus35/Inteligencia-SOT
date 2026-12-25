# DIRETRIZ DE CONFLUÊNCIA — AGENTE_TRADING_FRACTAL_BTC × INTELIGENCIA-SOT

**Versão:** 1.0  
**Data:** 25/12/2026  
**Estado:** Diretriz de projeto — sujeita à homologação explícita do responsável pelo AGENTE_TRADING_FRACTAL_BTC  
**Autoridade de requisitos:** AGENTE_TRADING_FRACTAL_BTC  
**Plataforma de apoio:** repositório Andraus35/Inteligencia-SOT  
**Escopo deste documento:** definir precedência, limites, critérios metodológicos e regras de integração.

---

## 1. Objetivo

Estabelecer como o trabalho de pesquisa, documentação, validação e futura disponibilização de conhecimento do **AGENTE_TRADING_FRACTAL_BTC** será integrado aos mecanismos existentes no repositório **Inteligencia-SOT**, sem perder suas prioridades, necessidades e identidade metodológica.

A integração existe para elevar a qualidade, rastreabilidade, continuidade e capacidade de recuperação do nosso trabalho. Ela não transforma o Harness do Inteligencia-SOT em autoridade sobre o projeto, não substitui nosso roadmap e não autoriza reduzir nossas exigências para acomodá-lo.

**Princípio central: primeiro definimos o que o AGENTE_TRADING_FRACTAL_BTC precisa; depois reaproveitamos e adaptamos a infraestrutura do Inteligencia-SOT para atender a essas necessidades.**

## 2. Hierarquia de autoridade e precedência

A precedência normativa é:

1. **Requisitos e prioridades do AGENTE_TRADING_FRACTAL_BTC:** autoridade sobre objetivos, perguntas de pesquisa, escolas, critérios de confluência, instrumentos, evidências, validação e aceitação das entregas.
2. **Esta diretriz e os contratos específicos do projeto:** traduzem os requisitos em regras de integração e critérios verificáveis.
3. **Governança e Harness do Inteligencia-SOT:** infraestrutura reutilizável de contexto, continuidade, proveniência, integridade, progressão, testes e publicação, sempre que compatível com os níveis anteriores.
4. **Implementações técnicas futuras, inclusive RAG:** meios subordinados aos requisitos e contratos aprovados.

Em caso de conflito, prevalece o requisito do AGENTE_TRADING_FRACTAL_BTC. O mecanismo existente deverá ser adaptado, configurado por escopo ou isolado. Não se deve alterar silenciosamente um requisito metodológico para satisfazer uma conveniência do Harness.

A autoridade do projeto inclui a aprovação de conteúdo metodológico. Aprovação técnica, teste automatizado, commit, indexação ou disponibilidade para recuperação **não equivalem** à homologação metodológica pelo responsável.

## 3. Missão metodológica que deve ser preservada

O projeto pesquisa e sistematiza relações entre escolas de leitura de mercado, com atenção especial a estrutura, liquidez, indução, deslocamento, temporalidade e confluência fractal.

O trabalho abrange, sem limitar-se a:

- **Wyckoff:** contexto de acumulação e distribuição, causa e efeito, esforço versus resultado, eventos, fases, testes, springs, upthrusts e comportamento do preço em relação ao volume.
- **SMC:** estrutura, BOS, CHoCH/MSS, displacement, liquidez, inducement, order blocks, fair value gaps, mitigation, dealing ranges e relações entre estrutura e entrega de preço.
- **ICT:** modelos e conceitos próprios da escola, incluindo liquidez, PD Arrays, deslocamento, ineficiências, temporalidade, sessões e modelos de execução, mantendo nomenclatura e condições originais.
- **Power of Three (PO3):** leitura de acumulação, manipulação e distribuição como modelo interpretativo, com atenção ao contexto temporal e à evidência necessária para identificar cada etapa.
- **Elliott:** estrutura e contagem de ondas, graus, cenários alternativos e regras de invalidação, sem converter interpretações subjetivas em fatos.
- **Confluência fractal e multi-timeframe:** relação entre contexto macro, estrutura intermediária, microestrutura, induções, capturas de liquidez e possíveis áreas de execução.

Essas escolas não devem ser fundidas em uma taxonomia indiferenciada. Termos semelhantes podem possuir definições, pressupostos, condições de validade e usos operacionais distintos. A pesquisa deve preservar essas diferenças antes de propor qualquer síntese.

## 4. O que significa confluência neste projeto

Toda relação identificada entre conceitos ou escolas deverá ser classificada, no mínimo, em uma das categorias abaixo:

| Classe | Critério |
|---|---|
| **Equivalência conceitual** | Conceitos descrevem essencialmente o mesmo fenômeno, com correspondência demonstrada de definição e condições. |
| **Complementaridade** | Conceitos distintos explicam partes diferentes de um mesmo processo ou acrescentam contexto um ao outro. |
| **Confluência contextual** | Conceitos independentes coincidem em um cenário observável, sem que isso os torne sinônimos. |
| **Divergência** | Há diferenças de definição, pressupostos, leitura, temporalidade, condição ou consequência operacional. |
| **Hipótese não validada** | Relação plausível que ainda não dispõe de evidência suficiente para ser tratada como conclusão. |

A classificação deve vir acompanhada de justificativa, fontes e condições. Coincidência visual, semelhança de nomes ou ocorrência simultânea não bastam para declarar equivalência.

Quando não houver evidência suficiente, registrar **não demonstrado** ou **inconclusivo**. Não preencher lacunas com inferências apresentadas como fatos.

## 5. Requisitos obrigatórios para os dossiês

Cada pesquisa ou dossiê relevante deverá, conforme aplicável:

1. Formular a pergunta de pesquisa e delimitar o fenômeno estudado.
2. Identificar a escola, o conceito original e sua definição de origem.
3. Distinguir definição da escola, interpretação de autores, interpretação do pesquisador e hipótese própria.
4. Registrar fontes primárias e secundárias, localização precisa da evidência e versão consultada.
5. Explicitar condições necessárias, contexto, temporalidade, limitações e critérios de invalidação.
6. Comparar conceitos sem apagar diferenças terminológicas ou epistemológicas.
7. Classificar a relação entre escolas segundo a taxonomia da seção 4.
8. Apresentar exemplos e contraexemplos quando disponíveis, incluindo casos de divergência.
9. Separar evidência documental, observação de gráfico, resultado empírico e hipótese.
10. Declarar o que ainda não foi pesquisado, validado ou demonstrado.

A ausência de evidência deve permanecer visível. O sistema não pode converter ausência de fonte em confirmação.

## 6. Escopo instrumental e limites operacionais

A pesquisa operacional deve respeitar o universo de futuros definido pelo projeto:

- CME: BTC/MBT, NQ/MNQ e ES/MES;
- COMEX: GC/MGC e SI/SIL;
- ICE: Brent (B).

Spot, ações e ETFs à vista, CFDs e OTC não integram o universo de instrumentos operacionais deste projeto. Contratos perpétuos de cripto, caso venham a ser incluídos em escopo futuro, deverão constituir subclasse separada, com venue, regras, microestrutura e riscos próprios; não serão tratados como equivalentes automáticos aos futuros datados.

O corpus e o futuro mecanismo de recuperação são instrumentos de pesquisa e consulta. Não adquirem, por isso, autoridade para emitir sinais, autorizar operações, alterar parâmetros de risco, executar ordens ou duplicar responsabilidades atribuídas ao SOT, especialmente ao Risk Agent. Qualquer integração operacional posterior dependerá de fase própria, evidências e aprovação explícita.

## 7. Fases de pesquisa e homologação

As fases metodológicas PH-01 a PH-11 permanecem a estrutura de pesquisa do AGENTE_TRADING_FRACTAL_BTC. A infraestrutura do Inteligencia-SOT não redefine essa sequência nem homologa fases automaticamente.

Estado de referência para continuidade:

- PH-01: homologada.
- PH-02 — Wyckoff: homologada, incluindo o documento canônico aprovado correspondente.
- PH-03 — SMC: em andamento. DOC-SMC-00 v1.0 encontra-se em estado READY_FOR_REVIEW, aguardando homologação expressa; não deve ser tratado como aprovado.
- DOC-SMC-01: material não canônico, fora de sequência e não homologado; não constitui dependência normativa.
- PH-03.2: permanece bloqueada até a aprovação exigida.

Esses estados devem ser atualizados somente mediante evidência documental e decisão explícita. Um estado de pipeline, CI ou RAG não altera o estado metodológico.

## 8. Integração com o Harness existente

O Inteligencia-SOT poderá fornecer, após análise de aderência e adaptação:

- mecanismos de leitura obrigatória, contexto e continuidade;
- controle de integridade, hashes, snapshots e proveniência;
- memória e progressão de trabalho, desde que segregadas por domínio;
- regras de impacto documental e validação de publicação;
- testes automatizados, CI e trilhas de auditoria;
- mecanismos de revisão, aprovação e histórico.

A reutilização deve seguir três condições:

**a) Reutilizar antes de duplicar.** Não criar segundo motor de progressão, memória, checkpoint, fila, gate, publicação ou mecanismo equivalente quando a capacidade existente puder ser adaptada com segurança.

**b) Isolar antes de acoplar.** O estado, os documentos, a fila, as aprovações e os critérios do projeto de tradução ou de outros domínios não podem contaminar o corpus, o estado ou a continuidade do AGENTE_TRADING_FRACTAL_BTC.

**c) Adaptar antes de aceitar limitações.** Se uma regra global, caminho fixo, schema ou workflow do Harness impedir a segregação ou a execução dos requisitos do nosso projeto, deve-se corrigir a infraestrutura de forma delimitada, preservando regressões e demais domínios.

O Harness é infraestrutura compartilhada; os requisitos metodológicos e o estado de pesquisa do AGENTE_TRADING_FRACTAL_BTC são próprios.

## 9. Diretrizes para o futuro RAG

Na data desta diretriz, o repositório Inteligencia-SOT contém mecanismos de Harness e contratos/planejamento para preparação documental e RAG, mas isso não comprova a existência de indexador vetorial, embeddings ou serviço de recuperação semântica implantado. A implementação futura não deve ser presumida.

Quando especificado, o RAG deverá atender aos requisitos do projeto:

1. Preservar coleções ou namespaces logicamente segregados, sem misturar tradução, trading e outros domínios.
2. Recuperar documentos com proveniência verificável: identificador, versão, hash, fonte, localização, estado de revisão e relações de derivação.
3. Distinguir material em elaboração, pronto para revisão, aprovado, substituído e rejeitado.
4. Permitir que somente conteúdo aprovado seja considerado conhecimento metodológico canônico; materiais em revisão podem ser recuperados apenas com indicação explícita de seu estado.
5. Retornar evidências localizáveis e contexto suficiente para conferência, não apenas respostas resumidas.
6. Preservar a escola de origem, a terminologia, as condições e as divergências de cada conceito.
7. Não inferir equivalência entre escolas por proximidade vetorial ou similaridade textual.
8. Expor conflitos, versões concorrentes, ausência de evidência e limites da recuperação.
9. Permitir avaliação de precisão, cobertura, rastreabilidade, falsos positivos e recuperação de contraexemplos.
10. Respeitar privacidade, direitos de uso e limites de publicação/transmissão do conteúdo.

O RAG será uma camada de recuperação de conhecimento documentado, não uma autoridade metodológica nem um motor autônomo de decisão operacional. Escolha de banco vetorial, modelo de embedding, estratégia de chunking, framework, limiares e arquitetura de implantação dependerá de especificação e testes próprios; nada disso fica decidido por esta diretriz.

## 10. Fronteiras entre projetos e repositórios

- O trabalho e os artefatos deste projeto devem permanecer sob o prefixo `corpus/AGENTE_TRADING_FRACTAL_BTC/`, salvo adaptações de infraestrutura expressamente justificadas e delimitadas.
- O repositório `Andraus35/Inteligencia-SOT` está autorizado como plataforma de integração e armazenamento do nosso corpus. Essa autorização permite adaptar seu Harness para atender a este projeto, sem tornar nosso trabalho subordinado às prioridades de outros domínios.
- O repositório `Andraus35/Sistema-Operacional-de-Trading--SOT` permanece exclusivamente como referência de leitura.
- O repositório `Andraus35/bot-finance-trade` permanece exclusivamente como referência de leitura.
- Não criar, editar, publicar, commitar, abrir PR, issue, branch, release ou workflow nos dois repositórios de leitura exclusiva.
- Não migrar, publicar ou indexar dados privados, credenciais, segredos, conteúdo sem autorização ou materiais de terceiros sem base de uso adequada.

## 11. Critérios de aceitação de qualquer adaptação

Uma adaptação do Harness ou do RAG só será considerada adequada ao projeto quando demonstrar:

- atendimento aos requisitos desta diretriz;
- segregação real dos estados e documentos de outros domínios;
- preservação da continuidade e do histórico do AGENTE_TRADING_FRACTAL_BTC;
- rastreabilidade entre afirmação, fonte, documento e versão;
- manutenção das distinções entre escolas e das categorias de confluência;
- tratamento explícito de conflitos e ausência de evidência;
- testes de regressão dos mecanismos compartilhados;
- ausência de duplicação de autoridade, especialmente em risco e execução;
- revisão do artefato e homologação expressa quando a mudança afetar contratos, metodologia ou estado canônico.

Falha em requisito crítico implica não aceitação, ainda que o pipeline técnico esteja verde.

## 12. Sequência diretiva de trabalho

A integração deverá avançar nesta ordem:

1. Consolidar esta diretriz e confrontá-la com os requisitos e artefatos já produzidos no AGENTE_TRADING_FRACTAL_BTC.
2. Auditar o Harness existente contra cada requisito, classificando: atendido, parcialmente atendido, ausente, incompatível ou ainda não verificável.
3. Definir as adaptações mínimas necessárias, sem alterar o estado de outros domínios.
4. Reconciliar o ROADMAP do corpus com esta hierarquia e com a sequência PH.
5. Organizar e preservar os documentos canônicos, fontes, evidências, dossiês e histórico.
6. Especificar a preparação documental e o contrato de RAG orientados às necessidades metodológicas do projeto.
7. Executar piloto de recuperação com material homologado, inicialmente PH-01 e PH-02; incorporar SMC somente após sua homologação.
8. Avaliar recuperação, proveniência, distinção entre escolas, conflitos, contraexemplos e respostas sem evidência.
9. Considerar qualquer integração com SOT somente após os gates de pesquisa/validação aplicáveis e aprovação explícita.

Nenhuma etapa posterior deve ser presumida concluída pela simples criação de diretórios, documentos, commits ou testes isolados.

## 13. Regra final

**O AGENTE_TRADING_FRACTAL_BTC define a missão, as perguntas, as prioridades e os critérios de qualidade. O Inteligencia-SOT oferece governança e infraestrutura para executar essa missão com mais rigor. A infraestrutura deve servir ao projeto; nunca o projeto à infraestrutura.**

Esta diretriz não homologa automaticamente documentos metodológicos pendentes, não declara o RAG implementado e não autoriza integração operacional com SOT. Alterações de escopo, critérios de aceitação ou autoridade dependem de decisão explícita do responsável pelo AGENTE_TRADING_FRACTAL_BTC.
