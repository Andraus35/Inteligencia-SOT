# Roadmap — Inteligência SOT

<!-- progression:start -->
## Sequência operacional canônica

Fontes: `docs/progresso/estado.json`, memória e inventário de componentes.
Fingerprint técnico: `5cb38b1933fb78369fbb2b4c678f81b8358b1696b2aac6358686e1b562569177`.

Próxima ação executável: **nenhuma; atender os bloqueios externos abaixo**.

| Ordem / ID | Trabalho | Responsável | Estado | Dependências / bloqueio |
|---|---|---|---|---|
| 1 / AG-01 | Reconciliar base e preservar experimentos/historicos | Manutencao tecnica / agente da sessao | fechado | — |
| 2 / AG-02 | Provisionar ferramentas documentais e confirmar CI completo verde | Manutencao tecnica / agente da sessao | fechado | AG-01 |
| 3 / AG-04 | Implantar roteiro, memoria e retomada explicita verificavel | Manutencao tecnica / agente da sessao | fechado | AG-01 |
| 4 / AG-05 | Substituir publicador historico por guarda de objetos tecnicos | Manutencao tecnica / agente da sessao | fechado | AG-04 |
| 5 / AG-06 | Distinguir ambientes dev, sistema, historico e modelos | Manutencao tecnica / agente da sessao | fechado | AG-04 |
| 6 / AG-09 | Classificar finalidade, dono e ciclo de vida de cada mecanismo | Manutencao tecnica / agente da sessao | fechado | AG-04 |
| 7 / AG-10 | Eliminar ambiguidade de destino, actions e licenca | Manutencao tecnica / agente da sessao | fechado | AG-04 |
| 8 / AG-07 | Transferir pacotes privados existentes no outro ambiente | Proprietario do ambiente de origem + coordenacao local | bloqueado | ZIP/snapshot privado ainda nao transferido a este ambiente; repositorio privado proposto nao possui upload confirmado. |
| 9 / AG-08 | Protecao administrativa de branch e identidade de revisao | Proprietario / administrador GitHub | bloqueado | API de protecao detalhada retornou 403; main observado protected=false. Controle local nao substitui configuracao administrativa. |
| 10 / REV-FONTE | Designar revisao humana competente da fonte/regras criticas | Usuario + revisor humano competente | bloqueado | Nenhum revisor humano competente designado; parecer de agente nao atende essa aprovacao. |
| 11 / AUDITOR-ESP | Especializar auditor bilingue tecnico independente | Manutencao tecnica / agente da sessao | bloqueado | Especializacao informada como pendente/pausada na outra sessao; materiais privados ausentes aqui. |
| 12 / AG-03 | Concluir precondicoes da cadeia real de traducao | Manutencao tecnica / agente da sessao | bloqueado | Fonte/gold/referencia nao aprovados; backend/configuracao e novo piloto real pendentes. |
| 13 / T4-ATUAL | Revalidar comparacao deterministica na base atual | Manutencao tecnica / agente da sessao | aberto | AG-03 |
| 14 / T5-PILOTO | Executar e revisar novo piloto real | Manutencao tecnica / agente da sessao | aberto | AG-03, AUDITOR-ESP |
| 15 / T6-SELECAO | Selecionar e congelar configuracao por evidencia | Manutencao tecnica / agente da sessao | aberto | T4-ATUAL, T5-PILOTO |
| 16 / T7-LOTE | Traduzir lote completo sob configuracao selecionada | Manutencao tecnica / agente da sessao | aberto | T6-SELECAO |
| 17 / T8-ENTREGA | Entregar traducao com revisao e proveniencia | Manutencao tecnica / agente da sessao | aberto | T7-LOTE |
| 18 / RAG-ESCOPO | Especificar RAG apos entrega e revisao da traducao | Manutencao tecnica / agente da sessao | aberto | T8-ENTREGA |

Fechamento exige critérios e evidências por hash. Bloqueio não é resolução.
Revisão semântica/humana e aprovação de corpus continuam decisões próprias.
<!-- progression:end -->
Manutenção de 26/12: hook de passagem de sessão aos 55% de contexto, fora da fila
numerada, e transação segura (`scripts/safe_change.py`); ver
[Operação de contexto](docs/CONTEXTO-OPERACAO.md). Pendências no
[handoff atual](docs/HANDOFF-ATUAL.md).

