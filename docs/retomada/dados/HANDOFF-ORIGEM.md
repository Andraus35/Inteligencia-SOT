# Handoff atual — entrada operacional

Documento ativo: Evidence-Based Technical Analysis, inglês→pt-BR.
Etapa:T3. Novo piloto não aprovado; corpus não aprovado; maturidade98% não qualificada.

Preparação fonte:79 regiões/137 IDs e diagnósticos internos completos. OCR bruto
tem20 defeitos observados; duas falhas numéricas críticas foram recusadas por D.
Revisão interna não é gold competente. A frase sobre volatilidade já foi decidida.
Manter fontes/rasters/relatórios em área privada; Git público recebe só técnica.

Próximos passos: revisão competente OCR/ordem editorial, referência/glossário;
novo plano/configuração e piloto sem críticos/maiores abertos. Históricos intactos.
Partes2/4 ausentes não bloqueiam esse piloto e continuam pendentes para livro inteiro.

Desenvolvimento CTX-01 implementado e validado:996 testes, revisão independente
85/85 e cinco famílias corrigidas; Score L4,98/105. Simetria estrutural/factual
não certifica coerência semântica. Evidências na [validação atual](CONTEXTO-VALIDACAO-2026-10-16.md)
e no [procedimento](CONTEXTO-OPERACAO.md). Maturidade da tradução permanece
NOT_QUALIFIED no replay existente; o piloto real continua pendente emT3.

Referências: [catálogo](../CATÁLOGO.md), [roadmap](../ROADMAP.md),
[OCR atual](retomada/OCR-PROJECTION-2026-10-16.md),
[handoff histórico](HANDOFF-PROXIMA-SESSAO-2026-10-15.md),
[auditoria de leitura](AUDITORIA-LEITURA-CONTINUIDADE-2026-10-15.md).

Preparação T3 consolidada: [pacote para revisão competente](retomada/T3-REVISAO-2026-10-16.md). V2 tem102 arquivos/137IDs, referência e glossário existentes,90PNG e relações navegáveis; auditoria técnica750 verificações/16negativos. OCR bruto e aprovações seguem pendentes. Entrada privada: rag/traducao/work/t3-review-ready-20261016-v2/INICIAR-AQUI.md; ZIP privado disponível no mesmo work/.

## Pausa solicitada e demanda para a próxima sessão — 16/10/2026

**PAUSADO por solicitação do usuário.** A última instrução foi registrar esta
pendência para a próxima sessão. Não iniciar pesquisa, implementação ou nova
tradução até a retomada. O trabalho abaixo foi solicitado, mas ainda não executado.

Demanda: criar/especializar um **revisor bilíngue técnico inglês→pt-BR**,
adversarial e independente do tradutor, com harness próprio. Permitir raciocínio
probabilístico contextual para análise e hipóteses; controlar skills, efeitos e
gates por mecanismos determinísticos testáveis e rastreáveis. Garantir coesão,
coerência e simetria com a arquitetura/documentação do projeto. Pesquisar estado
da arte, melhores práticas e benchmarks para fundamentar esse modelo de agente.

### Ponto de partida e limites

- Já existe auditor híbrido: `rag/traducao/specs/HYBRID-REVIEW.spec.md`,
  `scripts/translation_hybrid_review.py` e
  `docs/REVISOR-ADVERSARIAL-HIBRIDO-2026-10-13.md`. Inspecionar e estender o papel
  auditor existente; evitar duplicação e quarto papel. Preservar máximo de três
  agentes ativos e duas rodadas de correção. A demanda autoriza revisão independente.
- A skill `.agents/skills/translation-specification/SKILL.md` e `atomic-spec.md`
  orientam Spec/Plan/Tasks e revisão independente. Ler governança e contratos
  vigentes, reabrindo contexto por hash antes de alterações.
- Separar parecer do agente, checks estruturais e aprovação humana. O master
  ainda exige revisão humana das regras críticas; não registrar agente como
  humano nem inventar competência, gold, identidade de modelo ou aprovação.
  Eventual alteração dessa regra precisa de proposta explícita e decisão real.
- Não houve nova pesquisa externa, novo harness, teste probabilístico ou
  implementação dessa especialização antes da pausa. A capacidade existente
  não comprova a eficácia do novo desenho solicitado.

