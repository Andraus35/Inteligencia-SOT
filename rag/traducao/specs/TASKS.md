# Tasks rastreáveis — agentes e skills de tradução

ID: TASKS-TR-001. Versão: 1.0.0. Resultado desta rodada será registrado em
`docs/ESPECIFICACAO-RESULTADO.md`; status aqui distingue mecanismo de piloto real.

## Auditor adversarial híbrido — 2026-10-13

Autorização explícita do usuário. [HYBRID-REVIEW-001](HYBRID-REVIEW.spec.md)
especializa o papel existente. [Evidências e limites](../../../docs/REVISOR-ADVERSARIAL-HIBRIDO-2026-10-13.md)
registram execução P real em contexto novo, separado do autor, e rechecagem D
posterior ao selo. Uma inicialização exposta à distribuição foi interrompida e
excluída antes de iniciar o contexto substituto.

| Obrigação | Evidência | Estado |
|---|---|---|
| HYB-01/02 | Recalcular D e binds; P favorável não supera D; regressões de hashes/estado | Implementado no host |
| HYB-03 | Corpus novo de outro autor, freeze, contexto fresco e parecer P selado antes de D/gold | Executado; independência procedimental |
| HYB-04 | Schema/cobertura/citações/PNG real; recusar omissão/replay/quote inventada | Implementado; não prova verdade do reason |
| HYB-05 | Questões P pendentes bloqueiam; human/proof verdadeiros recusados | Implementado; sem autenticação humana |
| HYB-06 | Quinta spec transportada/pinada; nova run obrigatória, 63 históricos/dois originais preservados | Verificado; sem migração |

64 regressões híbridas compõem o conjunto final, incluindo parecer não objeto
que deve registrar FAILED antes da recuperação. Suíte completa e
fechamento estão no ledger do relatório; repetições pelo auditor não são novos
casos. O resultado sintético não fecha referência competente, ambiguidade do
piloto02, fidelidade geral, T3/T5/T6 ou aprovação do corpus.

| Tarefa | BASpec / contrato | Mecanismo / evidência de aceite | Estado |
|---|---|---|---|
| TR-01 documentar papel/procedimento e origem | Todas; IG-07 | Specs, skills, metodologia e pesquisa; revisão independente | Documentado |
| TR-02 transportar e vincular contratos atuais | COM-01 | agent_contracts/init/load/launch; mudança/ausência/legado/read-only testados | Implementado; checar resultado da rodada |
| TR-03 preservar áreas e limites de correção | COM-02/04 | Docker real e `test_two_corrections_limit` | Implementado no harness |
| TR-04 preservar planejamento e gates | COO-01/02/03 | Idiomas/plan validation; crítico aberto e piloto obrigatório | Implementado; inventário contra PDF pendente |
| TR-05 proteger derivados e cobertura | TRA-01/02 | Lexical, IDs/páginas, cells, formulas, glossary; testes negativos | Implementado; tradução real pendente |
| TR-06 confirmar correção por achado | TRA-03 | Snapshot atual + registro antes/depois pelo tradutor | Snapshot implementado; schema do registro e piloto pendentes |
| TR-07 testar ambiguidade/injeção semântica | TRA-04/COM-03 | Fixture adversarial e modelo/runtime escolhido; revisor competente | Planejado; rede bloqueada já testável |
| TR-08 validar auditoria atual e gravidade | AUD-02/03/04 | Hash/achados/checks; testes de stale, crítico e false | Controle implementado; detecção bilíngue/visual pendente |
| TR-09 verificar independência procedural | AUD-01 | Fonte/tradução antes de justificativas; parecer localizado | Planejado; mount não garante leitura cega |
| TR-10 comparar motores/frameworks | PLAN-TR-001; BENCH-TR-002 | [Protocolo T2](BENCHMARK-T2.md): casos/oráculos, repetições, tetos e mesmos inputs | Desenho documentado; versões executáveis/protótipos, experimento e escolha pendentes |
| TR-11 manter separação entrega/corpus | COM-05 | DELIVERED sem RAG; contrato IG-09 | Implementado o fluxo; liberação corpus não executada |

