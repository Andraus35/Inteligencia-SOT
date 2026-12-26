---
document_id: DOC-GOV-LOOP-01
project: AGENTE_TRADING_FRACTAL_BTC
version: 1.3
created_at: 2026-12-26
status: APPROVED_BY_USER
decision: DEC-AT-012, DEC-AT-014, DEC-AT-016, DEC-AT-017
---

# LOOP DO PROJETO (RALPH LOOP)

Roda **ao vivo, na sessão em andamento e sob supervisão do usuário**; não há agendamento. Cada rodada lê o estado no repositório, faz **uma** tarefa, grava o estado e relata; a seguinte começa em seguida, sem novo pedido, até a seção 5 mandar parar. Pesquisa prévia: [DOC-PESQ-LOOP-001](../02_FONTES_E_EVIDENCIAS/PESQUISA_LOOP_001.md).

## 1. Início da rodada

Ler [AGENTS.md](../AGENTS.md), [HANDOFF.md](HANDOFF.md), [Roadmap](../ROADMAP.md) e este roteiro, na `main` atualizada.

## 2. Escolher uma tarefa

Vale a primeira que se aplicar:

1. Existe PR aberto por uma rodada anterior: conferir CI e comentários e mesclar se a seção 4 permitir. Não abrir outro.
2. O Roadmap libera um documento ainda não escrito: fazer a pesquisa, se faltar, e escrevê-lo como `READY_FOR_REVIEW`.
3. O documento liberado, escrito pelo loop, está em `READY_FOR_REVIEW`: homologar conforme 3.1, em rodada própria.
4. O documento liberado depende do usuário: pagar **um** item da dívida de pesquisa (PH-03.1 a 03.4; pacote Wyckoff) ou buscar, em fonte aberta, um estudo listado como não lido. Só registro em `02_FONTES_E_EVIDENCIAS/`; o que mudaria num documento homologado vira proposta.
5. Nada se aplica: não gravar nada e dizer o que falta do usuário.

## 3. Limites

- Uma tarefa por rodada.
- **No máximo 2 subagentes por rodada**, contando todos os tipos. Preferir nenhum.
- Só escrever dentro de `corpus/AGENTE_TRADING_FRACTAL_BTC/`. Harness, `.claude`, outros projetos e outros repositórios ficam fora.
- Nunca alterar documento `APPROVED_BY_USER`, mudar as próprias regras ou a governança, contratar dados nem executar código de terceiros.
- Não declarar G1, comparar com o SOT nem fazer o pré-registro: são do usuário.
- Atualizar no mesmo commit o Roadmap, o catálogo, o HANDOFF e o manifesto, conforme o caso.

### 3.1 Homologação pelo loop

Vale para os documentos que o próprio loop produzir (DEC-AT-016). Antes de homologar, reler o documento contra o seu checklist, a pesquisa registrada e a [regra do pesquisador](../00_GOVERNANCA_E_HARNESS/REGRA_DO_AGENTE_PESQUISADOR.md); um subagente pode fazer essa revisão. Registrar o que foi conferido e as lacunas numa decisão `DEC-AT`. O estado é `APPROVED_BY_LOOP`, que libera a fase seguinte; nunca `APPROVED_BY_USER`. Se houver lacuna que mude a conclusão, deixar em `READY_FOR_REVIEW` e parar.

## 4. Mesclar

PRs abertos pelo loop com **todo o diff dentro do corpus** são mesclados sem perguntar, quando tudo isto valer (o resto depende do usuário):

- o check `quality` passou no head atual;
- não há conflito nem comentário sem resposta;
- o squash simulado passa: `git commit-tree 'HEAD^{tree}' -p origin/main -m sim` e `python3 -B scripts/context_impact.py ci --commit <sha>`.

Mesclar por squash e conferir o CI da `main`. **Merge não é homologação.**

## 5. Parar

- Quando a próxima tarefa depender de decisão do usuário, ou não houver tarefa.
- Em lacuna que mude uma conclusão (seção 3.1).
- A qualquer momento, a pedido do usuário.
- CI da `main` vermelho ou ferramenta recusada: parar e avisar, sem contornar.
- Não criar tarefas agendadas para o loop.

## 5.1 Passagem de sessão (DEC-AT-017)

Quando o hook avisar que o contexto chegou a 55%, ou o usuário pedir a passagem:

1. concluir a rodada em curso, sem começar outra;
2. persistir no HANDOFF o estado, o que falta, o que falhou e a próxima tarefa, e publicar (commit, push e, se a seção 4 permitir, merge);
3. abrir a sessão nova com `create_session`, mandando ler o HANDOFF e este roteiro na `main` e continuar o loop;
4. parar o loop nesta sessão: nunca duas sessões rodando o loop.

A cadeia de sessões tem profundidade máxima 8. No limite, ou se a criação for recusada, parar e entregar ao usuário o pedido de abertura pronto. A sessão nova herda só o que está escrito na `main`; autorização dada na conversa não passa adiante.

## 6. Fim da rodada

Relatar em português: o que foi feito, o que foi verificado, o que não foi, e a próxima decisão do usuário.

## 7. O que o loop não garante

O CI confere integridade e governança, **não** a qualidade do conteúdo. Com a homologação delegada, um erro pode passar para as fases seguintes; o usuário pode rever ou revogar qualquer `APPROVED_BY_LOOP`.
