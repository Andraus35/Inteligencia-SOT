---
document_id: DOC-GOV-LOOP-01
project: AGENTE_TRADING_FRACTAL_BTC
version: 1.1
created_at: 2026-12-26
status: APPROVED_BY_USER
decision: DEC-AT-012, DEC-AT-014
---

# LOOP DO PROJETO (RALPH LOOP)

Roda **ao vivo, na sessão em andamento e sob supervisão do usuário**; não há agendamento. Cada rodada começa a pedido do usuário, lê o estado no repositório, faz **uma** tarefa, grava o estado, relata e para. Pesquisa prévia: [DOC-PESQ-LOOP-001](../02_FONTES_E_EVIDENCIAS/PESQUISA_LOOP_001.md).

## 1. Início da rodada

Ler [AGENTS.md](../AGENTS.md), [HANDOFF.md](HANDOFF.md), [Roadmap](../ROADMAP.md) e este roteiro, na `main` atualizada.

## 2. Escolher uma tarefa

Vale a primeira que se aplicar:

1. Existe PR aberto por uma rodada anterior: conferir CI e comentários e perguntar se mescla. Não abrir outro.
2. O Roadmap libera um documento ainda não escrito: fazer a pesquisa, se faltar, e escrevê-lo como `READY_FOR_REVIEW`.
3. O documento liberado aguarda homologação: pagar **um** item da dívida de pesquisa (PH-03.1 a 03.4; pacote Wyckoff) ou buscar, em fonte aberta, um estudo listado como não lido. Só registro em `02_FONTES_E_EVIDENCIAS/`; o que mudaria num documento homologado vira proposta.
4. Nada se aplica: não gravar nada e dizer o que falta do usuário.

## 3. Limites

- Uma tarefa por rodada.
- **No máximo 2 subagentes por rodada**, contando todos os tipos. Preferir nenhum.
- Só escrever dentro de `corpus/AGENTE_TRADING_FRACTAL_BTC/`. Harness, `.claude`, outros projetos e outros repositórios ficam fora.
- Nunca homologar, liberar fase, alterar documento `APPROVED_BY_USER`, contratar dados nem executar código de terceiros.
- Atualizar no mesmo commit o Roadmap, o catálogo, o HANDOFF e o manifesto, conforme o caso.

## 4. Mesclar

**Só com autorização expressa do usuário, a cada PR.** Antes de mesclar, confirmar:

- o check `quality` passou no head atual;
- não há conflito nem comentário sem resposta;
- o squash simulado passa: `git commit-tree 'HEAD^{tree}' -p origin/main -m sim` e `python3 -B scripts/context_impact.py ci --commit <sha>`.

Mesclar por squash e conferir o CI da `main`. **Merge não é homologação.**

## 5. Parar

- Ao fim de cada rodada: a próxima só começa quando o usuário pedir.
- A qualquer momento, a pedido do usuário.
- CI da `main` vermelho ou ferramenta recusada: parar e avisar, sem contornar.
- Não criar tarefas agendadas para o loop.

## 6. Fim da rodada

Relatar em português: o que foi feito, o que foi verificado, o que não foi, e a próxima decisão do usuário.

## 7. O que o loop não garante

O CI confere integridade e governança, **não** a qualidade do conteúdo. A revisão e a homologação continuam humanas.
