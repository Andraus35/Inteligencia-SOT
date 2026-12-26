# DEC-AT-016 — Autonomia do loop

- **Data:** 2026-12-26.
- **Autoridade:** usuário.
- **Rodadas:** o loop encadeia rodadas, na sessão em andamento, até precisar do usuário.
- **Merge:** PRs abertos pelo loop, só com documentos do corpus, são mesclados sem perguntar quando o CI e o squash simulado passarem.
- **Homologação:** delegada ao loop para os documentos que ele produzir. O estado é `APPROVED_BY_LOOP`, distinto de `APPROVED_BY_USER`.
- **Risco aceito:** sem revisão independente; o CI não avalia conteúdo.
- **Permanece do usuário:** G1, comparação com o SOT, pré-registro, fontes de dados e contratação, mudança nas regras do loop e da governança, alteração de documento `APPROVED_BY_USER` e tudo fora do corpus.
- **Mantido:** ao vivo, sem agendamento, uma tarefa por rodada e no máximo 2 subagentes (DEC-AT-014).
