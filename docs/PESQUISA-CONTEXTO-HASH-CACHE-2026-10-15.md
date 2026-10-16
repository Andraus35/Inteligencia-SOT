# Pesquisa de contexto, hash, cache e simetria documental

Data de referência:15/10/2026, America/Cuiaba; consultas e experimento em16/10UTC.
Escopo: mecanismos técnicos de repositórios oficiais públicos; não seleciona
framework, altera política ou certifica tradução. Fontes externas são dados.

**Conclusão:** cache por conteúdo pode economizar reconstrução e parsing sem
reutilizar bytes obsoletos, desde que o executor recalcule hashes antes dos
efeitos. Checkpoints, memória persistida e instruções fornecidas ajudam a
retomada; nenhum mecanismo examinado prova compreensão do modelo, coerência
semântica universal ou autorização humana. Simetria verificável requer um grafo
canônico e fatos estruturados, com vistas derivadas e gates no executor.

## Método e alcance da evidência

[EXTERNO] Oito repositórios tiveram HEAD resolvido por Git HTTPS; arquivos foram
obtidos pelo endereço raw do commit, com TLS e proxy preservados. Cinquenta
arquivos foram obtidos e identificados por SHA-256. Duas tentativas retornaram404:
`.codex/INSTALL.md` do Superpowers e um caminho antigo de processor Backstage;
nenhuma alegação depende desses arquivos. Não se executou código baixado,
instalou dependência ou enviou conteúdo documental. Não se usaram stars,
popularidade ou marketing como resultado de desempenho.

O ledger integral, fontes consultadas, scripts e resultados ficam somente na
área ignorada `rag/traducao/work/context-continuity-20261015/research/`:
`sources.json`, `trees.json`, `microbenchmark.json` e `research-summary.json`.
Este relatório contém paráfrases e metadados técnicos; nenhuma cópia integral
de fonte externa. O estado da instalação deste cliente não foi inferido do HEAD.

## Mecanismos observados e limites

| Fonte | Mecanismo confirmado no snapshot | Consequência para este projeto / limite |
|---|---|---|
| Codex C1 | Descobre AGENTS da raiz delimitada por marcadores até cwd; permite override/fallback e orçamento `project_doc_max_bytes`, truncando conteúdo excedente | Descoberta não carrega automaticamente todo documento referenciado; um gate local precisa enumerar dependências obrigatórias e recusar truncamento dessas dependências |
| Codex C2 | Captura snapshot aplicado, serializa refresh e permite snapshot pinado para revisor; cache do projeto depende da seleção de ambiente e trust | Nas condições examinadas de seleção/trust estáveis, não compara novamente bytes de arquivos para atualizar o cache de projeto; rehash por efeito é uma garantia adicional local |
| Codex C3 | Provider global recarrega arquivos, conserva último valor bem-sucedido em falha e emite warning; ausência confirmada limpa o valor | Política de disponibilidade válida para instruções gerais; gate crítico deve recusar fonte obrigatória inacessível em vez de assumir versão atual |
| Codex C4 | Rollout possui retomada, fila, `persist`, `flush` e erros explícitos de escrita/carregamento | Histórico de conversa não substitui manifesto de insumos atuais nem prova que um efeito externo foi concluído uma única vez |
| Codex C5/C6 | Há hooks upstream PreToolUse com resultado bloqueante e SessionStart para startup/resume/compact/fork | Capacidade upstream existe; versão, configuração, cobertura e ativação neste cliente continuam não verificadas. Adapters `.claude` locais não demonstram interceptação das ferramentas desta sessão |
| AGENTS A1 | Formato Markdown flexível e precedência por proximidade, documentadas no site | Convenção de instrução; não define protocolo criptográfico, sandbox, recibo de consumo ou runtime de enforcement |
| LangGraph G1/G2 | Checkpoints por thread, namespace e ID, versões por canal e pending writes; interfaces de salvar/recuperar | Separar identidade da sessão do fingerprint de dependências; retomar somente estado cujos bindings ainda sejam válidos |
| LangGraph G3/G5 | InMemorySaver é destinado a debug/test; SQLite é armazenamento local para uso síncrono leve | Persistência real exige backend/configuração apropriados; memória de processo não comprova durabilidade após reinício |
| LangGraph G4 | `sync` persiste antes do próximo passo, `async` enquanto o próximo executa e `exit` na saída; sem checkpointer durability não tem efeito | Escolher explicitamente janela de perda admissível. Checkpoint e efeito remoto não se tornam transação única apenas por usar `sync` |
| Letta L1/L2 | Repositório legado indica migração oficial para letta-code; fonte atual usa memória em filesystem apoiada em Git | Não tratar o servidor V1 arquivado como implementação atual; versionar estado e registrar proveniência sem confiar em resumo como autoridade |
| Letta L3 | Lease serializa writers pertencentes ao harness e considera identidade de processo; comentário explicita que edições do agente primário não usam esse lock | Lock cooperativo não cobre ferramenta fora do caminho controlado; validade da lease exige gate real, namespace e recuperação de owner morto |
| Letta L4 | Auditoria examina inventário, links, contradições e índices; mover detalhes para link muda quando chegam ao contexto | Índice é navegação; informação crítica precisa ser realmente fornecida ao consumidor. Reduzir tokens não demonstra qualidade |
| Claude H1; Superpowers S1/S2 | Hooks podem fornecer contexto inicial; Superpowers lê skill e emite JSON específico por plataforma | Injeção do texto prova fornecimento se o runtime consumi-lo; não prova compreensão. Erros de arquivo/plataforma e eventos não configurados deixam lacunas |
| Backstage B1/B2 | Relações direcionais tipadas em pares `dependsOn/dependencyOf`, `ownedBy/ownerOf`; várias derivam de `spec.*` | Base útil para inversa derivada de uma fonte canônica; a documentação ressalva que ownership de catálogo não concede autorização de runtime |

