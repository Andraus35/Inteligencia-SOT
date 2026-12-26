# Catálogo documental — AGENTE_TRADING_FRACTAL_BTC

**Revisão:** 1.1 — revisão pós-migração de 2026-12-25  
**Branch:** `migration/cloudgpt-library-20261225` (migração); revisão em `claude/corpus-smc00-v1-1`; conteúdo vigente na `main`  
**Escopo:** documentos técnicos transferidos da pasta CloudGPT Library `/AGENTE_TRADING_FRACTAL_BTC/`.

## Estado do conjunto

- PH-01: `APPROVED_BY_USER`.
- PH-02/Wyckoff: `APPROVED_BY_USER` como pacote completo, conforme a decisão registrada no Roadmap atual.
- PH-03/SMC: `IN_PROGRESS`.
- DOC-SMC-00 v1.1: `APPROVED_BY_USER` em 2026-12-25.
- DOC-SMC-01 v2.0 (PH-03.2): `APPROVED_BY_USER` em 2026-12-25.
- DOC-SMC-02 v1.0 (PH-03.3): `APPROVED_BY_USER` em 2026-12-26.
- DOC-SMC-03 v1.0 (PH-03.4): `APPROVED_BY_USER` em 2026-12-26.
- DOC-SMC-04 v1.0 (PH-03.5): `APPROVED_BY_USER` em 2026-12-26.
- DOC-SMC-05 v1.0 (PH-03.6): `APPROVED_BY_USER` em 2026-12-26.
- PH-03.7: pesquisa prévia em `02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_003.md`; documento `DOC-SMC-06` `APPROVED_BY_USER` em 2026-12-26.
- DOC-GOV-LOOP-01 v1.3 (loop do projeto): `APPROVED_BY_USER` em 2026-12-26.
- DOC-SMC-01 v1.0: material fora de sequência, não canônico e não homologado; isolado em `05_DECISOES_E_HISTORICO/QUARENTENA/`.
- Evidência de validação PH-01: 182 PASS, 0 FAIL, 182 verificações estruturais/documentais. Não é backtest, teste de mercado nem prova de edge.

## 00 — Gramática comum

| Documento | Destino | Estado de origem |
|---|---|---|
| DOC-COMMON-01 — Protocolo de Pesquisa Macro/Micro | `01_METODOLOGIA.../00_GRAMATICA_COMUM/PROTOCOLO_DE_PESQUISA_MACRO_MICRO.md` | APPROVED_BY_USER; substituído pela v3.1 |
| DOC-COMMON-02 — Template de Dossiê por Escola | `01_METODOLOGIA.../00_GRAMATICA_COMUM/TEMPLATE_DOSSIE_ESCOLA.md` | APPROVED_BY_USER |
| DOC-COMMON-03 — Template de Evento e Taxonomia | `01_METODOLOGIA.../00_GRAMATICA_COMUM/TEMPLATE_EVENTO_E_TAXONOMIA.md` | APPROVED_BY_USER |
| DOC-COMMON-04 — Template de Setup e Invalidação | `01_METODOLOGIA.../00_GRAMATICA_COMUM/TEMPLATE_SETUP_E_INVALIDACAO.md` | APPROVED_BY_USER |

### Revisões pós-migração

| Documento | Destino | Estado |
|---|---|---|
| DOC-COMMON-01 v3.1 — Protocolo de Pesquisa Macro/Micro | `01_METODOLOGIA.../00_GRAMATICA_COMUM/PROTOCOLO_DE_PESQUISA_MACRO_MICRO_v3_1.md` | APPROVED_BY_USER em 2026-12-25; vigente |
| DOC-COMMON-05 v1.0 — Validação comum | `01_METODOLOGIA.../00_GRAMATICA_COMUM/DOC_COMMON_05_VALIDACAO.md` | APPROVED_BY_USER em 2026-12-25; substituída pela v1.1 |
| DOC-COMMON-05 v1.1 — Validação comum | `01_METODOLOGIA.../00_GRAMATICA_COMUM/DOC_COMMON_05_VALIDACAO_v1_1.md` | APPROVED_BY_USER em 2026-12-26; vigente |

## Diretrizes

| Documento | Destino | Estado |
|---|---|---|
| Diretriz de confluência com o Inteligência-SOT v1.1 | `00_GOVERNANCA_E_HARNESS/DIRETRIZ_DE_CONFLUENCIA_COM_INTELIGENCIA_SOT.md` | APPROVED_BY_USER em 2026-12-26 |

