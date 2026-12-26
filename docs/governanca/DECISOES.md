# Decisões do Inteligência SOT

## DEC-GOV-001 — política geral e primeira implantação

- Data: 2026-10-09. Autoridade: usuário. Estado: APROVADA.
- Evidência: respostas explícitas nesta conversa: “Adotar as dez regras propostas,
  com versões e mudanças aprovadas por você”; “Governança geral e leitura dos agentes,
  ajustando e testando a compatibilidade do harness de tradução”; “Decisões separadas:
  tradução revisada e depois inclusão no corpus aprovada por você”.
- Versão aprovada: IG-01..IG-10, 1.0.0, em [POLITICA.md](POLITICA.md).
- Preferências: regras por etapa, entrada curta, leitura por tarefa/papel, bloqueios
  objetivos para efeitos críticos e aprovação humana de alterações de política.
- RAG: mostrar versões e conflitos com citações, sem escolher verdade por inferência;
  inclusão aprovada por documento/lote após testes e revisão. A aprovação de tradução
  e a aprovação de inclusão são atos distintos, vinculados aos artefatos correspondentes.
- Escopo autorizado agora: documentos gerais, leitura, registro, compatibilidade do
  selfcheck/loader, testes e atualização das instruções reutilizáveis do ambiente.
- Fora desta implantação: serviços RAG, modelos/bancos, envio de documentos,
  publicação Git, integração ao SOT e agentes novos.

## DEC-HARNESS-002 — controles de desenvolvimento e meta L4

- Data: 2026-10-09. Autoridade: usuário. Estado: AUTORIZADA.
- Evidência nesta conversa: “realize as configurações e diretrizes de boas práticas
  tanto do harness eval skill quanto de harness score. deixar o harness score em L4”;
  complemento explícito: “usar harness score de paladini”.
- Escopo: ferramentas pinadas de teste/lint/tipos/formato, hooks locais testáveis,
  workflow CI, pre-commit, leitura operacional e medição oficial da raiz com gate L4.
- Não altera IG-01..IG-10, papéis/limites de tradução, aprovação separada do corpus,
  autorizações de transmissão ou política de publicação. Não aprova cortes de
  conteúdo normativo pelo simples resultado de Score ou Eval.
- Os adaptadores Claude são locais ao projeto; sua configuração não instala hooks
  automáticos no Codex. O scanner mede estrutura; execução exige evidência própria.
- Propagação operacional: entrada raiz, matriz, skill local, guia, Makefile,
  sensores, testes e instruções do ambiente. Recalcular hashes dessas alterações
  autorizadas; snapshots antigos permanecem históricos e não são migrados.

## DEC-ENVIO-003 — enviar arquivos de desenvolvimento ao repositório

- Data: 2026-10-09. Autoridade: usuário. Estado: AUTORIZADA.
- Evidência explícita nesta conversa: “enviar os arquivos necessários para a raiz do repo”.
- Destino: `Andraus35/Inteligencia-SOT`, branch remota `main`, repositório confirmado
  privado na entrega anterior desta sessão. A base Git remota foi conferida antes
  de preparar o envio. Publicar somente fontes, configurações, governança e evidências
  técnicas necessárias; não publicar PDFs, execuções, caches ou decks locais do Eval.
- Não autoriza force-push, substituição de histórico, divulgação de credenciais,
  publicação do ambiente cloud ou liberação de corpus. A regra de aprovação humana
  de mudanças de política continua vigente.

## DEC-SPEC-004 — agentes, skills, benchmark e continuidade

- Data: 2026-10-09. Autoridade: usuário. Estado: AUTORIZADA para elaboração
  e integração operacional; não homologa ferramenta, tradução ou corpus.
- Evidência: “use a metodologia e as skills de especificação utilizadas no projeto
  SOT ENGINER. USE AGENTES PARALELOS PARA AGILIZAR”; escopo respondido:
  “ESPECIFICAÇÃO DOS AGENTES DE TRADUÇÃO E SUAS SKILLS DE USO”.
- Complementos: usar `atomic-spec.md` como referência; elaborar `ROADMAP.md`
  sequencial e `CATÁLOGO.md` com timeline/entregas/contexto de novas sessões;
  incluir LangGraph e LangChain no benchmark, escolhendo durante a especificação.
- Fase atual: somente tradução, buscando desempenho probabilístico e
  determinístico dos agentes/skills/frameworks; elaboração efetiva RAG depois.
- Escopo: método adaptado, specs dos três papéis, skills de uso, contexto/hash
  do harness, testes proporcionais, roadmap/handoff, protocolo comparativo e
  leitura/verificação independente em paralelo, respeitando máximo três ativos.
- IG-01..IG-10 permanece versão 1.0.0; não importa autoridade/aprovações do ZIP,
  regras de trading ou novas permissões. Sem instalação/execução de frameworks,
  PDF real, modelo, corpus ou transmissão por inferência.
- Propagar leitura operacional e hashes dos documentos gerais alterados;
  novas execuções vinculam specs/skills. Históricos/manifestos antigos não são
  migrados, sobrescritos ou apagados. Publicação técnica segue DEC-ENVIO-003.

## Registro e propagação

`registro.json` identifica versão, decisão e hashes dos documentos gerais carregados
e conferidos pelo harness. Não é assinatura de aprovação nem autenticação do usuário:
o coordenador confiável mantém o registro conforme a decisão real. A sandbox impede
escrita dos jobs nesse registro; ferramentas usadas diretamente no host continuam
sujeitas à autorização e às permissões de seu executor.

