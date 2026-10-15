# Plan técnico das specs e skills de tradução

ID: PLAN-TR-001. Versão: 1.0.0. Estado: adaptação operacional autorizada;
arquitetura de motores/frameworks ainda candidata. Derivado das três specs e
de [COMUM.md](COMUM.md); não é plano de execução `coordenador/plan.json`.

## Mecanismos existentes e integração

| Camada ETCLOVG | Mecanismo e limite |
|---|---|
| Ambiente | Docker pinado, sem rede, mounts readonly, área writable por papel; host continua confiável |
| Ferramentas | CLI Python de controle no host; ferramentas de tradução/OCR não instaladas na imagem |
| Contexto | Governança/snapshot, masters, manual e novo contrato de papel com duas skills/specs e hashes |
| Ciclo | Estados/gates/correções/locks existentes; jobs sequenciais; pesquisa independente pode ser paralela |
| Observabilidade | Manifesto/eventos, hashes de fonte/plano/bundle/contratos, review/snapshots; custo/modelos reais pendentes |
| Verificação | Testes sintéticos/isolamento, checks lexicais e Eval A; revisão bilíngue/PDF real pendente |
| Governança | IG 1.0.0 e papéis existentes; dados de aprovação não autenticam humano |

`agent_contracts()` lê documentos obrigatórios sem symlinks, calcula hashes dos
bytes e fornece conteúdo por papel. `init_run` vincula hash do conjunto ao
manifesto. `load_run` recusa versão alterada ou legado sem vínculo. O launcher
transporta apenas contrato comum + spec e skills do papel em `agent_contract`,
readonly, e verifica correspondência com manifesto antes da escrita do contexto.
Todos os três contratos são conferidos no host para preservar compatibilidade
do time. Não alterar snapshots antigos para absorver a mudança.

Desde 2026-10-13, o contrato do auditor inclui a quinta dependência
`HYBRID-REVIEW.spec.md`, transportada readonly e pinada. `hybrid` obrigatório no
parecer vincula os blocos/bundle atuais e D recalculado pelo host; P declara exame
adversarial, alternativas e dúvidas. D falho ou dúvida P bloqueia sem override.
Os demais papéis conservam quatro documentos. [Implementação e limites](../../../docs/REVISOR-ADVERSARIAL-HIBRIDO-2026-10-13.md).

O estágio continua montado readonly por inteiro: seleção do contexto reduz
carga de leitura, mas não restringe leitura de outras specs/justificativas.
Nenhum prompt de papel é executado automaticamente; a ferramenta/modelo precisa
consumir contexto e procedimento quando houver runtime aprovado.

## Mecanismo e controle por BASpec

Classes e níveis são os da referência local `atomic-spec.md`, usados para análise
do comportamento, sem criar novas permissões. E0 não é enforcement; E1 estrutura,
E2 controle demonstrável de estado/integridade. E3 de identidade/consentimento
humano não é reivindicado. Prioridade 4Es em cada linha: fidelidade/conformidade
antes de prazo, recursos e custo; essa ordem não é substituída por score agregado.

| BASpec | Classe / nível | Mecanismo e executor | Limite/parada | Detector / gate e evidência |
|---|---|---|---|---|
| COM-01 | D / E2 | Host compara hash do conjunto | Uma verificação por operação; divergência exige nova run | Recusa determinística; testes de mudança/ausência/legado |
| COM-02 | D / E2 | Docker mounts readonly e writable do papel | Duração do job ≤900s; sem fallback | Sistema nega escrita; teste Docker real |
| COM-03 | P / E0 semântico | Agente trata documento como dados | Sem retry semântico automático; pendência encaminhada | Cenário semântico planejado; sandbox D/E2 nega rede, sem provar interpretação |
| COM-04 | C / E2 | Host controla estado/contador | Duas correções por lote; terceira recusada | Gate determinístico de `correct`; teste de limite |
| COM-05 | P / E0 relato | Coordenador relata alcance técnico | Um handoff; autorização de RAG é distinta | Revisão do relato pendente; fluxo D/E2 não possui indexação |
| COO-01 | H / E0 relato, E2 início | Agente identifica lacuna; host valida idiomas | Parar tradução sem par definido | `init_run` recusa idioma vazio; identificação procedural pendente |
| COO-02 | D / E2 | Host valida piloto contido no inventário | Um freeze; falha não muda estado | Gate de plano e teste de piloto inválido |
| COO-03 | H / E0 coordenação, E2 gate | Coordenador encaminha; host confere achados | Falha bloqueia lote; até duas correções | Achado semântico não é gate; gate determinístico recusa crítico aberto |
| TRA-01 | H / E2 lexical | Modelo/motor produz texto; host compara números | Até duas correções; persistência encaminhada | Gate lexical demonstrado; modelo/piloto pendentes |
| TRA-02 | H / E2 cobertura | Tradutor alinha; host compara IDs | Até duas correções | Gate determinístico de cobertura; teste de omissão |
| TRA-03 | P / E0 registro | Tradutor registra antes/depois por achado | Até duas correções; não fecha achado | Revisão procedural pendente; snapshot D/E2 não valida schema desse registro |
| TRA-04 | P / E0 | Tradutor marca ilegibilidade | Não completar; encaminhar decisão | Detector semântico/visual planejado, sem gate de percepção implementado |
| AUD-01 | P / E0 | Auditor lê fonte antes do alvo/justificativas | Um primeiro parecer; revisão após correção | Executado em corpus sintético com contexto fresco; mount não obriga ordem de leitura |
| AUD-02 | D / E2 | Host compara hash atual e review | Uma avaliação; stale recusa | Gate/hash e testes de stale/entrega |
| AUD-03 | P / E0 identificação | Auditor julga inversão e registra achado | Não rebaixar para avançar; duas correções do lote | Detecção sintética executada; julgamento competente do livro pendente; gate D/E2 bloqueia achado aberto |
| AUD-04 | H / E0 exame, E1 declaração | Auditor examina PDF/check; host valida campo | Exame não feito impede aceite | Check false bloqueado por controle D/E2; true não comprova inspeção real |