Próxima execução documental depende de PDF/par de idiomas/glossário. Não marcar
tarefa semântica concluída por teste de infraestrutura, Eval A ou Score L4.

## Continuidade do roadmap

T2: desenho detalhado em [BENCHMARK-T2.md](BENCHMARK-T2.md); validação documental
registrada no catálogo. T3: anexo recebido na conversa, mas transferência bloqueada por exceder 32 MiB;
inglês → português do Brasil confirmado. Glossário, referência e inventário
ainda não preparados; hash da fonte indisponível. Nenhum piloto
ou experimento de frameworks executado nesta rodada.

## Evidência do primeiro piloto documental

Amostra01 da parte1 (PDF31–35):34blocos, PDF8páginas e Markdown alinhado.
Gate piloto passou após21achados resolvidos em uma rodada de pós-edição
assistida e reauditoria independente. Isso demonstra fluxo na amostra; não
conclui TR-05/08/09 para o livro inteiro nem TR-10 de comparação de frameworks.
Marian automático inicial falhou; resultados antes/depois separados no catálogo.

## Conferência especializada — 2026-10-10

Procedimento/Spec/Plan e evidências:
[AUDITORIA-AUTOMATICA-TRADUCAO.md](../../../docs/AUDITORIA-AUTOMATICA-TRADUCAO.md).
Implementados no host: preflight, probes limitados, geometria, packet e comparador
MQM por evidências. Smoke benchmark executado com auditor existente; composição
passou no conjunto exposto, sem validar generalização ou operação autônoma de
modelo local. Não modifica estados/gates, política ou contratos transportados.
T4/T5 comparativos completos, avaliação cega e seleção T6 permanecem pendentes.

## Desafio controlado e amostra02 — 2026-10-10

[Relatório](../../../docs/TESTE-CONTROLADO-TRADUCAO.md): 40 casos, 24 erros
implantados e 16 controles válidos, oito famílias; referência e alvo sintéticos
de 20 páginas cada. Primeira auditoria bilíngue/visual detectou 24/24 erros e
produziu 1/16 falso positivo; critério de zero erros reprovado. Regras isoladas
detectaram 11/24 e produziram 3/16 falsos positivos. Rechecagem localizada
preservou a pontuação original. Cegamento procedimental, sem gold humano; não
conclui TR-10 ou cobertura de todos os motores/erros.

Amostra02 real, PDF36–38: 19 blocos, cinco páginas derivadas. Achado maior de
ambiguidade material permanece aberto; gate final PILOT_FAILED após duas
correções, sem aceite. Piloto01 preservado. Gerador, scorer, skill e checagem
rígida de PDF implementados; `make check` final passou com 86 testes.

## Estresse ampliado — 2026-10-10

[Resultado](../../../docs/STRESS-CONTROLADO-TRADUCAO.md):48casos novos,
36development e12reservados não avaliados. Pares mínimos preservados na mesma
partição, fontes disjuntas. Auditor18/18erros,0/18falsos positivos; regras6/18,
1/18falso positivo. Exposição parcial à partição intermediária registrada, gold
sem especialista independente; não conclui TR-10 ou valida o livro.
15cargas até2048blocos e6corrupções do review recusadas;93testes gerais passaram.
Próximo: relações/unidades/associações, congelamento antes do reserved.

## Controles determinísticos candidatos — 2026-10-10