Documentos transportados: entrada da raiz, política, matriz de leitura e decisões.
Desde CTX-01, contratos são conferidos por hash no host e transportados no snapshot
de continuidade readonly; nenhum arquivo da raiz é montado diretamente nos jobs.
O contexto registra hashes de todos os documentos conferidos. O manifesto conserva
o hash do snapshot geral, e sua alteração exige nova execução, sem migração automática.
Execuções anteriores sem esse vínculo também exigem nova execução; seus arquivos
não são apagados. Os estados de tradução existentes não concedem aprovação ao corpus.

## Mudanças futuras

Propor texto, justificativa, escopo, compatibilidade, impacto em dependentes e testes.
Depois da aprovação real, registrar nova decisão/versão, propagar os documentos e
recalcular os hashes explicitamente. Não atualizar hashes apenas para fazer um gate
passar. Manter decisão anterior identificável pelo histórico e por registros aditivos.

Resultado técnico da implantação: ver [VALIDACAO.md](VALIDACAO.md). Validação técnica
não cria uma decisão humana nem comprova capacidade RAG ainda não implementada.

## DEC-CONTEXT-005 — hash, cache, continuidade e simetria

- Data:15/10/2026, America/Cuiaba. Autoridade:usuário; estado:AUTORIZADA.
- Evidência explícita: “implementar essa garantia por hash e cache”, pesquisa em
  repositórios/benchmark de harness cognitivo e operacional; complemento:
  “adicionar tambem garantia de simetria documental”.
- Escopo operacional: contexto/snapshots/cache por conteúdo, revalidação e gateway,
  vínculo de instruções locais e bootstrap, fatos/dependências/inversas, gate do
  índice Git e CI, testes adversariais, benchmark e startup reutilizável.
- IG-01..10 permanece1.0.0; três papéis de tradução e duas correções mantidos.
  Não autentica cognição, identidade/revisão humana, semântica universal, aprovação
  de tradução/corpus ou publicação de dados. Host/gateway não é quarto papel de job.
- Preservar recibos/snapshots/históricos antigos. Novos vínculos incompatíveis
  exigem nova execução; não recalcular selos de runs para esconder drift.
- Branch protection, bypass administrativo e ativação dos hooks no cliente
  dependem de mecanismo externo e evidência própria; não declarar universalidade.

## DEC-PROGRESS-006 — correção de achados, roteiro e memória

- Data:16/10/2026. Autoridade:usuário; estado:AUTORIZADA no escopo operacional.
- Evidência: “adicionar essas pendencias a um tipo de roteiro proprio de correção
  de achados para guiar agentes e ssessões. vamos resolver todas agora”;
  “O roadmap deve ser esse guia”; “cada nova sessão precisa ter contexto
  persistido, memoria persistida e saber exatamente por onde dar sequencia”.
- Escopo: reconciliar base preservando fontes/runs, corrigir CI, fila canônica de
  achados/dependências/evidências, memória/retomada/checkpoint, inventário de
  mecanismos, guarda de publicação técnica, testes e documentação D/P.
- Esclarecimento aditivo a DEC-ENVIO-003: README e documento-ativo.json já
  registram escolha pública do usuário em15/10 para código/documentação técnica.
  O destino desta manutenção é esse repositório técnico existente; não muda
  visibilidade, não publica dados e não altera a decisão histórica privada.
- Atualização do usuário: pacotes OCR/referência/glossário e ZIP de revisão
  existem em outra sessão; pendência é transferência privada e revisão, não
  recriação. Destino privado somente proposto, sem upload confirmado. Nenhum
  revisor humano designado; auditor bilíngue técnico pendente/pausado.
- IG-01..10 permanece1.0.0. Preservar históricos e dados; não conceder licença,
  competência humana, aprovação de fonte/tradução/corpus ou ativação de cliente
  por mecanismo local. Bloqueios externos ficam explícitos no roadmap.

## DEC-CONTEXT-007 — corpus isolado no gate de impacto

- Data:25/12/2026. Autoridade:usuário; estado:AUTORIZADA para correção em PR de
  rascunho, sem merge.
- Evidência: instrução desta sessão que autoriza a chave `isolated_prefixes` com
  `corpus/AGENTE_TRADING_FRACTAL_BTC/`, validação dos prefixos, dispensa do recibo
  apenas para diff integralmente isolado e testes de recusa.
- Impacto: reduz a obrigação de continuidade do host somente nesse prefixo; o
  histórico aplica os prefixos da política do topo (CTX-08 em CONTEXTO-SPEC).
- Não altera IG-01..10, hooks, papéis, governança do corpus nem aprovações.

## DEC-CONTEXT-008 — exceção de recibo para o squash do PR #6

- Data:26/12/2026. Autoridade:usuário; estado:AUTORIZADA em PR de rascunho.
- Evidência: o usuário escolheu “exceção só deste commit” após ser informado de que
  `main` falhava no gate e de que o #7 não fora mesclado.
- Escopo: somente `87112d46bc74dfead829d0497bfca5bb5b9c7a67`; tolera diferença apenas nas entradas do recibo sob o corpus
  isolado (CTX-09). Sem reescrita de histórico nem regra geral.
- Não altera IG-01..10, papéis, hooks ou aprovações.

## DEC-HOOK-009 — reparo do contexto desatualizado

- Data:26/12/2026. Autoridade:usuário; estado:AUTORIZADA para PR em rascunho, com
  revisão do usuário antes de qualquer merge.
- Evidência: o usuário aprovou “sim, PR separado” para que o reparo continue permitido
  sem afrouxar o restante, e escolheu revisar antes de mesclar.
- Escopo: isenção do comando exato `project_progress.py sync` (CTX-10).
- Limite: o comando isento executa o arquivo do repositório como ele está, inclusive
  editado; o mesmo já vale para `context_guard.py sync`. O hook não é sandbox.