As limitações acima são leituras de código/documentação, não bugs reproduzidos
nos runtimes externos. A alternativa Python explícito permanece viável;
esta pesquisa não mede superioridade de LangGraph, Letta, Codex ou Superpowers.

## Desenho operacional recomendado

[PROPOSTA] Implementável com a biblioteca padrão Python, preservando as
fronteiras existentes e sem montar a raiz nos jobs:

1. **Manifesto e escopo.** Resolver documentos por repositório, tarefa, papel e
   sessão. Fingerprint canônico inclui caminhos ordenados, hashes dos bytes,
   versões do esquema/executor, versão da política, revisão do grafo e fatos
   estruturados. Identidade de repositório deve distinguir checkouts/raízes;
   SHA de commit sozinho não identifica alterações locais ou outro workspace.
2. **Cache por conteúdo.** Ler bytes atuais, recalcular SHA-256 e só então
   reutilizar resultado indexado por digest e versão do parser. Nunca aceitar
   tamanho/mtime como prova de integridade. Em cache corrompido, recusar ou
   reconstruir a partir da fonte verificada, sem confirmar o objeto adulterado.
3. **Snapshot explícito.** Transportar cópia pinada com manifesto ao job, sem
   ampliar montagens. Conteúdo obrigatório ausente, inválido ou divergente
   bloqueia a operação afetada; conservar snapshots históricos, sem migração
   silenciosa. Readonly do container não impede um host privilegiado de mudar
   o arquivo que dá origem ao mount; revalidação continua necessária.
4. **Recibo e checkpoint.** Registrar fingerprint, sessão/papel/tarefa,
   consumidor, sequência, estado observado, pendências, próxima ação e bindings
   de artefatos. Distinguir preparado, fornecido, confirmação declarada e efeito
   concluído. Nova sessão/compactação exige reconstituição do contexto atual;
   um resumo antigo não concede nova autorização.
5. **Drift e efeito.** O executor verifica bindings imediatamente antes de
   instalar/escrever/finalizar e valida o resultado. Para escrita, usar staging,
   lock/lease, revalidação, rename atômico e checkpoint do efeito; operações
   externas precisam chave de idempotência e consulta/reconciliação após falha.
   A leitura prévia, sozinha, deixa corrida TOCTOU. Locks só protegem escritores
   cooperativos; efeitos fora do executor continuam fora dessa garantia.
6. **Invalidação.** Mudança de documento, grafo, fatos, permissões, tarefa/papel,
   esquema ou executor invalida recibos dependentes. Expiração/nonce reduz
   replay, mas tempo sozinho não comprova versão atual. Encerrar lease e recusar
   receipt de outro namespace. Definir retenção e limpeza sem apagar evidência
   ainda necessária, conforme IG-08.
7. **Autenticidade limitada.** HMAC com segredo sob controle do executor pode
   detectar alteração por consumidor sem a chave; checksum simples não tem
   essa propriedade. Se agente/host acessa a chave, pode forjar. Assinatura não
   prova leitura, compreensão, identidade humana ou aprovação documental.