Versão: 1.0.0. Escopo confirmado: **tradução primeiro; elaboração efetiva do RAG
depois**. Posição atual e histórico: [CATÁLOGO.md](CATÁLOGO.md). Método:
[atomic-spec.md](atomic-spec.md). Atualizar o catálogo após entregas/impedimentos
relevantes; este roadmap define sequência, não inventa datas ou progresso.

Retomada operacional: [geometria e OCR atuais](docs/retomada/OCR-PROJECTION-2026-10-16.md),
com [Markdown e controles anteriores](docs/retomada/MARKDOWN-E-JULGAMENTOS-2026-10-15.md),
complementando o [handoff histórico](docs/HANDOFF-PROXIMA-SESSAO-2026-10-15.md).
Prioridade documental T3 (dependências externas na fila acima): contrato OCR revisado; proteção literal de sinais já corrigida
no gate de produção, com regressões de julgamento favorável falso e PDF real.
revisão competente/aprovação da referência e do glossário antecedem nova run.
A decisão de redação da ambiguidade já foi recebida; históricos não são migrados.

## Manutenção do gate de impacto — 25/12/2026

CTX-08 (corpus isolado, DEC-CONTEXT-007) mesclado em `main` pelo PR #2 (ea6f967).
Não altera a fila canônica acima nem os bloqueios externos.

CTX-09 (DEC-CONTEXT-008) corrige o recibo do squash do PR #6, sem reescrever histórico.

CTX-10 (DEC-HOOK-009): reparo do contexto desatualizado, em PR aguardando revisão.

Entrada raiz aponta para as instruções do corpus de pesquisa (pesquisa prévia obrigatória).

## Etapa 1 — tradução

| Sequência | Trabalho e responsável | Entrega | Critério de avanço / situação |
|---|---|---|---|
| T0 base de governança e ambiente | Responsável pelo desenvolvimento | Política/leitura, launcher e ferramentas pinadas, Eval/Score | Infraestrutura verificada; L4 da raiz. Sem certificação linguística |
| T1 especificar agentes e skills | Autor + leitura/revisão independente | Contrato comum, três specs, skills por papel, Plan/Tasks, pesquisa | Referências resolvíveis, compatibilidade IG, testes de contexto/hash; conclusão registrada no catálogo |
| T2 fechar desenho e comparação | Coordenador/desenvolvimento | Protocolos, orçamento/repetições e configurações candidatas de agentes/skills/motores/frameworks | Definir workloads sintéticos e piloto; Python explícito, LangGraph e LangChain no benchmark; escolha ainda aberta |
| T3 preparar documento e referência | Coordenador + usuário/revisor competente | PDF/hash, idiomas, inventário revisado, glossário aprovado, amostra representativa | Entrada real e decisões necessárias registradas; não inventar aprovação/idiomas |
| T4 executar benchmark determinístico | Desenvolvimento, revisão independente | Resultados de gates, integridade, estados, retomada, isolamento, overhead e falhas | Zero bypass/efeitos não autorizados nos casos definidos; versões/dependências fixadas. Protótipos sob escopo próprio |
| T5 executar piloto probabilístico | Tradutor → auditor → coordenação | Blocos/PDF alinhados, MQM/evidências, divergências, custo/tempo e repetições | Fidelidade/estrutura verificadas; zero críticos/maiores abertos, até duas correções; revisão humana competente para regras críticas |
| T6 selecionar e congelar configuração | Coordenação + decisões do usuário quando exigidas | Relatório comparativo e configuração escolhida | Escolha por contrato/evidência, registrando trade-offs; mudança de política/runtime/exposição com autorização correspondente |
| T7 traduzir lote completo | Tradutor → auditor → host confiável | Tradução completa, PDF, alinhamento, revisões/correções | Piloto aceito, cobertura integral, hashes atuais e gates; sem autoaprovação |
| T8 entregar tradução | Coordenador/host + revisão do usuário | Bundle entregue, pendências/limites, proveniência e handoff | Estado técnico DELIVERED e revisão da tradução separados de inclusão no corpus |

