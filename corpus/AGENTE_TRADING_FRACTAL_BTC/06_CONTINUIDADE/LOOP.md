---
document_id: DOC-GOV-LOOP-01
project: AGENTE_TRADING_FRACTAL_BTC
version: 1.0
created_at: 2026-12-26
status: APPROVED_BY_USER
decision: DEC-AT-012
---

# LOOP DO PROJETO (RALPH LOOP)

Cada rodada é uma sessão nova: lê o estado no repositório, faz **uma** tarefa, grava o estado e termina. Pesquisa prévia: [DOC-PESQ-LOOP-001](../02_FONTES_E_EVIDENCIAS/PESQUISA_LOOP_001.md).

## 1. Início da rodada

Ler [AGENTS.md](../AGENTS.md), [HANDOFF.md](HANDOFF.md), [Roadmap](../ROADMAP.md) e este roteiro, na `main` atualizada.

## 2. Escolher uma tarefa

Vale a primeira que se aplicar:

1. Existe PR aberto por uma rodada anterior: tratar CI e comentários; mesclar se a seção 4 permitir. Não abrir outro.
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

O usuário autorizou o loop a mesclar os PRs que ele mesmo abrir, somente quando tudo abaixo valer:

- todo o diff fica dentro do corpus;
- o check `quality` passou no head atual;
- não há conflito nem comentário sem resposta;
- o squash simulado passa: `git commit-tree 'HEAD^{tree}' -p origin/main -m sim` e `python3 -B scripts/context_impact.py ci --commit <sha>`.

Mesclar por squash e conferir o CI da `main`. **Merge não é homologação.** Se algo falhar, não mesclar: registrar o motivo no PR e avisar.

## 5. Parar

- CI da `main` vermelho ou ferramenta recusada: parar e avisar, sem contornar.
- Três rodadas seguidas sem tarefa (sem commit na `main` do corpus nos três últimos dias e nada a fazer): desativar a tarefa agendada e avisar.
- Pedido do usuário: desativar a tarefa agendada.

## 6. Fim da rodada

Relatar em português: o que foi feito, o que foi verificado, o que não foi, e a próxima decisão do usuário.

## 7. O que o loop não garante

O CI confere integridade e governança, **não** a qualidade do conteúdo. A revisão e a homologação continuam humanas.