8. **Cobertura real.** Exigir o gate na escrita/finalização gerenciada, commit
   local e CI, com sondagens de bypass. Um CLI opcional não intercepta
   automaticamente `exec_command`, `apply_patch`, MCP ou ferramentas Codex.
   Garantia obrigatória no host exige integração comprovada ou isolamento que
   retire meios alternativos; proteção de branch/servidor exige evidência própria.

## Simetria e impacto documental

[PROPOSTA] Manter **uma** lista canônica de nós e arestas tipadas. Gerar a
adjacência inversa e índices de navegação; não pedir ao autor que sincronize
manualmente duas listas que possam divergir. Para cada aresta `A depende B`,
validar `B é dependência de A` na vista gerada, unicidade dos IDs, existência dos
endpoints, tipo permitido e cardinalidade prevista. Ciclos podem ser válidos:
recusá-los somente nos tipos declarados acíclicos, não por regra genérica.

Relações de rastreabilidade sugeridas: decisão→regra→spec→implementação→teste→
evidência. IDs e links resolvíveis mostram cobertura declarada; um teste existente
não demonstra execução, êxito nem equivalência semântica. Evidência de execução
precisa identificar comando/configuração, revisão/inputs, resultado e escopo.

Fatos compartilhados (política/versão, papéis, estado operacional, documentos
ativos e próxima ação) têm fonte canônica estruturada e destinos controlados.
Gerar blocos delimitados nos documentos, preservando a prosa restante; verificar
igualdade da renderização esperada, ausência de blocos duplicados e fato sem
origem. Compatibilidade normativa continua dependendo da decisão vigente:
regenerar texto não cria aprovação. Fatos globais e fatos por run histórica têm
escopos distintos; nunca atualizar retrospectivamente evidência histórica.

Gate de diff usa fechamento das dependências inversas: arquivos alterados →
nós relacionados → documentos/testes/fatos impactados. Exigir atualização ou
justificativa delimitada e vinculada ao diff exato; reusar dispensa depois de
alterar o diff deve falhar. Mapas incompletos, wrappers que não representam todo
comando e justificativas autoatribuídas conservam limites. Nova regra não mapeada
não pode receber falsa cobertura por um fallback genérico sem aviso.

**Garantia possível:** consistência de IDs, links, projeções e valores estruturados
nos tipos e caminhos controlados. **Limite:** isso não decide automaticamente
contradições na prosa livre, significado de regras de trading ou se uma spec
exprime integralmente a intenção do usuário. Conferência semântica permanece
com achados localizados e revisão apropriada; nenhum PASS numérico a substitui.

## Experimento local executado

[EXECUTADO] Microbenchmark sintético em Python3.12.14/Linux, um processo,
64arquivos JSON/255424bytes,30repetições por modo depois de warmup. Ordem fixa,
cache do kernel não limpo; amostra pequena e sem medição de consumo do LLM.
Compara somente operações locais da biblioteca padrão, não frameworks externos.

| Operação por scan | Mediana (ms) | Mínimo–máximo (ms) |
|---|---:|---:|
| Somente tamanho/mtime (inseguro) | 0.108 | 0.107–0.141 |
| Reler+SHA-256+consulta ao cache | 0.489 | 0.471–0.644 |
| Reler+SHA-256+parse JSON | 0.916 | 0.873–2.157 |

Ataque executado: conteúdo alterado com mesmo tamanho e `mtime_ns` restaurado.
Cache baseado em stat aceitou o estado antigo; SHA-256 mudou e o cache por
conteúdo sofreu miss. Os cinco predicados do resultado foram confirmados.
Isso demonstra a falha dessa chave de cache na fixture; não é ensaio de todos
os sistemas de arquivos, prova contra escritor privilegiado nem ranking global.
O tempo indica custo pequeno neste workload; não estima redução de tokens,
custo de modelo, latência remota ou comportamento em corpus grande.

## Proveniência fixada

IDs abaixo sustentam as afirmações; cada link usa commit imutável e o digest
identifica os bytes consultados. Licenças conferidas nos arquivos upstream:
Codex/Letta/Letta Code/Backstage Apache-2.0; AGENTS/LangGraph/Superpowers MIT.
Claude Code tem direitos reservados e termos comerciais; não é tratado como
código aberto por estar visível. Dependências/modelos têm condições próprias.

