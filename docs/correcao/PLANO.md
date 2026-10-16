# Correção de achados e progressão — 16/10/2026

Autorização: solicitação atual de resolver os achados, tornar o roadmap o guia
sequencial e persistir contexto/memória entre sessões. IG-01..IG-10 permanece1.0.0.

A implantação segue a ordem: preservar/reconciliar versões → corrigir ambiente
CI → fila canônica de achados e componentes → memória técnica e retomada por
sessão → integração dos checks → revisão adversarial → validação/publicação.

| Faixa | Mecanismo determinístico D | Revisão probabilística P / decisão externa |
|---|---|---|
| Sequência | IDs, dependências acíclicas, estados, responsável, evidências por hash, próximo item executável | Verificar se a prioridade e os critérios resolvem o problema real |
| Roadmap | Projeção da fila canônica, recusa de resumo divergente, links e simetria CTX-01 | Revisar coerência/coesão da prosa e conflitos não modelados |
| Componentes | Todo helper ativo tem finalidade/dono/ciclo de vida e tarefa de uso; histórico fica explícito | Julgar utilidade, redundância e custo de manutenção, sem apagar por inatividade |
| Sessões | Abrir contexto atual, conferir remoto, emitir memória/next, recibo e checkpoint; recusar drift | Agente declara dúvidas, decisões e limites; nenhuma prova de compreensão por hash |
| CI | Provisionar ferramentas documentais, preflight e checks obrigatórios | Falha de ambiente não vira skip nem aprovação semântica |
| Fonte/tradução | Hash, cobertura, contratos e gates existentes | OCR/gold/regras críticas exigem revisão competente real |

Critérios de fechamento: evidência verificável e escopo atual; não basta um campo
closed ou nota alta. Bloqueios externos ficam explícitos com ação necessária;
a fila seleciona trabalho independente autorizado, sem dispensar a dependência.
Não há garantia universal de semântica/cognição, ativação automática no Codex ou
transporte de dados privados por Git. Memória pública só contém metadados técnicos.

## Implantação e prevenção

- Spec comportamental: `../PROGRESSAO-SPEC.md`; fila/Tasks:
  `../progresso/estado.json`; fatos canônicos: `../progresso/memoria.json`;
  inventário vivo: `../progresso/componentes.json`. Projeções ficam no ROADMAP e
  `../MEMORIA-PROJETO.md`, revalidadas em make, pre-commit, CI e snapshot CTX.
- Alteração de registro exige revisão maior; IDs conhecidos não desaparecem.
  Checkpoints são exclusivos por ID e serializados com lock não bloqueante;
  concorrência é recusada e requer nova tentativa após revalidar. Cadeia completa
  é conferida por hash, com limite explícito de256 checkpoints por cadeia. Antes
  desse limite, especificar arquivamento/continuidade com referência verificável;
  não truncar ou apagar silenciosamente a memória.
- Revisão contextual: confrontar a finalidade de cada mecanismo com consumidores
  reais e o critério do achado; registrar achados e contraprovas antes de corrigir.
  Esta implantação recebeu revisão independente somente de metadados/código, sem
  livros, edição pelo revisor, push ou aprovação humana.
- Publicação verifica índice e todos os commits novos. O workflow usa a base do
  evento para cobrir commits intermediários; o publicador fixa OIDs e destino
  efetivo e recusa checkout alterado. CI após push é detecção, não barreira prévia
  administrativa; segredos/texto protegido em formato permitido exigem revisão.
- Ambientes separados e retenção: `AMBIENTES.md`. Pendências externas:
  `BLOQUEIOS-EXTERNOS.md`. Ausência de licença geral explícita em `../../NOTICE.md`
  não concede nova licença nem exige inventar um tipo.

Critério de entrega técnica: testes de progressão/publicação, suíte Docker,
governança/CTX, lint/tipos/formato, L4 e uma nova execução CI. Só fechar cada
achado pelo escopo comprovado; manter AG-03/07/08 bloqueados quando faltarem
transferência, competência humana ou ação administrativa real.

O relatório de auditoria é um snapshot anterior às correções. O estado atual de
cada achado pertence à fila canônica e à sua projeção no ROADMAP; não reescrever
o relatório histórico para aparentar que os problemas nunca ocorreram.
