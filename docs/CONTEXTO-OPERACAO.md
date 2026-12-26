# Operação de contexto e simetria documental

CTX-01 entrega versões identificadas dos documentos aos executores integrados.
O cache é local, endereçado por SHA256 e revalidado contra todos os bytes da fonte.
Tamanho e mtime nunca autorizam reutilização. Uma retomada usa o mesmo recibo
somente se repositório, HEAD, sessão, escopo, papel, política e fontes coincidem.
O cache persiste versões; a implementação atual reconstrói o snapshot completo
em cada conferência. Não promete economia de parsing nem velocidade universal.

## Sessão no host

Na raiz do checkout existente, sem criar worktree:

```sh
make resume SESSION=minha-sessao
make context-check SESSION=minha-sessao
```

`open` emite o contexto completo ao chamador antes de persistir o recibo em
`.cache/context-guard/sessions/`. Use um ID novo por sessão; ele não pode mudar
de repositório, escopo ou papel. Um comando que redirecione a saída para um arquivo
comprova emissão naquele transporte, sem provar entrega ao modelo ou compreensão.
Erros de fonte, simetria ou cache bloqueiam a operação. Corrupção de cache exige
investigação e restauração explícita, sem fallback automático para contexto antigo.

O gateway Python `scripts.context_guard.write(root, session, target, bytes, before)`
confere o recibo e o SHA anterior (`ABSENT` para criação), escreve atomicamente e
invalida contextos afetados. A CLI `write` recebe `--session`, `--target`, `--input`
e `--before`; consultar `--help`. Não usar o gateway para originais, vendor,
credenciais ou metadados Git. O lock serializa somente escritores cooperantes.

## Passagem de sessão aos 55% de contexto

`.claude/hooks/context_budget.py` soma os tokens de entrada (diretos, criação e
leitura de cache) do último turno principal do transcript. A janela é 1.000.000,
ajustável por `CONTEXT_WINDOW_TOKENS`. A partir de 55%, PostToolUse avisa uma vez
por sessão e Stop bloqueia o encerramento uma única vez. O pedido é concluir o
bloco em curso, persistir, abrir sessão nova com `create_session` e parar o loop
na atual. O hook não abre sessão sozinho, não substitui outros hooks e não concede
autorização. Falha aberto: o formato do transcript não é documentado, portanto
silêncio não prova que o contexto está abaixo do limite. Marcadores ficam em
`.cache/context-budget/`.

## Alterar arquivos com hash fixado

Estado inválido faz `context_state.py` recusar Bash, Edit, Write, Read, Grep e
Glob, e os reparos liberados não consertam evidência desatualizada
(`stale evidence`) nem executável sem classificação (`unclassified executable`).
Os dois casos travaram sessões em dezembro de 2026.

1. Saber quem fixa o hash: procurar o caminho e o sha256 atual do arquivo em
   `docs/progresso/*.json`, `docs/governanca/registro.json` e
   `.context-policy.json`.
2. Escrever a mudança inteira num script fora do repositório (executável novo
   junto com sua entrada em `componentes.json`) e rodar:

   ```sh
   python3 -B scripts/safe_change.py --repin docs/progresso/componentes.json -- python3 /caminho/mudanca.py
   ```

`--repin` nomeia cada arquivo cujo hash fixado deve acompanhar o conteúdo novo;
sem ele a evidência fica desatualizada e tudo é desfeito. Repinar é decisão do
autor, não revisão da evidência. A ferramenta atualiza `revision`, roda os
`sync`, `progress-check`, simetria, `selfcheck` e o mesmo snapshot do hook, e
restaura os bytes originais se qualquer passo falhar. Não desfaz índice Git,
commits nem arquivos ignorados, e não age após `SIGKILL`. Se o guard travar mesmo
assim, avisar o usuário; não usar outra ferramenta para contorná-lo.

A ferramenta é uma prevenção de uso obrigatório por instrução, não uma trava: o
hook não impede uma escrita feita sem ela.

## Encerrar alterações

1. Atualizar o handoff atual, catálogo/roadmap e documentos/testes apontados pelas
   regras de impacto e dependências. Mudança apenas de espaços ou bloco gerado
   não satisfaz atualização textual. Revisão semântica continua necessária.
2. Executar `make context-sync` e `make context-symmetry`. Os fatos são projeções
   das fontes canônicas; editar a cópia gerada não altera a fonte.
