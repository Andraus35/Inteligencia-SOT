# Handoff atual — entrada operacional

## Continuidade de 26/12 — ler antes de agir

Pedido do usuário (repassado pela sessão anterior): “Não devemos depender de
memória de sessão. Tudo deve ser persistido no repositório para que a próxima
sessão tenha os mecanismos exatos para continuar.” e “Se certifique de que o
mesmo erro não vá para próxima sessão.” Antes de alterar arquivos:
[transação obrigatória](CONTEXTO-OPERACAO.md#alterar-arquivos-com-hash-fixado).
Só vale como persistido o que está na `main`.

### Pendências, na ordem (estado em 26/12, conferir no GitHub)

1. Hook de 55% e transação segura: se este texto está na `main`, já entraram. Antes
   disso estão no PR da branch `claude/context-budget-hook-v3`, que substitui o
   PR #22 e só se mescla com autorização do usuário.
2. PR #21 (branch `claude/corpus-dec015-016`, head `a79352a`): homologação da
   PH-03.7 (DEC-AT-015) e autonomia do loop (DEC-AT-016). CI verde e squash
   simulado aprovados segundo a sessão anterior; o merge foi negado pelo
   classificador de permissões. Não mesclar sem o usuário mesclar ou pedir de novo.
3. Depois do PR #21: PH-03.8, commit `293fc22` de `claude/corpus-ph038-rascunho`
   (DOC-SMC-07 e PESQUISA_SMC_004). Reaplicar em branch nova sobre a `main`, abrir
   PR e mesclar se o CI passar (DEC-AT-016, que só vale após o PR #21, autoriza PR
   só de corpus). A homologação é rodada própria (`LOOP.md` 3.1).
4. Depois do PR #21: regra da passagem aos 55% em `LOOP.md` e DEC-AT-017, só no
   corpus, informando que a cadeia de sessões tem profundidade máxima 8.

### Passagem aos 55% de contexto

Palavras do usuário: “Criar o Hook no settings agora. A interrupção aos 55 não
deve ser arbitrária, mas segura permitindo a entrega completa do bloco de
trabalho antes de passar”; “Assim que chegar a 55% inicia a atualização e
persistência dos trabalhos para próxima sessão de forma automática já abre outra
sessão e inicia o loop lá de novo”; “O loop não deve se sobrepor só Hook de fim
de sessão”. Desenho e limites:
[Passagem de sessão](CONTEXTO-OPERACAO.md#passagem-de-sessão-aos-55-de-contexto).
O hook pede a passagem; quem abre a sessão é o agente, com `create_session`.
O disparo real aos 55% ainda não foi observado.

### Regras do usuário

Responder em português. Loop ao vivo, sem agendamento; uma tarefa por rodada; no
máximo 2 subagentes; encadear rodadas até precisar do usuário. Nenhuma entrega sem
pesquisa prévia. Homologação pelo loop usa `APPROVED_BY_LOOP`, nunca
`APPROVED_BY_USER`. Se push ou merge forem recusados, informar e não contornar.

## Próxima sessão — projeto de pesquisa de trading (26/12)

Trabalho ativo do usuário: `corpus/AGENTE_TRADING_FRACTAL_BTC/`. Comece pela
[continuidade do corpus](../corpus/AGENTE_TRADING_FRACTAL_BTC/06_CONTINUIDADE/HANDOFF.md).
A seção abaixo trata da etapa de tradução, que segue parada por dependências externas.

Documento ativo: Evidence-Based Technical Analysis, inglês→pt-BR.
Etapa:T3. Novo piloto não aprovado; corpus não aprovado; maturidade98% não qualificada.

Preparação fonte:79 regiões/137 IDs e diagnósticos internos completos. OCR bruto
tem20 defeitos observados; duas falhas numéricas críticas foram recusadas por D.
Revisão interna não é gold competente. A frase sobre volatilidade já foi decidida.
Manter fontes/rasters/relatórios em área privada; Git público recebe só técnica.

Para avançar o documento: restaurar pacotes privados já prontos no outro ambiente,
conforme `progresso/transferencia.json`, e designar revisão competente OCR/ordem editorial, referência/glossário;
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
CI de provisionamento verde no commit5e69c53, run38961957195 (evidência em
`correcao/ci-provisionamento.json`). PROG-01 implementa fila canônica, memória
tipada e checkpoint, inventário e guarda de publicação técnica, validado no escopo técnico.
Retomada obrigatória: `make resume SESSION=ID_NOVO`; seguir o primeiro item
elegível do bloco gerado no ROADMAP e ler `MEMORIA-PROJETO.md`/`PROGRESSAO-SPEC.md`.

Pacotes OCR/referência/glossário e ZIP existem em outra sessão, conforme relato
do usuário; não estão restaurados aqui. Não regenerar. Repositório privado apenas
proposto, sem upload confirmado. Nenhum revisor humano designado; especialização
do auditor bilíngue técnico pendente/pausada. Partes2/4 seguem ausentes. Bloqueios
externos estão em `correcao/BLOQUEIOS-EXTERNOS.md` e na fila, sem aceite implícito.
Livro/gold/corpus continuam sem aprovação.

Sete achados técnicos fechados: AG-01/02/04/05/06/09/10. AG-03/07/08
continuam bloqueados por evidência externa ausente. Próxima ação externa:
transferir o ZIP privado já existente (AG-07), conferir hashes e só então
retomar revisão/fonte. Nenhuma tarefa técnica independente está elegível.
Validação local:1036 testes integrais com Docker, mais regressões finais, L4
98/105; resultados/escopo em `correcao/validacao-progresso.json`. Consultar o
CI do SHA publicado no GitHub; a evidência AG-02 refere a correção anterior.


## CI de `main` e corpus isolado — 25/12

O CI de `main` falhava em d907b25: a regra `*` exigia recibo e handoff para um
commit restrito a `corpus/AGENTE_TRADING_FRACTAL_BTC/`. A correção CTX-08 isenta
somente diffs inteiramente dentro desse prefixo (DEC-CONTEXT-007). Estado: mesclada
em `main` pelo PR #2 (ea6f967). O corpus entrou em `main` pelo PR #5 (c8e0b10), com
autorização do usuário; o estado metodológico está no Roadmap do próprio corpus.
Editar `scripts/` ou `tests/` desatualiza a projeção de progresso e o hook PreToolUse
bloqueia as ferramentas. CTX-10 permite o reparo exato: `project_progress.py sync`,
depois `context_guard.py sync` e `context_guard.py open --session ID`.

## Recibo do squash do PR #6 — 26/12

O squash do PR #6 (87112d4) juntou um commit selado e um commit posterior só do
manifesto do corpus; o recibo ficou desatualizado e o gate passou a falhar em `main`.
CTX-09 aceita essa divergência apenas nesse commit e apenas no corpus
(DEC-CONTEXT-008), sem reescrever histórico. Antes de todo squash, simular o commit
resultante e rodar `context_impact.py ci --commit` sobre ele.

## Aviso do corpus de pesquisa na entrada dos agentes — 26/12

O `AGENTS.md` da raiz passa a apontar para as instruções de
`corpus/AGENTE_TRADING_FRACTAL_BTC/`, que exigem pesquisa antes de toda entrega
(DEC-AT-009 do corpus). É orientação de leitura; o gate não verifica a pesquisa.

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
