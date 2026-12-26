# Continuidade — ponto de partida da próxima sessão

**Atualizado em 2026-12-26.** O estado de cada documento é o do [Roadmap](../ROADMAP.md) e do [catálogo](../00_GOVERNANCA_E_HARNESS/CATALOGO_DOCUMENTAL.md); em caso de divergência, eles prevalecem.

## Onde estamos

| Item | Estado |
|---|---|
| PH-01 (protocolo) e PH-02 (Wyckoff) | Homologadas |
| Protocolo comum v3.1, validação comum v1.1 e diretriz de confluência v1.1 | Vigentes |
| PH-03.1 a 03.7 (SMC) | Homologadas como base de pesquisa não testada |
| PH-03.8 (limitações e evidências, DOC-SMC-07 v1.1) | `APPROVED_BY_LOOP` (DEC-AT-019) |
| Evidências e pesquisas SMC 001 a 004 | `READY_FOR_REVIEW` |
| PH-03.9 (revisão final, DOC-SMC-08) | `APPROVED_BY_LOOP` (DEC-AT-020) |

O avanço segue o [loop do projeto](LOOP.md) (DEC-AT-012, 014, 016 e 017): ao vivo, sem agendamento; encadeia rodadas, mescla PRs só de corpus e homologa o que produz.

## Próximas ações, na ordem

1. **Do usuário:** aprovar as subfases da PH-04 (ICT). Proposta do loop, espelhando a PH-03: 04.1 modelo e terminologia; 04.2 macro; 04.3 micro; 04.4 ponte; 04.5 continuação; 04.6 reversão; 04.7 transferibilidade; 04.8 limitações e evidências; 04.9 revisão final. Cada uma com pesquisa prévia; a geral está em DOC-PESQ-ESC-001.
   Do usuário: decidir os achados A1 a A3 do DOC-SMC-08 antes de qualquer pré-registro do SMC.
2. PH-05 (Power of Three), depois da PH-04.
3. Depois disso, o que o Roadmap liberar.
4. Só então o pré-registro do primeiro teste e o levantamento de fontes de dados; nada é contratado sem autorização.

## Pendências abertas

- A regra de pesquisa (DEC-AT-009) veio depois de PH-03.1 a 03.4 e do pacote Wyckoff: a pesquisa dessas entregas é devida e pode propor revisão.
- Não lidos: Grant, Wolf e Yu (2005), o estudo mais próximo de reversão em futuros; outros em DOC-PESQ-SMC-002 §4.
- Lacunas: intraconfluência, interconfluência e fontes originais do SMC.
- Decidido (DEC-AT-013): rodada de pesquisa de Wyckoff, ICT e PO3 antes das PH-04 e PH-05.

## Estado dos PRs (26/12)

PR #21 e PR #23 estão mesclados. Onde a seção de 26/12 de `docs/HANDOFF-ATUAL.md` ainda os trata como abertos, vale este arquivo; o loop não edita `docs/`.
Passagem de sessão aos 55%: `LOOP.md` 5.1.

## Como o usuário trabalha

- Responder em português.
- Pede “perguntas automatizadas” para decidir: pergunta autossuficiente, com recomendação primeiro.
- Fora do loop, merge só com autorização expressa; no loop, ver DEC-AT-016. Homologação é ato próprio, o merge não homologa.
- Nenhuma entrega sem [pesquisa prévia](../00_GOVERNANCA_E_HARNESS/REGRA_DO_AGENTE_PESQUISADOR.md).

## Cuidados operacionais aprendidos

- Mesclar **sempre por squash**, simulando antes: `git commit-tree 'HEAD^{tree}' -p origin/main -m sim` e `python3 -B scripts/context_impact.py ci --commit <sha>`.
- PR que toca o Harness: **um único commit**, com recibo selado sobre a `main` atual; se a `main` andar, refazer.
- PR só do corpus dispensa recibo, desde que **todo** o diff fique no corpus.
- Não empilhar PRs: o squash gera conflito. Refazer sobre a `main` com `git checkout <branch> -- corpus`.
- Fora do corpus, toda mudança passa por `python3 -B scripts/safe_change.py` (ver `AGENTS.md` da raiz). Force-push é bloqueado pelo hook: refazer em branch nova.
- Testes completos exigem `dockerd` ativo e `tesseract-ocr` com idioma inglês.
- `make resume` e `make checkpoint` falham neste ambiente (“unexpected upstream destination”, remoto via proxy): não houve checkpoint formal; não contornar.
- Branches já mescladas são mantidas: o manifesto cita commits delas.