T2 prepara ambas as avaliações; T4 e T5 comparam configurações antes de T6.
T3 é obrigatório para qualquer avaliação documental real. O harness executa
controles/testes, incluindo gate de artefato obrigatório nos pontos de aprovação
e entrega. PDF/par en→pt-BR e pilotos históricos estão registrados no catálogo;
a validação vigente do livro depende de OCR revisado e referência independente.
Comparação completa e seleção de motores/frameworks continuam pendentes.
Pesquisa atualizada de repositórios e smoke OCR sintético em 2026-10-11:
[comparativo/fontes/resultados](docs/PESQUISA-REPOS-OCR-TRADUCAO-2026-10-11.md)
e [contrato/protocolo proposto](rag/traducao/specs/BENCHMARK-OCR-PROVENIENCIA.md).
192 tentativas de Tesseract no host, em 16 imagens distintas, não fecham T3/T5/T6.
[Contrato OCR integrado](docs/CONTRATO-OCR-IMPLEMENTADO.md): fonte scan é
vinculada ao original, raster, regiões e observação bruta antes do candidato;
o host revalida esses vínculos em aprovação, avanço e entrega. Próxima etapa:
obter inventário/gold OCR e referência/glossário competentes; a redação da
ambiguidade já foi escolhida para a nova referência. Preparar nova execução,
preservando o bloqueio histórico do piloto02. Testes sintéticos de
integridade não homologam a transcrição nem a tradução do livro.
Preparação T3 avançou com [pacotes OCR dos pilotos reais](docs/PREPARACAO-OCR-PILOTOS-2026-10-13.md):
8 páginas, TXT/TSV/crops e versões HTML/Markdown rastreáveis, ainda em revisão
PENDING. Não são referência gold nem aprovação bilíngue; o gate segue exigindo
as dependências acima para nova run.
O [auditor adversarial híbrido](docs/REVISOR-ADVERSARIAL-HIBRIDO-2026-10-13.md)
foi integrado nas novas execuções: D obrigatório recalculado, P contextual em
nove eixos e dúvidas bloqueantes. Novo revisor interno independente examinou
corpus sintético de outro autor, com parecer selado antes de D/gold. Esse
benchmark e regressões não homologam a tradução histórica nem substituem T3.
O [avaliador permanente de maturidade](docs/BENCHMARK-MATURIDADE-TRADUCAO-LLM.md)
adota WMT24++ en-pt_BR e critérios locais simultâneos de calibração e MQM;
roda isoladamente no host, sem acrescentar papel ao launcher. A
[auditoria de 2026-10-14](docs/AUDITORIA-MATURIDADE-2026-10-14.md) recusou
qualificação de 98% com a evidência sintética atual. A cadeia LLM completa,
MQM humano e holdout privado continuam pendentes, sem homologação de T3/T5/T6.
[Diagnóstico público posterior](docs/WMT24PP-DIAGNOSTICO-2026-10-14.md):960
segmentos/170docs do Marian bruto, seis falhas de decodificação e contenção
recusada por omitir identificadores legítimos. Métricas não qualificam98%.
[Pós-edição posterior por LLM](docs/WMT24PP-POS-EDICAO-2026-10-14.md) corrigiu
seis alvos com fonte-first/P8clear e D8pass;954 alvos continuam no baseline.
É desenvolvimento exposto, sem versão de modelo fixada ou homologação humana.
[Pré-registro automatizado posterior](docs/PREFLIGHT-TRADUCAO-2026-10-14.md)
confere entradas e subconjuntos das próximas regressões públicas antes de
disparar agentes pelo procedimento do host. Versão interna desconhecida continua
null; não resolve MQM humano, holdout ou homologação do livro. Os gates de
produção e os planos históricos permanecem inalterados.
Configurações inviáveis nos controles determinísticos não avançam como vencedoras
por qualidade média ou custo. Medir significado/visual de forma independente das
checagens estruturais. “Melhor” significa melhor evidência no domínio/idiomas e
orçamento acordados, sem promessa de ótimo universal.

Não instalar ou iniciar LangChain/LangGraph em jobs existentes por sua presença
na shortlist. Protótipo e eventual nova imagem serão especificados e testados;
papéis, ownership, sandbox e limites continuam vigentes.

## Etapa 2 — elaboração efetiva do RAG

**Posterior à entrega/revisão da tradução**, sem implementação nesta rodada.
Não confundir autorização de iniciar desenho RAG com aprovação de corpus.

