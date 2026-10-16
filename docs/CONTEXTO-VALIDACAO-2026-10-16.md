# Validação de contexto, funcionalidade e maturidade — 16/10/2026

**Resultado:** 996 testes permanentes aprovados, revisão independente 85/85,
cinco famílias de falhas corrigidas e Score oficial L4, 98/105. Não há bypass
observado aberto nos cenários finais; isso não mede cobertura universal.

O trabalho implementa CTX-01 no checkout existente. Originais, traduções,
pilotos históricos, modelos e corpus não foram alterados ou aprovados.
Referência: [contrato](CONTEXTO-SPEC.md), [operação](CONTEXTO-OPERACAO.md) e
[pesquisa versionada](PESQUISA-CONTEXTO-HASH-CACHE-2026-10-15.md).

## Funcionalidade demonstrada

- Snapshot de 15 documentos, incluindo roadmap, handoff atual, atomic-spec,
  AGENTS, governança geral/local, guia e spec. SHA também vincula dependências,
  fatos, grafo, política e executores configurados.
- Cache por conteúdo, rehash integral em cada conferência, recibos separados por
  checkout/sessão/escopo/papel e precondição SHA na escrita mediada.
- Simetria de fatos selecionados e inversas derivadas; ciclos, endpoints ausentes,
  blocos divergentes e destinos protegidos recusados.
- Impacto por blobs/modos exatos do índice ou commit, união de obrigações base e
  candidata e validação de cada commit first-parent desde a introdução.
- Novas runs vinculadas e bootstrap obrigatório no Docker readonly/sem rede;
  execução positiva, remoção do recibo e nonce adulterado testados em Docker real.
- Adaptador de cliente com recusa para payload, dependência, import e deadline.
  Git travado recebeu deny em 8,05 s na contraprova independente.

## Revisão adversarial independente

O revisor trabalhou em contexto separado do autor e não alterou código de
produção. Cinco famílias foram reproduzidas e corrigidas:

| Família | Correção | Contraprova |
|---|---|---|
| Política candidata apagava próprias obrigações | União base+candidata e marco imutável | Atualização documental ausente agora bloqueia |
| Snapshot misturava fatos antigos e fonte nova | Leitura memoizada por arquivo e rehash independente final | Mutação controlada bloqueia a captura |
| HEAD válido escondia predecessor inválido | Verificar toda cadeia introduzida, por commit | CLI CI recusa o predecessor sem selo |
| Hook falhava sem recusa explícita | Validação de objetos, boundary de exceções/import e deadline interno de 8 s | Payload/Git/import/deadline bloqueiam |
| Guia não vinculado e spec não entregue | Incluir ambos nos documentos explícitos | Quatro verificações reais de entrega e drift |

São 85 expectativas finais disjuntas nessa matriz: 2 reproduções, 23 na matriz,
15 de hooks, 9 de bootstrap, 8 de história/CLI, 12 de integração, 4 de destinos, 5 de payloads,
Git falhando/import/deadline (um cada), e 4 casos do guia/spec.
Cenários herdados foram repetidos, sem apresentá-los como novas invenções.
O revisor final não repetiu Docker; os testes Docker atuais são da suíte do autor.
Identificação exata/versão dos LLMs internos não exposta: null; contextos separados
não autenticam diversidade de modelos, cegamento humano ou competência bilíngue.

## Verificações e medições

`make check` concluiu com 996 aprovados, zero falhados e zero pulados,
incluindo 108 regressões próprias de contexto e cinco casos de integração Docker
(três novos de bootstrap e dois existentes). Lint, mypy, formato, governança,
simetria e gate L4 passaram. Duração pytest: 750,69 segundos.

Eval A `context-continuity-final-20261016-a` passou:2 entradas,10 skills e5
documentos no escopo full do adaptador;18 citações resolvidas e zero BROKEN.
O scanner verifica referências/comandos reconhecidos; não executa comandos nem
valida significado. Trilhas probabilísticas B/C não foram executadas.

Duas execuções anteriores foram interrompidas após novas falhas encontradas;
não contam como sucesso. Logs e fontes exatos constam do
[ledger técnico](context-validation-20261016.json). O pre-commit confere o índice;
CI configurado e testado localmente não comprova execução remota/branch protection.
O custo de cadeias Git longas não foi medido; os controles positivos independentes
incluem introdução e dois commits válidos. O score final é gerado após cleanup das
fixtures; duas fixtures próprias de testes interrompidos foram arquivadas fora do
checkout para evitar contagem dessas cópias pelo scanner oficial.

Benchmark da implementação: 30 medições com objeto CAS ausente, 30 com objeto
presente e 10 retomadas em processo novo. Com15 documentos e 152367 bytes de
instruções no snapshot medido, medianas foram 24,62 ms, 22,72 ms e 70,71 ms.
CAS ausente não equivale a page cache frio do sistema. Todas as conferências
reconstroem/revalidam fontes; não foi demonstrado ganho generalizável de parsing,
tokens, modelos ou frameworks. Ensaio local com outras verificações em execução.
Hashes dos documentos medidos estão no resultado privado, antes das notas finais
de fechamento; o número de bytes não pretende descrever futuras edições.

## Maturidade e limites

Harness Score oficial Paladini 1.8.1: **L4, 98/105**, pesos/vendorização preservados.
É score estrutural, sem equivalência com 98% de maturidade ou fidelidade.

O avaliador de tradução foi reexecutado isoladamente, de snapshot externo com
SHA confiável, sobre a mesma evidência sintética existente de 24 casos: exit 3,
**NOT_QUALIFIED**. Não houve nova tradução, novos casos de calibração ou novo
julgamento semântico. Persistem lacunas de MQM humano público/domínio, gold,
holdout, base pré-registrada, prova visual e identidade dos modelos. A evidência
não qualifica a taxa de 98%; novo piloto do livro continua pendente em T3.

A garantia determinística cobre fatos/relações configurados e executores
cooperantes. Adequação da prosa, compreensão do LLM e fidelidade linguística
continuam revisão contextual. Recibos locais não autenticam aprovação humana.
O proprietário pode alterar código/recibos/desativar hooks; editores externos e
corridas administrativas não são interceptados. Ativação real dos hooks neste
cliente e proteção de branch permanecem não demonstradas. Sem garantia universal
de leitura de todas as ferramentas do host ou de todas as referências transitivas.

O draft cloud de install_script/start_skill foi salvo com continuidade CTX-01.
Isso não publica snapshot nem transfere dados privados: o usuário precisa salvar
e publicar a versão do ambiente no produto para reutilizar este filesystem.