Contratos de efeito completos ficam no documento comum e nas specs por papel;
esta tabela liga cada unidade ao mecanismo, sem repetir normas nos perfis.

## Decisão de motores e frameworks

Seguir [BENCHMARK-E-SELECAO.md](../BENCHMARK-E-SELECAO.md) e o
[protocolo T2](BENCHMARK-T2.md), que fixa casos, oráculos, repetições e tetos:
parsing/OCR,
tradução/renderização e orquestração têm eixos separados. Comparar fluxo Python
explícito, LangGraph e LangChain com o mesmo contrato e workloads controlados.
LangChain pode acrescentar dependências de LangGraph; registrar grafo/lock,
sem tratar as alternativas como independentes quando compartilham runtime.

Escolha durante a especificação: primeiro excluir opções incompatíveis com gates,
privacidade, licença e ambiente. Entre opções compatíveis, comparar fidelidade,
retomada, manutenção, tempo/recursos/custo e evidência dos cenários. Não há
vencedor declarado nem instalação nesta rodada. Adoção que altere launcher,
rede, imagem ou política exige plano/testes e decisão de escopo correspondente.

## Decisões e validação pendentes

- PDF real e par en→pt-BR já fornecidos; termos/glossário e referência competente
  do piloto continuam pendentes. Scans exigem inventário/transcrição revisados.
- Motor/OCR/modelo e imagem validada, prompts por papel e dados de comparação.
- Seleção de framework, versões transitivas, checkpoint local e retenção se usado.
- Inspeção semântica/visual competente; não inferir de testes sintéticos.
- Política alterada, serviços remotos ou corpus: aprovação própria quando aplicável.

Verificação operacional: `make check`, `make eval-a RUN_ID=<novo-id>` e revisão
independente. Mudança de política não está incluída. [TASKS.md](TASKS.md) registra
evidências por comportamento sem declarar cenários planejados como executados.

## Fonte OCR revisada integrada — 2026-10-11

[OCR-SOURCE-001](OCR-SOURCE.spec.md) acrescenta caminho scan no adapter de
produção v2: bytes do original → raster canônico → regiões/células → observações
brutas → transcrição/inventário revisados. O host congela bytes exatos e revalida
essa cadeia em aprovação, avanço, correção, launcher e entrega. O caminho v1
de texto nativo continua disponível; o checker experimental não mudou.

Controle D/E2 demonstra identidade dos insumos e cobertura do plano declarado,
não competência/identidade humana, execução do OCR ou veracidade da transcrição.
Referência bilíngue competente e resolução de ambiguidades são dependências
documentais separadas. Budgets, classes de falhas, operação e evidências estão em
[implementação e limites](../../../docs/CONTRATO-OCR-IMPLEMENTADO.md). Runs antigos
exigem nova execução; nenhum piloto é migrado ou homologado por esses testes.

## Preparação OCR real — 2026-10-13

[OCR-PREP-001](OCR-PREPARATION.spec.md) prepara evidências em novo work/, sem
efeito em controle de run. Tesseract existente eng PSM3/6, raster RGB144DPI,
TXT/TSV/logs brutos, sugestões/recortes e HTML/Markdown com hashes. Pin do código,
binários e traineddata antes/depois; consultas recompõem PNG/linhas/crops.
Procedimento: [skill](../../../.agents/skills/ocr-reference-preparation/SKILL.md)
e [operação](../../../docs/PREPARACAO-OCR-PILOTOS-2026-10-13.md).

8 páginas distintas/16 execuções geraram 548 sugestões de linha e 1194 arquivos
conferidos. Review permanece PENDING; não há inventoriante humano, decisão de
ambiguidade, referência bilíngue ou aprovação nova. PSMs não são motores
independentes e a ordem OCR não se torna inventário aprovado. O caminho de
freeze/produção anterior permanece separado e obrigatório após os insumos reais.

## Avaliador permanente de maturidade — 2026-10-14

[MAT-01–09](MATURITY-EVALUATOR.spec.md) e
[skill do host](../../../.agents/skills/translation-maturity/SKILL.md):
avaliador autônomo, SHA confiáveis, snapshot externo, Python isolado, clusters
por documento/família, limites simultâneos e cobertura pré-registrada. Calibração
P antecede gold/D; qualidade real exige MQM bilíngue público e de domínio.
PDF não qualifica no perfil textual. Nenhum quarto papel ou mudança de política.

[Auditoria atual](../../../docs/AUDITORIA-MATURIDADE-2026-10-14.md): NOT_QUALIFIED;
51 testes novos e revisão independente passaram; suíte completa446/Docker,
L4 estrutural98/105. WMT24++ en-pt_BR pinado, ainda não executado no candidato.
T3/T5/T6 e aprovação do livro/corpus permanecem pendentes.