| Sequência futura | Entrega esperada | Dependência |
|---|---|---|
| R1 especificar preparação e recuperação | Contratos por etapa, cenários e critérios de citação/conflito | Handoff da tradução e escopo próprio |
| R2 preparar unidades rastreáveis | Metadados/chunks candidatos, versões e transformações | Originais/derivados autorizados e revisão |
| R3 liberar corpus | Manifesto por documento/lote vinculado ao hash | Aprovação explícita do usuário após testes/revisão |
| R4 comparar e implementar indexação/recuperação | Benchmark de chunking/embeddings/índice/framework, implementação escolhida | Corpus aprovado, privacidade e arquitetura definidas |
| R5 avaliar e entregar RAG | Citações resolvíveis, ausência de suporte declarada, conflitos com versões/fontes | Avaliação própria e autorizações de destino/implantação |

Não escolher verdade entre fontes conflitantes por inferência. Aprovação do
corpus não permite transmissão externa. Controles e decisões RAG exigem suas
próprias evidências; tradução entregue ou Score L4 não os substituem.

## Handoff entre sessões

Sessão de projeto: entrada raiz → catálogo → roadmap → documentos da tarefa/
papel pela matriz. Registrar posição, entregas verificadas, hashes/versões,
pendências, próxima ação e permissões necessárias. Atualizar o catálogo com
fatos observados; preservar marcos e decisões anteriores. Jobs isolados usam
o snapshot/contexto transportado e não tentam montar a raiz para essa leitura.

### Handoff de conferência do livro — 2026-10-15

[Validação por blocos e pendências reais](docs/VALIDACAO-BLOCOS-LIVRO-2026-10-15.md):
usuário selecionou a redação para a ambiguidade, com nota; novo candidato
137entradas/132textos, somente dois alvos alterados e reexaminados. PDFs/runs
históricos e correções esgotadas preservados. Inventário visual e referência
ainda são preparação interna, coordenadas estimadas, sem gold/humano autenticado.
A proteção literal de sinais U+2013 foi demonstrada no diagnóstico usando o
checker existente; precisa ser vinculada à nova produção. Obter contrato OCR
revisado, glossário/ref. bilíngue competentes aprovados, congelar plano atual
e executar nova run/piloto pelo launcher. Não avançar livro completo por PASS
numérico ou PDF de conferência; versão LLM interna indisponível segue null.

Auditoria de leitura/continuidade: [mecanismos e gaps observados](docs/AUDITORIA-LEITURA-CONTINUIDADE-2026-10-15.md).
A leitura é orientada por tarefa; hashes de parte dos contratos são conferidos,
mas não existe gate universal de consumo/atualização desses documentos. A análise
não modifica política nem transforma handoff atualizado em aprovação documental.

## Continuidade de desenvolvimento — CTX-01

A implementação de hash/cache e simetria passou996 testes e revisão independente
85/85, incluindo autoenfraquecimento de política, versões misturadas e cobertura
do guia/spec. [Validação](docs/CONTEXTO-VALIDACAO-2026-10-16.md); L4 não qualifica
percentual de maturidade da tradução.
O [procedimento operacional](docs/CONTEXTO-OPERACAO.md) define o gate por diff
e a [entrada atual](docs/HANDOFF-ATUAL.md) registra pendências. Esta melhoria
não conclui T3/T5/T6 nem aprova a tradução real.


## Prioridade operacional — correção dos achados

A solicitação de16/10 torna este roadmap o guia sequencial de agentes/sessões.
[Plano D/P](docs/correcao/PLANO.md): reconciliação preservada; corrigir CI e
confirmar execução remota; implementar fila canônica, componentes e memória
persistida, seguida de revisão adversarial e checks. Pendências humanas/dados
não recebem aceite automático. T3 continua bloqueada pela referência competente.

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
      "kind": "dependsOn",
      "source": "ROADMAP.md",
      "target": "docs/HANDOFF-ATUAL.md"
    }
  ]
}
```
<!-- context-facts:end -->

## Encerramento da correção técnica — 16/10/2026

Sete dos dez achados têm correção técnica/evidência registrada. AG-03/07/08
continuam bloqueados; a primeira ação externa é receber o ZIP privado pronto
ou snapshot da outra sessão (AG-07), conferir hashes e prosseguir com revisão
competente e backend/piloto. O roteiro acima calcula elegibilidade; descrições
históricas abaixo não concedem progresso automático. Ver
`docs/correcao/validacao-progresso.json` e `docs/correcao/BLOQUEIOS-EXTERNOS.md`.
