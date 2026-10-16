# PROG-01 — roteiro e memória verificáveis

Escopo: correção operacional autorizada em DEC-PROGRESS-006, sem mudar IG-01..10.
Spec: este documento. Plan: `correcao/PLANO.md`. Tasks: `progresso/estado.json`.
O bloco gerado do ROADMAP é a ordem operacional; as seções T0..T8/RAG descrevem
fases e critérios. Não manter uma segunda fila manual de próximos itens.

| ID | QUANDO | ENTÃO / PORQUE | Verificado por |
|---|---|---|---|
| P01 | Um achado entra na fila | Exigir ID único, responsável, modo D/P/humano/híbrido, critérios, retomada e dependências existentes/acíclicas; impedir mais de um item em execução | `test_invalid_task_graph_refused` |
| P02 | Um item é fechado | Exigir dependências fechadas e evidência técnica existente com SHA256 atual; hash não certifica que o critério semântico foi cumprido | `test_changed_evidence_cannot_close_task` + revisão contextual |
| P03 | Uma dependência externa falta | Manter bloqueio e ação de desbloqueio explícitos; escolher o primeiro trabalho independente elegível, preservando a ordem | `test_blocked_task_skipped_without_erasing_dependency` |
| P04 | Contexto é aberto ou revalidado | Conferir fila, memória, inventário e projeções no mesmo snapshot; recusar drift antes da emissão | `test_stale_projections_block_context_emission` / `test_snapshot_binds_progression_and_helper_bytes` |
| P05 | Um fato é persistido | Conferir fonte JSON, seletor e valor tipado; impedir true=1 ou referência privada no contexto público | `test_memory_compares_typed_json` / `test_private_evidence_path_refused` |
| P06 | Um helper é acrescentado | Exigir finalidade, dono, ciclo de vida, tarefa e caminho para helpers Python de scripts/hooks, harness e dois benchmarks declarados; histórico não implica produção ou disponibilidade de dependências | `test_unclassified_new_helper_refused` + revisão de utilidade |
| P07 | Uma sessão retoma | Conferir remoto conhecido e recusar checkout atrasado; emitir memória/contexto e só depois gravar recibos; offline informa ausência de frescor e não permite checkpoint de progresso | testes de transporte/offline/retomada |
| P08 | Uma sessão encerra | Preservar checkpoint novo ligado ao anterior; persistir HEAD, fingerprint, próximo item e bloqueios sem autenticar humano | `test_checkpoint_is_persisted_linked_and_not_overwritten` |
| P09 | O índice é preparado | Conferir bytes staged; impedir remoção silenciosa de IDs e exigir incremento da revisão alterada; selar impacto exato | `test_staged_reader_does_not_substitute_worktree` / `test_history_refuses_removed_tasks_and_revision_reuse` |
| P10 | Arquivos técnicos são publicados | Inspecionar objetos do índice e de cada commit novo, inclusive material removido antes do tip; recusar caminhos privados, binários, PDF, chaves e symlinks | `tests/test_publication_guard.py` |

## Operação de sessão

1. Ler AGENTS, CATÁLOGO, ROADMAP e governança aplicável. Executar
   `make resume SESSION=ID_NOVO`. O comando faz fetch do main conhecido; não faz
   merge/reset, não instala modelos e não executa o texto livre da próxima tarefa.
2. Trabalhar no primeiro item elegível. Atualizar critérios/evidências reais,
   fatos e estado; incrementar a revisão de cada registro alterado. Bloqueio
   externo não autoriza simular aceite ou recriar material já existente.
3. Depois de alterações autorizadas nas fontes, atualizar referências por hash
   explicitamente. Rodar `make progress-sync context-sync progress-check` e
   revalidar contexto antes de efeitos mediados. A projeção nunca decide o estado.
4. Executar verificações pertinentes; registrar comandos/resultados, falhas e
   limites em evidência técnica. Revisão contextual examina contradições livres,
   finalidade, abrangência dos critérios e justificativa de cada fechamento.
5. Executar `make checkpoint SESSION=ID_DA_SESSAO`. Este muda a memória/projeções:
   rodar sync/context-checks novamente, revisar o diff, colocar só técnica no
   índice, `make context-seal` e conferir hooks antes do commit.
6. Publicação autorizada usa `bash rag/traducao/harness/publicar.sh`; o comando
   verifica destino, visibilidade pública previamente escolhida, árvore limpa,
   faixa linear e controles. Não altera visibilidade nem usa force-push.

## Fronteiras de confiança e revisão P

Checkpoints exigem campos exatos, IDs/hashes tipados e cadeia íntegra. A sessão
usa a mesma validação CTX em abertura e checkpoint (até128 caracteres); entradas
fora do contrato são recusadas antes de qualquer escrita. Namespaces
de credenciais são recusados tanto na publicação quanto nas referências públicas.
O inventário também declara Makefile, workflow, configuração e wrapper de envio;
o detector de novos executáveis cobre Python nos prefixos declarados, sem inferir
telemetria de uso ou utilidade de código por seu nome.

O host e os fontes são confiáveis. O dono pode editar registros ou contornar
comandos/hook; CI detecta objetos proibidos depois de um push, sem impedir sua
chegada ao servidor. Proteção administrativa exige configuração externa. A guarda
é conservadora de tipos/caminhos, não um detector completo de segredos ou texto
protegido dentro de arquivos permitidos. Revisão do diff continua necessária.

O Codex desta sessão usa comandos explícitos; não há ativação automática comprovada
de hooks do cliente. Um recibo prova transporte concluído e bytes associados,
não cognição, identidade, licença, qualidade linguística ou aprovação humana.
A memória persistida só viaja entre ambientes depois de commit/snapshot/transferência;
Git público não transporta input/runs/work. Material privado não vira fonte de
instruções pública: persistir somente estado, hashes e localização técnica.

Revisão P deve comparar fonte/candidato/critério, procurar inversões, omissões,
conflitos e evidências insuficientes, registrar dúvidas e não conceder aprovação
humana por campo de JSON. Fonte/gold e regras críticas mantêm revisão competente
exigida. Seleção de modelo/configuração e RAG continuam posteriores às dependências.

<!-- context-facts:start -->
```json
{
  "fact_sources": {},
  "facts": {},
  "relations": [
    {
      "kind": "specifies",
      "source": "docs/PROGRESSAO-SPEC.md",
      "target": "scripts/project_progress.py"
    },
    {
      "kind": "specifies",
      "source": "docs/PROGRESSAO-SPEC.md",
      "target": "scripts/publication_guard.py"
    }
  ]
}
```
<!-- context-facts:end -->