[Pesquisa, matriz e contratos](../../../docs/PREVENCAO-DETERMINISTICA-TRADUCAO.md).
Propostos, sem implantação: TRUST-01 (origem/cobertura), PARSE-01 (gramática/AST),
LOGIC-01 (procedimento decisório D, não vacuidade/alcançabilidade), UNIT-01
(quantidades vinculadas), REL-01 (relações), RENDER-01 (cena/PDF), EVAL-01
(propriedades/partições), INTEGRATE-01 (compatibilidade). Ordem D0–D6 no relatório.
Revisão incorporou duas correções materiais: SAT(premissas) não basta para
alcançabilidade; solver heurístico com timeout não satisfaz decisão D.
Não mudar contratos/runs de produção ou interpretar fonte ambígua por esta pesquisa.

Complemento da diretriz: [LLM + gate](../../../docs/GATE-QUALIDADE-DETERMINISTICO.md).
LLM propõe livremente dentro do contrato; gate calcula decisão D por requisito,
com feedback,outputs atuais e acceptance_basis congelado. Prova formal e
validação de autorização externa são distintas; não há override por score LLM.
TRUST-01 deve incluir esse contrato antes de integração. Sem implementação nova.

## Cenários documentais variados — 2026-10-10

[Resultado](../../../docs/STRESS-DOCUMENTAL-VARIADO.md):24casos novos,12erros,
12controles,28páginas porPDF; auditor12/12 com0FP, regras2/12 com0FP. PDF com
número errado/nota ocultada passou geometria; justificativa falsa com evidência
literal foi aceita estruturalmente. Scorer corrigiu localização por bloco/página
real e labels dos canais;9corrupções recusadas;97testes gerais passaram.
Prioridade para TRUST-01/RENDER-01/REL-01: vincular prova à entrega real e não
à declaração do produtor. Gate completo proposto continua não implementado.

## Subconjunto experimental TRUST/RENDER — 2026-10-10

[Spec/Plan/Tasks e pesquisa](../../../docs/GATE-ARTEFATO-IMPLEMENTADO.md).
Concluídos: contrato fechado/digest externo/fonte por hash; checks por obrigação;
texto+raster do PDF real em snapshots privados; ausência de prova =>UNPROVEN;
limites/entradas regulares e publicação atômica/exclusiva. Revisão independente
feita.32cenários/64execuções:28defeitos bloqueados,2válidos aceitos,1reflow válido
fora do perfil bloqueado e1semântica não provada bloqueada.144testes passaram.
O protótipo não altera estado/gate/run do harness. TRUST/RENDER completos,
semântica geral, scene graph, freeze completo de runtime e integração permanecem
pendentes. Reserved não examinado; piloto02 segue bloqueado.

## Loop experimental98 concluído — 2026-10-10

[Spec/protocolo/evidências](../../../docs/STRESS-META-98.md). Dois ciclos de
320casos/640execuções: mínimo80%=>100%; avaliação depoisfreeze por outroautor,
320casos novos/640execuções,100%.640casos de corpus distintos/40grupos,
1920execuções incluindo reuso. Implementados profiles-v2 coerentes em todoPDF,
referênciaspreautorizadas, revalidação de report e preservação de tipos JSON.
159testes passaram;960artefatos e640relatórios da avaliação conferidos.
Métrica observada≥98atingida; não há porcentagemdematuridadeglobal/confiabilidade
populacional oufidelidade dolivro. Intervalos/correlação/limites explicitados.
Reserved/piloto02/gates de produção preservados. Falta referência competente,
scenegraph/fragmento lógico/runtimeintegralmente fixado e integração autorizada.

## Integração obrigatória autorizada — 2026-10-11

[Contrato/implementação](../../../docs/INTEGRACAO-GATE-TRADUCAO.md) e
[verificação real](../../../docs/translation-verification-production-integration.json).
Gate de artefato agora é chamado nos pontos reais de aprovação/avanço/entrega.
Engine pinado por run, referência independente anterior ao candidato, prova
fonte/blocos/JSON/PDF no mesmo perfil e revalidação canônica de evidências.
Auditoria independente verificou correção do race de relatório; 36 cenários de
integração passaram em rodadas independentes. Suíte completa final `make check`
PASS:195 testes, Docker, lint/tipos/formato/governança, L4 98/105 (93%).
Legado sem prova atual não avança; arquivos históricos não são migrados.
Livro real continua bloqueado por fonte scan e referência independente ausente.
Próxima execução requer contrato OCR revisado/proveniente e referência competente.
Não há liberação ao corpus, mudança de política ou certificação semântica.

