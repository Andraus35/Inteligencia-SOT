# CTX-01 — contexto, continuidade e simetria verificáveis

Estado: implementação operacional solicitada pelo usuário em15/10/2026;
IG-01..IG-10 permanece1.0.0. Pesquisa externa não concede autoridade.

| ID / QUANDO | ENTÃO / PORQUE | VERIFICADO POR |
|---|---|---|
| CTX-01: abrir contexto por repo/tarefa/papel/sessão | Emitir bytes completos e emitir recibo por hash; cache por conteúdo não por mtime | Inicialização, retomada e isolamento de namespaces |
| CTX-02: conferir recibo antes de efeito mediado | Relê e rehash todos os arquivos, ferramenta e configuração; recusa drift/ausência | Mesmo tamanho/mtime, symlink, cache/recibo adulterado e versão antiga |
| CTX-03: escrever pelo gateway | Validar contexto e hash anterior, publicar arquivo atomicamente e invalidar contexto afetado | Escrita válida, conflito, escape e troca de fonte |
| CTX-04: iniciar/retomar run | Vincular continuidade e instruções locais, entregar snapshot readonly por bootstrap obrigatório | Contexto real no Docker, alteração local e run legada recusadas |
| CTX-05: concluir commit | Conferir o índice Git e comprovante exato de impacto; atualizações obrigatórias por dependência | Staged diferente do worktree, rebase, rename/delete, omissão e comprovante antigo |
| CTX-06: materializar simetria | Derivar inversas de arestas canônicas e fatos compartilhados; conferir endpoints/blocos gerados | Assimetria, referência ausente, fato divergente e ciclo de dependência |
| CTX-07: cache/erro indisponível | Recusar o efeito, preservando versões anteriores; sem fallback silencioso obsoleto | Corrupção, permissão, concorrência e limite de bytes |

Efeito: cache/recibos locais; escrita mediada; gate de commit/CI; contexto dos jobs.
Executores: helpers stdlib, hooks suportados e launcher existente. Sem ampliar
montagem da raiz, rede ou os três papéis da tradução. Históricos não são migrados.

CTX-08: a chave `isolated_prefixes` de `.context-policy.json` declara subárvores de
corpus independentes da continuidade do host (no máximo8, iniciadas em `corpus/`,
diferentes de `corpus/`, terminadas em `/`). Somente um diff não vazio com todos os
caminhos dentro delas, sem detecção de rename, dispensa o recibo de impacto, no
índice ou no commit; qualquer caminho externo mantém o contrato CTX-05 integral.
O histórico usa os prefixos da política do topo para todos os commits, portanto a
exceção alcança commits anteriores à sua declaração. O gate não afirma nada sobre o
conteúdo do corpus, que segue a governança própria. Verificado por
`test_context_impact.py`.

CTX-09: `isolated_drift_commits` lista commits exatos (no máximo4, SHA completo) cujo
recibo pode divergir **somente** nas entradas sob `isolated_prefixes`; base, hashes
externos, obrigações e demais campos continuam exatos, e um commit não listado segue
recusado. Vale na verificação do histórico pela política do topo. Exceção única hoje:
`87112d4` (squash do PR #6, DEC-CONTEXT-008). Antes de mesclar por squash, o PR
precisa ter o recibo válido sobre o conjunto final, verificável no commit simulado.

CTX-10: com contexto desatualizado, o adaptador isenta somente os reparos exatos
`context_guard.py sync`, `context_guard.py open --session ID` e
`project_progress.py sync` (este regenera a projeção cuja defasagem impedia o
`open`). Outros argumentos, outro diretório, encadeamento, `make` e link simbólico
continuam recusados. Ordem de recuperação: progresso, contexto, reabertura.
Verificado por `test_context_hooks.py` (DEC-HOOK-009).

Garantia D: identidade, escopo, revalidação, fechamento estrutural do diff,
fatos selecionados e simetria do grafo. Garantia P: coerência/coesão semântica da
prosa continuam revisão LLM/contextual. Nenhum recibo prova cognição, competência
humana ou autentica aprovação. Edição externa ao gateway e bypass administrativo
de hooks não são interceptados por código dentro do próprio repositório.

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
      "source": "docs/CONTEXTO-SPEC.md",
      "target": "docs/HANDOFF-ATUAL.md"
    },
    {
      "kind": "dependsOn",
      "source": "docs/CONTEXTO-SPEC.md",
      "target": "docs/governanca/POLITICA.md"
    },
    {
      "kind": "specifies",
      "source": "docs/CONTEXTO-SPEC.md",
      "target": ".claude/hooks/context_state.py"
    },
    {
      "kind": "specifies",
      "source": "docs/CONTEXTO-SPEC.md",
      "target": "rag/traducao/harness/context_bootstrap.py"
    },
    {
      "kind": "specifies",
      "source": "docs/CONTEXTO-SPEC.md",
      "target": "rag/traducao/harness/harness.py"
    },
    {
      "kind": "specifies",
      "source": "docs/CONTEXTO-SPEC.md",
      "target": "scripts/context_guard.py"
    },
    {
      "kind": "specifies",
      "source": "docs/CONTEXTO-SPEC.md",
      "target": "scripts/context_impact.py"
    }
  ]
}
```
<!-- context-facts:end -->

## PROG-01 — progressão vinculada ao snapshot

Quando a política declara o engine de progressão, CTX valida fila, fatos tipados,
inventário de helpers, evidências e projeções ROADMAP/memória antes de emitir
contexto. Executa os bytes capturados do helper confiável e inclui suas fontes no
conjunto de dependências revalidado ao fim. Drift ou ausência bloqueia a emissão;
nenhuma aprovação semântica/humana é inferida. Ver PROGRESSAO-SPEC.md e os testes
de snapshot/projeção de `test_project_progress.py`. Fixtures sem essa capacidade
declarada permanecem testes do contrato CTX básico.