### Sequência recomendada ao retomar

1. Inspecionar auditor, launcher, skills, contratos e avaliador de maturidade
   existentes; mapear capacidades implementadas e lacunas reais.
2. Pesquisar fontes primárias e repositórios com versões/commits e licenças;
   comparar MQM/WMT, avaliação por LLM, vieses de juiz e revisão adversarial.
   Tratar esses nomes como candidatos de pesquisa, sem alegar pesquisa concluída.
3. Especificar harness independente, isolamento do tradutor, leitura fonte/alvo
   antes das justificativas, evidência localizada, incerteza e proveniência.
   Distinguir raciocínio livre dos contratos verificáveis de entrada/saída e efeitos.
4. Implementar a especialização integrada, com gates que recusem falhas
   determinísticas mesmo diante de parecer probabilístico favorável. Manter
   versões de modelo indisponíveis como null e declarar limites da independência.
5. Validar com revisão independente e novos casos controlados de erros e textos
   corretos: falsos positivos/negativos, sinais, números, modalidade, omissões,
   notas, figuras, relações e injeção de instruções. Separar desenvolvimento,
   calibração e holdout, sem reaproveitar dados expostos como teste cego.
6. Atualizar Spec/Plan/Tasks, skills, catálogo, roadmap e este handoff; rodar
   verificações exigidas antes de integrar. Só então revisar o pacote T3 com o
   agente e distinguir esse parecer das aprovações ainda necessárias ao piloto.

### Continuidade material e publicação pendente

Pacote privado pronto: `rag/traducao/work/t3-review-ready-20261016-v2/INICIAR-AQUI.md`.
Manifesto SHA256: `026c380c0c063dde6804aef6ade05b633e25fe58530025e3680fd82b6614d944`.
ZIP privado: `rag/traducao/work/t3-review-ready-20261016-v2.zip`;
SHA256: `5d272f77cf230c10be12d9b1cb9626b81e5e276f32844deb8b64a23a8c0db20d`.
Detalhes e escopo da auditoria em [preparação T3](retomada/T3-REVISAO-2026-10-16.md).
Um clone Git não restaura os dados privados; verificar snapshot do ambiente.

Há alterações documentais locais ainda sem commit/push: catálogo, roadmap,
este handoff, os dois masters e o relatório T3 em docs/retomada/. Preservá-las,
revisar o diff e concluir o ledger técnico T3 pendente antes da publicação.
Último commit conhecido: `673e33475049bf1dfc53c135e1ed3d395c6e01d5`.
A validação anterior de996 testes/L4 98/105 refere-se a CTX-01; não é teste desta
especialização futura. T3 permanece aberto, sem novo piloto aprovado e com
maturidade linguística NOT_QUALIFIED. A frase sobre volatilidade já foi escolhida:
“o afastamento das bandas pode variar com base na volatilidade recente”, sem
acrescentar “dos preços”; não repetir essa pergunta nem estender o aceite ao piloto.

<!-- context-facts:start -->
```json
{
  "fact_sources": {
    "max_agents": {
      "keys": [
        "max_agents"
      ],
      "path": "rag/traducao/harness/policy.json"
    },
    "max_correction_rounds": {
      "keys": [
        "max_correction_rounds"
      ],
      "path": "rag/traducao/harness/policy.json"
    },
    "policy_version": {
      "keys": [
        "project_governance_version"
      ],
      "path": "rag/traducao/harness/policy.json"
    },
    "roles": {
      "keys": [
        "roles"
      ],
      "path": "rag/traducao/harness/policy.json"
    }
  },
  "facts": {
    "max_agents": 3,
    "max_correction_rounds": 2,
    "policy_version": "1.0.0",
    "roles": [
      "coordenador",
      "tradutor",
      "auditor"
    ]
  },
  "relations": [
    {
      "kind": "dependencyOf",
      "source": "docs/HANDOFF-ATUAL.md",
      "target": "CATÁLOGO.md"
    },
    {
      "kind": "dependencyOf",
      "source": "docs/HANDOFF-ATUAL.md",
      "target": "ROADMAP.md"
    },
    {
      "kind": "dependsOn",
      "source": "docs/HANDOFF-ATUAL.md",
      "target": "docs/CONTEXTO-SPEC.md"
    }
  ]
}
```
<!-- context-facts:end -->