## Pesquisa e benchmark OCR sintético — 2026-10-11

[Relatório](../../../docs/PESQUISA-REPOS-OCR-TRADUCAO-2026-10-11.md): 41
endereços/40 commits resolvidos, 196 snapshots íntegros; revisão independente
das métricas, licenças e limites. [Complemento T2](BENCHMARK-OCR-PROVENIENCIA.md)
define cadeia original/raster/região/OCR/review, corpus independente, checks
por estrato, zero críticos/maiores e controles negativos. Não implementa adapter.
[Medição](../../../docs/BENCHMARK-OCR-SMOKE-2026-10-11.json): duas campanhas
Tesseract com protocolo congelado, 192 tentativas, 16 imagens próprias distintas,
outputs/métricas repetíveis e falhas de glifos/layout. Sem benchmark competitivo
de motores novos ou OCR gold humano do livro. Próximo: spec detalhada, adapter
scan e testes de integridade/cobertura; referência bilíngue continua necessária.

## Fonte OCR revisada — implementação autorizada em 2026-10-11

[OCR-SOURCE-001](OCR-SOURCE.spec.md) e
[implementação/evidências](../../../docs/CONTRATO-OCR-IMPLEMENTADO.md).
Rastreabilidade: OCR-01/02 original/runtime/raster/páginas; OCR-03/04
regiões/crops/inventário; OCR-05 observações e correções explícitas;
OCR-06 células/relações; OCR-07 revisão declarada completa; OCR-08 freeze anterior
ao candidato; OCR-09 v2/profiles/PDF/JSON; OCR-10 revalidação antes dos efeitos.
Essas obrigações têm testes em `tests/test_translation_ocr_source.py` e
regressões v1 existentes. Revisão independente encontrou e verificou correções
de serialização bruta e troca pós-cálculo. Fechamento da suíte e preservação dos
pilotos ficam no ledger vinculado no relatório de implementação.

Não conclui gold OCR humano, autenticidade de revisão/execução, fidelidade
semântica do livro, comparação competitiva de motores ou T3/T5/T6. Próximo:
referência competente, ambiguidade resolvida e nova run; sem alterar o reserved.

Fechamento técnico OCR-01–10: `make check` PASS, 289 testes (94 novos), sem
falhas/pulados; Docker real, lint/tipos/formato/governança e L4 98/105 (93%).
18 repetições pelo revisor passaram. Ledger registra correções e tentativa
preliminar com erro no helper da fixture, sem alterar os rótulos esperados.

## Preparação OCR real — 2026-10-13

[Spec PREP-01–08](OCR-PREPARATION.spec.md),
[operação/evidências](../../../docs/PREPARACAO-OCR-PILOTOS-2026-10-13.md).
Implementados confinamento/novo diretório, budgets e preservação de raw,
TSV fechado com página explícita, PNG lossless, texto escapado/fenced,
pin de tools/traineddata/helpers, rechecagem de arquivos/linhas/crops e
manutenção de rascunho sem aprovação. 42 regressões adversariais passaram;
controle positivo foi também executado nos dois PDFs reais. Corrigidas lacunas
identificadas pela revisão: pin de helper auxiliar, budget do manifest,
booleano estrito de revisão, registro de página TSV e logs de falha.

Pacotes locais (732/462 arquivos) e exports HTML/ZIP conferidos; 8 páginas e
16 OCRs da mesma família, 548 linhas sugeridas. Nenhum gold/consenso humano,
tradução nova, fechamento de ambiguidade ou migração. Ledger registra a suíte
completa/revisão final e preservação dos históricos.

