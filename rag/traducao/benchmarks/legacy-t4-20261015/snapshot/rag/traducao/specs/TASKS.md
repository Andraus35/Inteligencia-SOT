# Tasks rastreáveis — agentes e skills de tradução

ID: TASKS-TR-001. Versão: 1.0.0. Resultado desta rodada será registrado em
`docs/ESPECIFICACAO-RESULTADO.md`; status aqui distingue mecanismo de piloto real.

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
| TR-10 comparar motores/frameworks | PLAN-TR-001 | Benchmark com Python/LangGraph/LangChain, versões e mesmos inputs | [T4 sintético concluído](../benchmarks/RESULTADO-T4.md); comparação probabilística e escolha T6 pendentes |
| TR-11 manter separação entrega/corpus | COM-05 | DELIVERED sem RAG; contrato IG-09 | Implementado o fluxo; liberação corpus não executada |

PDFs disponíveis e pt-BR escolhido; próxima execução depende de revisão do OCR,
inventário completo de blocos, além do motor/runtime e orçamento. Glossário v0.1.0
aprovado em T3-GLOSS-20261016-001. Não marcar
tarefa semântica concluída por teste de infraestrutura, Eval A ou Score L4.

## Continuidade T2 — 2026-10-15

| ID | Entrega / aceite | Estado |
|---|---|---|
| T2-01 | Protocolo por eixo, cenários/oráculos D01–D14 e P01–P04 | Documentado em [AVALIACAO-T2.md](AVALIACAO-T2.md); não executado |
| T2-02 | Repetições, teto sintético, parada e registro por tentativa | Controlador completo da matriz definida executado: cinco repetições e medições frias/quentes; ver resultado T4 |
| T2-03 | Adaptadores, fixtures, versões/locks/imagens e confinamento do protótipo | Protótipos, fixtures 8/80, adaptadores, locks e imagens validados na T4; wheelhouse offline separado não coletado |
| T2-04 | Amostra real, referência e orçamento linguístico | Bloqueado pelos insumos T3 |
| T2-05 | Campanhas, relatório comparativo e seleção T6 | [Campanha T4 executada](../benchmarks/RESULTADO-T4.md); piloto probabilístico e seleção não executados |
| T2-06 | Receipts/cursor/SQLite e smoke com retomada terminal/efeito incerto | T4: 30 retomadas pós-checkpoint sem duplicação e 30 bloqueios de efeito incerto; recuperação automática desse intervalo continua ausente |
| T4-01 | Matriz D01–D14, ordem, controles e recursos congelados | 465 verificações com resultados esperados; sem candidato interrompido |
| T4-02 | Cinco frios + vinte quentes por candidato/tamanho e seis warmups excluídos | 150 medições, medianas/extremos/IQR conferidos; sem seleção por score |


## Continuidade T3 — 2026-10-16

| ID | Entrega / aceite | Estado |
|---|---|---|
| T3-01 | PDF/hash e idioma | Quatro PDFs/344 páginas; hashes conferidos; destino pt-BR confirmado; inglês observado |
| T3-02 | Inventário contra fonte e piloto | 28 OCRs amostrais; quatro correções candidatas e nove registros visuais; recorte com 12 páginas de referência/nota; revisão independente, SRC-006 e blocos finais pendentes |
| T3-03 | Glossário aprovado | 20 termos e cinco identificadores v0.1.0 aprovados pelo usuário; decisão local T3-GLOSS-20261016-001 vinculada ao hash da proposta |
| T3-04 | Runs/plano congelado | Quatro CREATED com rascunhos; nenhum freeze; tools só de preparação no host |
| T3-05 | Modelo/runtime, referência/revisor e orçamento | Pendente; ver [preparação](T3-PREPARACAO.md) |