3. Se documentos registrados de governança mudaram por autorização vigente,
   atualizar seus hashes em `docs/governanca/registro.json`, registrando a decisão.
   Não alterar hashes de execuções antigas nem usar isso para inventar aprovação.
4. Executar `make check` e Eval A no escopo autorizado. Colocar no índice somente
   arquivos técnicos revisados, sem dados do livro ou evidências privadas.
5. Executar `make context-seal` por último. O comprovante em
   `docs/context-impact.json` vincula base, conteúdo, modo de arquivo e obrigações
   ao índice exato. Qualquer nova alteração staged exige novo selo.
6. `make context-impact` e pre-commit conferem o índice. CI valida cada commit da
   cadeia first-parent desde a introdução; um HEAD válido não encobre predecessor
   inválido. Merge commits são recusados e exigem integração linear revisada.

O gate exige as obrigações das políticas base e candidata: remover uma relação
ou regra não remove sua obrigação no mesmo diff. O marco de introdução não pode
ser redefinido; precisa ser ancestral sem a política. Migrações destrutivas de
contratos precisam de desenho explícito, sem atalhos no comprovante.

## Simetria e tradução

`.context-policy.json` define documentos, seletores de fatos, consumidores,
relações canônicas e regras de impacto. As inversas `dependencyOf`, `specifies`
e `verifies` são derivadas, não editadas independentemente. Endpoints ausentes,
ciclos de dependência, relações duplicadas, consumidores não registrados e blocos
fatuais divergentes bloqueiam o gate. A simetria cobre esses fatos e relações;
contradições na prosa livre continuam revisão contextual, sem prova determinística.

Novas runs vinculam `continuity_sha256` e conservam os vínculos próprios de
contratos/governança. O launcher transporta os documentos readonly e obriga
`context_bootstrap.py` antes do processo filho. O host exige prova com nonce novo,
checksums e os mesmos documentos após saída bem-sucedida. Ausência, troca ou
remoção dessa prova bloqueia o job. A raiz não é montada e a rede continua desativada.
Run legada ou contexto alterado requer nova run; não migrar histórico por novo hash.

## Fronteira de confiança

Os hooks em `.claude/settings.json` implementam SessionStart, PreToolUse e
PostToolUse para clientes que os ativarem. A recuperação aceita somente o helper
real deste checkout com `sync` ou `open --session ID`, sem shell composto. O adaptador Linux tem deadline interno de8s, menor que os20s configurados no
cliente; falhas internas/carregamento retornam deny ou saída bloqueante2. A
configuração não comprova ativação neste cliente Codex; suporte upstream a hooks
não comprova instalação local. No host, comandos e editores externos ao gateway
continuam fora da mediação automática.

Recibos locais não são assinaturas de identidade: o dono do checkout pode editar
fontes, ferramentas e recibos ou desativar hooks. Proteção de branch e revisão
externa são controles administrativos separados. O nonce comprova associação do
wrapper à execução, sem provar que o filho/LLM leu ou compreendeu o texto. Hashes
não certificam semântica, fidelidade da tradução, maturidade percentual ou aceite
humano. Os três papéis de produção e as regras IG-01..IG-10 continuam vigentes.

Pesquisa e benchmark: [fontes versionadas](PESQUISA-CONTEXTO-HASH-CACHE-2026-10-15.md).
Contrato: [Spec](CONTEXTO-SPEC.md), [Plan](CONTEXTO-PLAN.md), [Tasks](CONTEXTO-TASKS.md).
Estado documental real: [handoff atual](HANDOFF-ATUAL.md).

Retomada PROG-01 acrescenta fila canônica, memória e fetch do remoto conhecido.
`project_progress.py resume --offline` serve só leitura diagnosticada, sem frescor
e sem checkpoint de progresso. Encerramento usa `make checkpoint SESSION=ID`
antes do selo final; consultar `PROGRESSAO-SPEC.md`. Hooks automáticos do Codex
continuam não demonstrados; o procedimento explícito é obrigatório neste cliente.

<!-- context-facts:start -->
```json
{
  "fact_sources": {},
  "facts": {},
  "relations": [
    {
      "kind": "specifies",
      "source": "docs/CONTEXTO-OPERACAO.md",
      "target": ".claude/hooks/context_budget.py"
    },
    {
      "kind": "specifies",
      "source": "docs/CONTEXTO-OPERACAO.md",
      "target": "scripts/safe_change.py"
    }
  ]
}
```
<!-- context-facts:end -->
