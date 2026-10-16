# Auditoria de leitura, versões e continuidade dos agentes

Data:15/10/2026, America/Cuiaba; execução UTC16/10. Código examinado:
`8edbc469f55064f9480459b13491e8878337bcb6`. Escopo: verificar mecanismos existentes,
sem alterar política, launcher, hooks, contratos congelados ou traduções.

**Conclusão: não há garantia determinística de leitura e atualização por cada
operação dos agentes.** Existem controles reais de integridade/versão em parte
do fluxo de tradução; leitura por tarefa e manutenção de continuidade continuam
dependendo de instruções e da atuação do agente no host.

## Cobertura observada

| Documento | Leitura instruída | Controle efetivamente encontrado | Atualização após alteração no repo |
|---|---|---|---|
| `ROADMAP.md` e `CATÁLOGO.md` | Início de sessão no host; jobs usam contexto isolado | Fora do registro geral e do snapshot transportado; mudança aceita pela mesma run | Manual; nenhum gate de impacto/diff |
| Handoff histórico e atualizações de retomada | Navegação pelo catálogo, metadados e handoff | Recibos e hashes de entregas identificam snapshots; não há seletor/gate universal de handoff atual | Aditiva/manual; histórico deve permanecer íntegro |
| `atomic-spec.md` | Obrigatório para especificação de agentes/skills, não para toda operação | Referenciado, mas não faz parte do vínculo geral nem do contrato dos três papéis | Conforme impacto na metodologia, sem gate automático |
| `AGENTS.md` raiz | Entrada geral | Hash conferido contra registro e vinculado à run; texto transportado | Alteração exige registro e invalida run antiga; não autentica compreensão |
| `rag/traducao/AGENTS.md`, dois masters e manual | Leitura local obrigatória | Conteúdo transportado; não vinculado por hash ao manifesto inicial como os documentos gerais/specs | Mudança aceita na mesma run, com novo conteúdo no contexto |
| Specs/skills dos papéis | Contrato por papel | Hashes vinculados à equipe/run e reconferidos | Mudança invalida run; não exige atualização de roadmap/handoff |

A ausência dos documentos gerais de continuidade no container respeita a fronteira
atual, que não monta a raiz. Não é autorização para ampliar montagens. Um eventual
snapshot de continuidade precisa de contrato próprio e escopo por host/papel.

## Verificação executada

Trinta testes existentes passaram:23 de hooks/Eval e sete selecionados de
governança/contratos, sem falhas. As30 subverificações reportadas pelo pytest
nessas duas rodadas não são30 testes adicionais. As outras39 funções da suíte
local foram deselecionadas nessa seleção; não se repetiu a suíte completa888,
pois os controles de produção não foram alterados nesta auditoria.

Foram executadas21 sondagens identificadas, sobre cópias sintéticas temporárias:

- Quatro alterações de roadmap/catálogo/atomic-spec/handoff foram aceitas por
  `load_run`, mantendo o mesmo vínculo geral da execução.
- O contexto preparado não contém esses quatro documentos; contém quatro textos
  gerais registrados, incluindo o `AGENTS.md` raiz.
- Quatro alterações de instruções locais foram aceitas pela mesma run. Um novo
  `launch_command` incorporou o conteúdo alterado, sem invalidar o manifesto.
- Cinco alterações em documentos gerais registrados e uma em spec de papel
  foram bloqueadas, como controles positivos de integridade.
- Quatro chamadas do guard de escrita/comando foram permitidas sem qualquer
  evidência de leitura anterior; isso corresponde ao escopo atual desse filtro.
- A configuração de hooks só registra `PreToolUse` para Bash/Edit/Write e
  `PostToolUse` para Edit/Write. Não registra leitura, início ou término de sessão.
- Um processo real no Docker pinado, com rede desabilitada, terminou com código0
  executando somente um marcador. O processo não abriu contexto ou recibo de
  leitura. O launcher não exige essa confirmação do consumidor.

Essas sondagens demonstram lacunas, não21 proteções novas. `make feedback` passou
com lint, integridade e diff; ele não verifica continuidade. O pre-commit está
instalado neste checkout, mas seus checks não exigem sincronização desses quatro
documentos. O workflow CI contém testes/Score/Eval, sem gate de impacto documental;
sua execução remota e a proteção de branch não foram verificadas nesta rodada.

Os hooks `.claude/` são adaptadores de Claude Code. Testar suas funções não os
torna hooks automáticos deste cliente Codex. Esta auditoria não inspeciona os
mecanismos internos do cliente que possam carregar `AGENTS.md` automaticamente.

## Achados em aberto

| ID | Achado | Consequência |
|---|---|---|
| READ-001 | Sem controle transversal de versão consumida antes dos efeitos no host | Uma instrução de releitura pode ser ignorada ou ficar obsoleta |
| READ-002 | Continuidade não incluída no vínculo/snapshot dos jobs | Handoff/roadmap não são garantidos pelo hash geral; entrega de contexto não prova consumo |
| READ-003 | Instruções locais e masters sem vínculo inicial equivalente às specs | A mesma run pode receber instruções locais diferentes |
| READ-004 | Sem gate de impacto para atualização/dispensa por diff | Código pode mudar sem continuidade correspondente, apesar de feedback verde |

Também foi encontrado texto operacional antigo em “Onde vamos e próxima ação”
do catálogo e no próximo passo do roadmap, ainda pedindo resolver a redação da
ambiguidade já escolhida pelo usuário. Essa indicação foi corrigida nesta entrega;
o bloqueio histórico do piloto02 e os recibos anteriores foram preservados.
Os masters contêm descrições do estado inicial; não devem ser tomados isoladamente
como estado atual do documento ou prova de autorização de publicação.

## Critérios para fechar as lacunas

Proposta operacional para implementação posterior, ainda não aplicada:

1. Resolver conjunto obrigatório por tarefa/papel: entrada, roadmap, handoff atual,
   atomic-spec quando aplicável e documentos locais. Registrar caminho/hash e
   versão do executor em um recibo separado dos documentos normativos.
2. Antes de um efeito autorizado, comparar esse recibo com os arquivos atuais;
   mudança exige novo fornecimento do conteúdo. Isso prova entrega dos bytes ao
   consumidor quando mediada pelo executor, sem provar compreensão do LLM.
3. Vincular `AGENTS.md` local, masters e manual à execução e recusar drift. Cobrir
   alteração concorrente, remoção, symlink e execução legada sem migração silenciosa.
4. Validar o diff contra um mapa de dependências: documento afetado atualizado ou
   justificativa vinculada ao diff e ao parecer apropriado. Um campo “não se aplica”
   preenchido pelo próprio agente não autentica decisão nem adequação semântica.
5. Executar o gate no caminho real de escrita/finalização/publicação, com testes
   negativos de bypass. Hook optativo ou comando manual não garante universalidade;
   proteção do servidor exigiria configuração e evidência próprias.

Não reescrever `AGENTS.md`, atomic-spec ou handoff histórico a cada leitura.
Leituras exigem registro da versão quando houver esse mecanismo; alterações exigem
análise de impacto e atualização dos documentos pertinentes. A política conserva
aprovação de mudanças normativas; esta auditoria não cria uma nova política.

Proveniência: [registro técnico](auditoria-leitura-continuidade-20261015.json).
Scripts, logs e cópias de prova ficam na área ignorada
`rag/traducao/work/governance-read-audit-20261015/`. Nenhuma run do livro foi usada
nas sondagens. O estado T3, a revisão competente pendente e a ausência de aprovação
do novo piloto continuam conforme [relatório OCR](retomada/OCR-PROJECTION-2026-10-16.md).
