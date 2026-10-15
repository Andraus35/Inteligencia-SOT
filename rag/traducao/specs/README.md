# Especificações dos agentes e skills de tradução

Versão 1.0.0; contratos documentados e implementação parcial. Autorização de
especificar não é homologação de ferramenta, tradução ou corpus.

Para desenvolvimento, ler a [metodologia](../../../docs/ESPECIFICACAO-TRADUCAO.md).
Para atuar num job, ler governança obrigatória da etapa, contrato comum e somente
o aprofundamento do papel, além do plano/bundle reais:

| Papel | Spec | Skill de uso |
|---|---|---|
| coordenador | [COORDENADOR.spec.md](COORDENADOR.spec.md) | [translation-coordinator](../.agents/skills/translation-coordinator/SKILL.md) |
| tradutor | [TRADUTOR.spec.md](TRADUTOR.spec.md) | [translation-translator](../.agents/skills/translation-translator/SKILL.md) |
| auditor | [AUDITOR.spec.md](AUDITOR.spec.md) | [translation-auditor](../.agents/skills/translation-auditor/SKILL.md) |

[COMUM.md](COMUM.md) contém invariantes, efeitos e BASpecs compartilhadas.
[PLAN.md](PLAN.md) separa mecanismos existentes de escolhas pendentes;
[TASKS.md](TASKS.md) mapeia evidências e próximos passos;
[PESQUISA.md](PESQUISA.md) preserva origem da adaptação e conflitos de fonte.

O auditor especializa seu contrato com [HYBRID-REVIEW.spec.md](HYBRID-REVIEW.spec.md):
revisor adversarial com canais D/P separados, fonte antes do alvo e questões
pendentes bloqueantes. A spec adicional é transportada e pinada; mudança exige
nova run. Parecer interno não autentica revisão humana.

O contexto `agent_contract` contém documentos do papel e hashes; o manifesto
vincula o conjunto dos três contratos. Ausência ou mudança bloqueia a operação
afetada. Uma skill é procedimento, não agente adicional ou motor de tradução.

[MATURITY-EVALUATOR.spec.md](MATURITY-EVALUATOR.spec.md) e a
[skill do host](../../../.agents/skills/translation-maturity/SKILL.md) definem
avaliação permanente, independente e adversarial. O avaliador não integra o
contrato transportado do auditor nem altera permissões ou papéis dos jobs.

[WMT24PP-DIAGNOSTIC.spec.md](WMT24PP-DIAGNOSTIC.spec.md) especifica a execução
diagnóstica do benchmark público, com fonte-only no candidato, referências
separadas e baseline Marian bruto. Métricas automáticas não substituem MQM.

[RUN-PREFLIGHT.spec.md](RUN-PREFLIGHT.spec.md) automatiza o congelamento e a
conferência das entradas desses diagnósticos: vínculos dos subconjuntos,
contexto documental, metadados por papel e contagens derivadas. Não integra o
launcher nem aprova a tradução; versão/cronologia continuam não autenticadas.