Fechamento: `make check` PASS331 testes, zero falhas/pulados, Docker real e
lint/tipos/formato/governança/L4. Revisor repetiu42 testes, verificou1194
arquivos/548crops/exports e não encontrou lacuna material remanescente no domínio
técnico. Views somente fonte oferecem caminho de transcrição antes de candidatos,
sem provar cegamento humano. 63 arquivos históricos/dois PDFs/gates preservados.

## Maturidade independente permanente — 2026-10-14

Implementados [MAT-01–09](MATURITY-EVALUATOR.spec.md): entradas fechadas/bindings,
IO confinado, recálculo por clusters, 22 limites simultâneos, MQM/cobertura,
prerregistro declarado e relatório sem autoridade de produção/corpus.
`make maturity-check`/`maturity-assess` e skill do host são permanentes.

[Auditoria, correções e ledger](../../../docs/AUDITORIA-MATURIDADE-2026-10-14.md):
51 testes adversariais novos; revisão independente final51/51, cálculos
estatísticos independentes e replay de PDF disfarçado. `make check` passou
446 testes em896,70s, Docker real, lint/tipos/formato/governança/L4.
Evidência atual NOT_QUALIFIED: TP12/TN12/FP0/FN0 sintéticos não bastam para98%.
P anterior reutilizado, famílias/estratos retrospectivos, nenhum julgamento
semântico novo do livro. MQM humano, WMT24++ do candidato, holdout privado e
ambiguidade AUD-SAMPLE02-001 continuam pendentes. Históricos63+2 preservados.

## Execução pública posterior — 2026-10-14

[Diagnóstico, correções e limites](../../../docs/WMT24PP-DIAGNOSTICO-2026-10-14.md):960 segmentos/170documentos
do Marian bruto, BLEU33,70/chrF2 57,65, seis caps/repetição observados. No-repeat3
eliminou caps, mas perdeu identificadores em2controles válidos e D recusou;
sem adoção em produção. Helper final37tests/88com maturidade e revisão
independente passaram. MQM960samples/1132assets está null/PENDING; avaliação
da cadeia LLM completa e holdout privado continuam pendentes.

## Retradução de seis falhas expostas — 2026-10-14

[Resultado](../../../docs/WMT24PP-POS-EDICAO-2026-10-14.md): autoria LLM6
source-only, leitura independente da fonte selada antes dos alvos; P8clear selado
antes deD/refs/scores. D8pass, negativo numérico bloqueado, novo candidato960
com954alvos idênticos. MQM960/1132assets null/PENDING. Sem novos modelos,
configuração no-repeat ou alterações nos motores. Plano original preservado
com errata aditiva de escopo/hash e contagem; nenhum pré-registro retrospectivo.
Não qualifica98%, MQM humano, versão LLM, livro ou corpus.

## Pré-registro determinístico dos diagnósticos — 2026-10-14

[Spec/Plan/Tasks](RUN-PREFLIGHT.spec.md) e [resultado](../../../docs/PREFLIGHT-TRADUCAO-2026-10-14.md).
Helper separado `translation_run_preflight.py`, freeze/verify com SHA externos,
subconjuntos/contexto exatos, schemas fechados, contagens derivadas e metadados
por papel. 91 testes dedicados e 32 cenários adicionais independentes passaram.
Nova preparação real exposta congelada: 6 públicos + 2 controles, base 960,
preservados esperados 954; nenhum alvo novo gerado. Coerção JSON bool/int/float
corrigida. Skill permanente exige preflight no procedimento do host; sem
integração no launcher/gates de produção. Modelos internos null, identidade e
cronologia não autenticadas. Suíte geral e preservação: ledger final do relatório.
Não resolve MQM humano, holdout ou livro; não reescreve plano histórico.