## Instruções e regras de agentes

| Documento | Destino | Estado |
|---|---|---|
| DOC-GOV-PESQ-01 — Regra do agente pesquisador | `00_GOVERNANCA_E_HARNESS/REGRA_DO_AGENTE_PESQUISADOR.md` | APPROVED_BY_USER |
| Instruções do projeto | `AGENTS.md` (`CLAUDE.md` a importa) | vigente |

## 02 — Fontes e evidências

| Documento | Destino | Estado |
|---|---|---|
| DOC-EVID-SMC-01 v1.0 — Evidência externa para conceitos SMC | `02_FONTES_E_EVIDENCIAS/SMC_EVIDENCIAS_EXTERNAS.md` | READY_FOR_REVIEW |
| DOC-PESQ-SMC-001 v1.0 — Estado da arte, benchmarks e repositórios | `02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_001.md` | READY_FOR_REVIEW |
| DOC-PESQ-SMC-002 v1.0 — Data snooping e reversão | `02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_002.md` | READY_FOR_REVIEW |

## 06 — Continuidade

| Documento | Destino |
|---|---|
| Ponto de partida da próxima sessão | `06_CONTINUIDADE/HANDOFF.md` |

## Decisões

| Registro | Destino |
|---|---|
| DEC-AT-001 — homologação Wyckoff (PH-02) | `05_DECISOES_E_HISTORICO/DEC_AT_001_HOMOLOGACAO_WYCKOFF.md` |
| DEC-AT-002 — matriz temporal e direção do modelo | `05_DECISOES_E_HISTORICO/DEC_AT_002_MATRIZ_TEMPORAL_E_DIRECAO.md` |
| DEC-AT-003 — homologação do protocolo v3.1 e da validação comum | `05_DECISOES_E_HISTORICO/DEC_AT_003_HOMOLOGACAO_REGRAS_COMUNS.md` |
| DEC-AT-004 — homologação do DOC-SMC-00 v1.1 | `05_DECISOES_E_HISTORICO/DEC_AT_004_HOMOLOGACAO_SMC_00.md` |
| DEC-AT-005 — promoção do corpus à `main` | `05_DECISOES_E_HISTORICO/DEC_AT_005_PROMOCAO_PARA_MAIN.md` |
| DEC-AT-006 — homologação da PH-03.2 | `05_DECISOES_E_HISTORICO/DEC_AT_006_HOMOLOGACAO_PH032.md` |
| DEC-AT-007 — homologação da PH-03.3 | `05_DECISOES_E_HISTORICO/DEC_AT_007_HOMOLOGACAO_PH033.md` |
| DEC-AT-008 — PH-03.4 e sequência da PH-03 | `05_DECISOES_E_HISTORICO/DEC_AT_008_PH034_E_SEQUENCIA.md` |
| DEC-AT-009 — pesquisa antes de toda entrega | `05_DECISOES_E_HISTORICO/DEC_AT_009_PESQUISA_ANTES_DA_ENTREGA.md` |
| DEC-AT-010 — PH-03.5 e validação v1.1 | `05_DECISOES_E_HISTORICO/DEC_AT_010_PH035_E_VALIDACAO.md` |

## 01 — Wyckoff

Todos os oito artefatos abaixo pertencem ao pacote PH-02/Wyckoff homologado pelo usuário. Os cabeçalhos e estados documentais originais foram preservados; a homologação do gate PH-02 não deve ser confundida com validação empírica.

