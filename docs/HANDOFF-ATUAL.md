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


## Sessão de correção/progressão — 16/10

Base principal reconciliada com673e334; overlay T4 antigo preservado por hash.
Primeira correção: provisionamento Poppler/Tesseract/Pandoc/fontes no CI, com
preflight que recusa ausência. Próxima ação técnica: fila de achados/componentes,
projeção no roadmap e memória/retomada por sessão, conforme o plano em
[correcao/PLANO.md](correcao/PLANO.md). Livro/gold/corpus continuam sem aprovação.


As três actions foram atualizadas para releases estáveis verificadas com Node24,
fixadas pelos SHAs em `docs/correcao/actions-node24.json`; runner ubuntu-24.04.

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
