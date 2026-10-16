# Resultado do smoke preparatório

Data: 2026-10-15 (America/Cuiaba). Configuração: `t2-runtime-20261015-r6`.
Estado: smoke concluído para Python, LangGraph e composição LCEL/LangChain.
[Registro técnico](smoke-20261015.json) contém imagens por ID, hashes das fontes
com alterações locais, evidências e resultados por caso. Não é campanha T4 completa.

| Por candidato | Observado |
|---|---|
| Fluxo válido, 8/80 blocos | DELIVERED sintético em ambos; sete callbacks persistidos por fluxo |
| Cinco mutações D08, 8/80 blocos | Dez recusas pelo gate real; PILOT_FAILED, sem entrega |
| Retomada terminal intacta | DELIVERED mantido sem novo callback; sete receipts |
| Retomada terminal com PDF alterado | Bloqueada por divergência do último receipt; sem callback novo |
| Interrupção antes de freeze e retomada | Exit 75 injetado; retomada blocked, CREATED, receipt pending preservado |
| Interrupção após freeze e retomada | Exit 75 injetado; retomada blocked, PLANNED, receipt pending preservado |

Foram 54 invocações Docker: 39 sucessos esperados, nove bloqueios esperados
(exit 2) e seis interrupções injetadas (exit 75). Os 48 relatórios de worker
diretamente avaliados registram 39 passed e nove blocked; interrupção abrupta
preserva log e SQLite, sem fingir relatório final. Nenhum resultado inesperado
nessa configuração. Sem repetições estatísticas, comparação de custo ou vencedor.

Cada worker verificou usuário não root (UID 1000), escrita negada em root/app/seed,
rede indisponível, somente loopback, ausência de socket Docker, secret de build
e valores de proxy/credenciais no ambiente. Runtime: imagem por ID, rede none,
root readonly, capacidades removidas, no-new-privileges, 2 CPUs, 1 GiB, 128 PIDs,
tmpfs de 64 MiB e timeout por container. Somente saída sintética foi montada.
Isso verifica confinamento externo do controlador confiável do experimento;
não demonstra ownership de jobs de papel nessas imagens. O launcher de tradução
original permanece inalterado e seus testes Docker continuam separados.

Instalação: somente wheels verificados contra os locks, em venv das imagens,
sem frameworks no host nem mudança da imagem de tradução. Inventários locais
por imagem: baseline com pip; LangGraph com 42 distribuições e LangChain com 43,
incluindo pip. Arquivos de licença presentes foram inventariados com hashes.
LangSmith e sqlite-vec não incluem arquivos de licença nesses wheels; os campos
License declaram MIT e MIT/Apache-2.0, respectivamente. Metadados não são revisão
completa de todos os componentes nativos; wheelhouse offline continua pendente.

A revisão independente identificou e levou à correção de retomada sem reconciliação,
reuso implícito, sobrescrita de relatórios, falhas de diagnóstico e cópia irrestrita
de dependências. Regressão de receipts/artefatos e fixture 80 adicionada à suíte.
`make check`: 74 testes com Docker passaram; lint, tipos, formato, integridade
e Score oficial L4 98/105 aprovados. Sem rodada oficial de Harness Eval A/B/C.

Histórico local preservado: r1–r3 foram builds intermediários antes do smoke;
r4 parou antes do worker por permissões dos arquivos da imagem; r5 passou os
12 casos Python, mas parou ao copiar artefatos privados ao UID do container.
r5 tornou a imagem legível ao usuário não root; r6 alinhou UID/GID do runtime ao
host para conservar arquivos privados e permitir conferência. As falhas anteriores
não foram apagadas nem contadas como sucessos de r6.

Próximo: completar variantes/casos determinísticos, recuperação em torno de
checkpoints/efeitos e controlador de repetições/medições da campanha T4. Os
bloqueios de efeito incerto são evidência de parada segura, não de recuperação
bem-sucedida. Tradução real depende dos insumos T3 e de avaliação própria.