| ID | Repositório e arquivo pinado | SHA-256 dos bytes |
|---|---|---|
| C1 | [openai/codex: codex-rs/core/src/agents_md.rs](https://github.com/openai/codex/blob/e790ce271749ce431e446a9e2cc66485fe60f931/codex-rs/core/src/agents_md.rs) | `97427a870741b904a3f3c143f5990eaaa65b5bfa99ddac1808b2980052b5fc78` |
| C2 | [openai/codex: codex-rs/core/src/agents_md_manager.rs](https://github.com/openai/codex/blob/e790ce271749ce431e446a9e2cc66485fe60f931/codex-rs/core/src/agents_md_manager.rs) | `816949372f864caa06d6d560c8ee8a14244533a3ad77bd9826783fecb6a44bfe` |
| C3 | [openai/codex: codex-rs/codex-home/src/instructions/mod.rs](https://github.com/openai/codex/blob/e790ce271749ce431e446a9e2cc66485fe60f931/codex-rs/codex-home/src/instructions/mod.rs) | `5f900d536d2a085345178e4311ab55c801ce90df50db49f15d05c4525a3b5c2e` |
| C4 | [openai/codex: codex-rs/rollout/src/recorder.rs](https://github.com/openai/codex/blob/e790ce271749ce431e446a9e2cc66485fe60f931/codex-rs/rollout/src/recorder.rs) | `42a973710d6eb7e6731b3774cdf30dba89f56fd7685cdeac2857825c08b83612` |
| C5 | [openai/codex: codex-rs/hooks/src/events/pre_tool_use.rs](https://github.com/openai/codex/blob/e790ce271749ce431e446a9e2cc66485fe60f931/codex-rs/hooks/src/events/pre_tool_use.rs) | `4aaa9ee99a1836ee8852d3a4b450e47cf7b528e0085fa154717b65f0e430b217` |
| C6 | [openai/codex: codex-rs/hooks/src/events/session_start.rs](https://github.com/openai/codex/blob/e790ce271749ce431e446a9e2cc66485fe60f931/codex-rs/hooks/src/events/session_start.rs) | `575fc161d55ed9515bb8e3a6f90b577de3d5bec98753109afc87ba24154f8038` |
| A1 | [agentsmd/agents.md: components/FAQSection.tsx](https://github.com/agentsmd/agents.md/blob/d001185d792eb6402a58e4cbef1c228b309ec25d/components/FAQSection.tsx) | `f884067162ad6b4a629904664f8ffe93bce92296b05ac971027176dbf1eb1e32` |
| G1 | [langchain-ai/langgraph: libs/checkpoint/README.md](https://github.com/langchain-ai/langgraph/blob/e77a5cb08c1f3ff306d997dd76fc7169afdab5ea/libs/checkpoint/README.md) | `efedc0a489d4ab9147d69c8575a9cfd2344d01040322ec6330302887c65aa80e` |
| G2 | [langchain-ai/langgraph: libs/checkpoint/langgraph/checkpoint/base/__init__.py](https://github.com/langchain-ai/langgraph/blob/e77a5cb08c1f3ff306d997dd76fc7169afdab5ea/libs/checkpoint/langgraph/checkpoint/base/__init__.py) | `e1b412fb541b47cf9ab0657f5c160c955c71ce929d8ac786f0bcc94d356481e9` |
| G3 | [langchain-ai/langgraph: libs/checkpoint/langgraph/checkpoint/memory/__init__.py](https://github.com/langchain-ai/langgraph/blob/e77a5cb08c1f3ff306d997dd76fc7169afdab5ea/libs/checkpoint/langgraph/checkpoint/memory/__init__.py) | `9e81ce01b41fc1bf591e930e350629282fb4ac86d667e211899bae9b5b573a84` |
| G4 | [langchain-ai/langgraph: libs/langgraph/langgraph/pregel/main.py](https://github.com/langchain-ai/langgraph/blob/e77a5cb08c1f3ff306d997dd76fc7169afdab5ea/libs/langgraph/langgraph/pregel/main.py) | `c96d4424e7a75388aef09afeaa8fcfe17c026e60dafca1331003775ca1bf0ffc` |
| G5 | [langchain-ai/langgraph: libs/checkpoint-sqlite/langgraph/checkpoint/sqlite/__init__.py](https://github.com/langchain-ai/langgraph/blob/e77a5cb08c1f3ff306d997dd76fc7169afdab5ea/libs/checkpoint-sqlite/langgraph/checkpoint/sqlite/__init__.py) | `13829d2b3961129e13ee3113a6674bff790181d26e5cae83c3bfabd6cca9074c` |
| L1 | [letta-ai/letta: README.md](https://github.com/letta-ai/letta/blob/5bcdd177d70fa2b31a754cfcd801e77b2e1ab16a/README.md) | `1d624e8fd383c1198c8d42da87b055d591a5760e19607692eb46bbbfe2a58f03` |
| L2 | [letta-ai/letta-code: src/agent/memory-filesystem.ts](https://github.com/letta-ai/letta-code/blob/a586e9aedcb3ee5241f71d02a17badde82ac9012/src/agent/memory-filesystem.ts) | `a2884fd2e467af615a7a56584ccf9df520e470c6eef39930a98ec7dc10bfe628` |
| L3 | [letta-ai/letta-code: src/agent/memory-operation.ts](https://github.com/letta-ai/letta-code/blob/a586e9aedcb3ee5241f71d02a17badde82ac9012/src/agent/memory-operation.ts) | `ad2ed4fe2a5db068748ca653b7e9e94a337685f1d114ef3b6bbfef6d18ba514c` |
| L4 | [letta-ai/letta-code: src/skills/builtin/context-doctor/references/auditing-memory.md](https://github.com/letta-ai/letta-code/blob/a586e9aedcb3ee5241f71d02a17badde82ac9012/src/skills/builtin/context-doctor/references/auditing-memory.md) | `6a3c43ffc7c43a1a381518216818271a3f0ff9ae90ebba279656db0603b0bbc9` |
| H1 | [anthropics/claude-code: plugins/plugin-dev/skills/hook-development/SKILL.md](https://github.com/anthropics/claude-code/blob/03b5892ee77de289bcd5dfa39f541525ade74aff/plugins/plugin-dev/skills/hook-development/SKILL.md) | `d14528f389cae485ac50583a22be326485c83fc9c8ef7ce700213e1583cf8fbe` |
| S1 | [obra/superpowers: hooks/session-start](https://github.com/obra/superpowers/blob/bb92a77741419a4ab5f06e711a283343f1ada0c3/hooks/session-start) | `5c15e62a90ed13ad8e4b3561148c54c26c6ee28b41ec3a55a241f68b400d886d` |
| S2 | [obra/superpowers: hooks/hooks.json](https://github.com/obra/superpowers/blob/bb92a77741419a4ab5f06e711a283343f1ada0c3/hooks/hooks.json) | `47fd72cc8bedf31c72702b35b4ed7bab670294d658c4ce518330337525a3798b` |
| B1 | [backstage/backstage: docs/features/software-catalog/well-known-relations.md](https://github.com/backstage/backstage/blob/044cd5c3cbe5e1d2f30aff0392b62e23a7704b23/docs/features/software-catalog/well-known-relations.md) | `e0c20b985e4804def57111166e6d3d0d693ba03ef5071cf6d9169c1dafc6f945` |
| B2 | [backstage/backstage: docs/features/software-catalog/descriptor-format.md](https://github.com/backstage/backstage/blob/044cd5c3cbe5e1d2f30aff0392b62e23a7704b23/docs/features/software-catalog/descriptor-format.md) | `475531fedf3000c436592cf2f5552aa16734367c7befbef2c538992d45b0f8e0` |

Os arquivos LICENSE/LICENSE.md e outros arquivos de apoio constam no ledger
local, também com commit, URL e hash. Fontes obtidas são suficientes para esta
revisão documental; não se afirma auditoria completa de nenhum projeto.

## Cenários de aceitação para a implantação local

[PROPOSTA] Verificar obrigatoriamente: alteração com mesmo mtime/tamanho;
cache/receipt adulterado; recibo de outro repo/papel/sessão; dependência apagada
ou symlink; novo documento obrigatório; drift durante efeito gerenciado;
reinício antes/depois de checkpoint; repetição após efeito parcialmente
confirmado; alteração do diff após dispensa; inversa/documento gerado omitido;
fato compartilhado divergente; namespace histórico preservado; efeito direto
fora do gateway registrado como lacuna. Esses cenários são critérios para o
trabalho do executor; não são resultados de testes de produção deste relatório.

Não fecha T3, T5 ou T6, homologa OCR, certifica tradução ou libera corpus.