| Documento | Destino | Estado no cabeçalho de origem |
|---|---|---|
| DOC-WYCKOFF-00 — Modelo operacional e terminologia | `01_METODOLOGIA.../01_WYCKOFF/WYCKOFF_00_MODELO_OPERACIONAL_E_TERMINOLOGIA.md` | READY_FOR_REVIEW |
| DOC-WYCKOFF-01 — Macro e espera | `01_METODOLOGIA.../01_WYCKOFF/WYCKOFF_01_MACRO.md` | READY_FOR_REVIEW |
| DOC-WYCKOFF-02 — Eventos micro | `01_METODOLOGIA.../01_WYCKOFF/WYCKOFF_02_MICRO.md` | READY_FOR_REVIEW |
| DOC-WYCKOFF-03 — Ponte macro–micro | `01_METODOLOGIA.../01_WYCKOFF/WYCKOFF_03_PONTE_MACRO_MICRO.md` | READY_FOR_REVIEW |
| DOC-WYCKOFF-04 — Contribuição para continuação | `01_METODOLOGIA.../01_WYCKOFF/WYCKOFF_04_CONTRIBUICAO_CONTINUACAO.md` | APPROVED_BY_USER |
| DOC-WYCKOFF-05 — Contribuição para reversão | `01_METODOLOGIA.../01_WYCKOFF/WYCKOFF_05_CONTRIBUICAO_REVERSAO.md` | READY_FOR_REVIEW |
| DOC-WYCKOFF-06 — Limitações e evidências | `01_METODOLOGIA.../01_WYCKOFF/WYCKOFF_06_LIMITACOES_E_EVIDENCIAS.md` | READY_FOR_REVIEW |
| DOC-WYCKOFF-07 — Revisão e checklist v1.1 | `01_METODOLOGIA.../01_WYCKOFF/WYCKOFF_07_REVISAO_E_CHECKLIST.md` | READY_FOR_REVIEW no cabeçalho da origem; a decisão posterior do usuário homologou o pacote PH-02 incluindo a revisão v1.1 |

## 02 — SMC

| Documento | Destino | Estado |
|---|---|---|
| DOC-SMC-00 v1.1 — Modelo operacional e terminologia | `01_METODOLOGIA.../02_SMC/SMC_00_MODELO_OPERACIONAL_E_TERMINOLOGIA.md` | APPROVED_BY_USER em 2026-12-25 |
| DOC-SMC-01 v2.0 — Contexto macro | `01_METODOLOGIA.../02_SMC/SMC_01_MACRO_v2.md` | APPROVED_BY_USER em 2026-12-25 |
| DOC-SMC-02 v1.0 — Eventos micro | `01_METODOLOGIA.../02_SMC/SMC_02_MICRO.md` | APPROVED_BY_USER em 2026-12-26 |
| DOC-SMC-03 v1.0 — Ponte macro–micro | `01_METODOLOGIA.../02_SMC/SMC_03_PONTE_MACRO_MICRO.md` | APPROVED_BY_USER em 2026-12-26 |
| DOC-SMC-04 v1.0 — Modelos de continuação | `01_METODOLOGIA.../02_SMC/SMC_04_CONTINUACAO.md` | APPROVED_BY_USER em 2026-12-26 |
| DOC-SMC-05 v1.0 — Modelos de reversão | `01_METODOLOGIA.../02_SMC/SMC_05_REVERSAO.md` | APPROVED_BY_USER em 2026-12-26 |
| DOC-SMC-06 v1.0 — Transferibilidade entre os seis futuros | `01_METODOLOGIA.../02_SMC/SMC_06_TRANSFERIBILIDADE.md` | APPROVED_BY_USER em 2026-12-26 |
| DOC-SMC-07 v1.1 — Limitações e evidências | `01_METODOLOGIA.../02_SMC/SMC_07_LIMITACOES_E_EVIDENCIAS.md` | APPROVED_BY_LOOP em 2026-12-26 |
| DOC-SMC-08 v1.0 — Revisão final e checklist | `01_METODOLOGIA.../02_SMC/SMC_08_REVISAO_E_CHECKLIST.md` | APPROVED_BY_LOOP em 2026-12-26 |
| DOC-SMC-01 v1.0 — Macro | `05_DECISOES_E_HISTORICO/QUARENTENA/SMC_01_MACRO_NAO_CANONICO.md` | QUARANTINED; fora de sequência, não canônico e não homologado |

## 04 — Validação documental

`04_TESTES_BACKTEST_E_VALIDACAO/01_GOVERNANCA_DOCUMENTAL/RESULTADO_VALIDACAO_PH01.md` preserva o relatório documental PH-01 v1.4: 182 PASS e 0 FAIL. O resultado é estritamente estrutural/textual; não valida estratégia, execução, dados de mercado ou edge.

## Regra de leitura

Antes de usar qualquer documento, confirme a fase, o estado e as dependências no [Roadmap](../ROADMAP.md). A migração preservou os conteúdos de origem; os status não foram reescritos dentro dos documentos. Alterações posteriores à migração estão listadas em `post_migration_changes` no manifesto. O [Manifesto de Migração](MANIFESTO_MIGRACAO.json) registra proveniência e verificação por arquivo.
