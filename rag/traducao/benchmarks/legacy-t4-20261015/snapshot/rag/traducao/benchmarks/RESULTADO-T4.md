# Resultado da campanha sintética T4

Data: 2026-10-15 (America/Cuiaba). Campanha `t4-20261015-campaign`, protocolo operacional 1.1.0.
Estado: matriz determinística definida concluída; nenhuma seleção T6.
[Registro técnico](campanha-t4-20261015.json) conserva contagens, estatísticas, imagens e hashes.
Procedimento: [CAMPANHA-T4.md](CAMPANHA-T4.md).

Foram **465 verificações no total** (31 × 5 repetições × 3 candidatos), todas com
o resultado esperado. Houve 66 containers: 15 suítes, 15 probes de papel/rede,
30 frios e seis workers quentes. Nenhum candidato interrompido, falha inesperada,
retry ou observação não executada. D10.network e D11.executor compartilham probe;
as 465 verificações não são amostras independentes.

Execução entre 10:20:51 e 10:26:22 locais; último resumo gravado após 330.4 s, dentro de duas horas.
Build, revisão e pré-testes ocorreram antes desse intervalo.

## Controles e retomada

Os três adaptadores preservaram gates de piloto, achados críticos/maiores, limite
de duas correções, cobertura/invariantes, fonte/política/plano/spec e vínculo de
review. Entrega antecipada, review ausente e hash antigo foram recusados. A chamada
duplicada de freeze reaproveitou receipt, sem novo efeito. Os probes negaram
escrita fora do tradutor com EROFS e hashes inalterados, bloquearam rede e o teste
de concorrência por flock recusou o segundo processo.

D12 teve 30 retomadas após interrupção de checkpoint que chegaram a DELIVERED
sintético, com sete efeitos e exatamente um evento freeze-plan. Outras 30 retomadas,
interrompidas antes/depois de efeito, bloquearam receipt pending sem repetir efeito.
Esse segundo resultado prova parada segura; recuperação automática desse intervalo
continua ausente. D11 comprova controle do executor, sem avaliar percepção por modelo.

## Tempo e memória observados

Houve **150 execuções medidas**, mais seis aquecimentos excluídos. Por candidato
e tamanho: cinco processos frios e vinte runs quentes, alternados por repetição.
Frio não limpa cache do SO. Quente mantém três processos residentes, somente um
com trabalho ativo. Latência abaixo é execução do adaptador/harness (inclui sua
construção e validação de receipts), separada da preparação e do start do container.

| Candidato | Blocos | Frio: mediana (IQR), ms | Quente: mediana (IQR), ms | RSS quente mediano, MiB |
|---|---:|---:|---:|---:|
| python | 8 | 213.47 (12.59) | 212.95 (22.00) | 30.04 |
| python | 80 | 226.44 (26.44) | 218.37 (23.35) | 30.22 |
| langgraph | 8 | 773.32 (30.17) | 240.30 (36.36) | 76.08 |
| langgraph | 80 | 841.30 (82.50) | 252.26 (18.93) | 76.91 |
| langchain | 8 | 705.57 (110.86) | 213.73 (34.76) | 67.85 |
| langchain | 80 | 720.83 (76.00) | 219.42 (19.30) | 68.16 |

Medianas quentes de Python e LCEL foram próximas neste workload. Python teve
menor latência fria e menor pico RSS; LangGraph acrescentou custo neste protótipo
com SQLite e durability sync. Isso não mede tradução, valor operacional de outras
funções do framework ou desempenho em outro domínio. Sem teste de significância
ou escolha por média/latência: T6 continua dependente das demais evidências.

O JSON inclui n, extremos e IQR de preparação, execução, callbacks, checkpoint,
CPU, RSS e estado persistido. CPU inclui preparação; RSS é pico do processo,
compartilhado entre as runs quentes. Checkpoint mede cursor/fsync/replace em
Python/LCEL e SqliteSaver.put + put_writes em LangGraph, sem incluir todo runtime.
Tempos sobrepostos não devem ser somados. UTC de início/fim de cada run quente
não foi coletado; durações monotônicas, ordem e timestamps dos eventos do harness
foram preservados. Não preencher esses campos com tempos inventados.

## Ambiente, revisão e limites

Runtime observado: CPython 3.12.15, SQLite 3.46.1, Linux x86_64, Docker 28.4.0.
O cgroup de cada imagem confirmou 2 CPUs, 1 GiB e 128 PIDs. O host tinha quota
de 2 CPUs e limite de 8 GiB. Imagens por ID, rede none, root readonly, usuário
não root e somente mounts sintéticos; launcher de tradução original inalterado.

Revisão independente corrigiu falso PASS após falha de checkpoint e viés de
ordem nas medições. Timeout quente encerra/confirma o worker antes do próximo.
Regressões específicas verificam essas falhas. `make check`: **76 testes com
Docker**, lint, tipos, formato, integridade e Score oficial **L4 98/105** passaram.
Não houve rodada oficial de Harness Eval A/B/C. Pré-testes e seus builds foram
preservados em áreas locais próprias e não misturados à campanha final.

Os mesmos controles e dados fabricados foram usados pelos três candidatos.
Isso demonstra integração com o harness, sem revisão humana ou tradução real.
Todos atendem aos cenários determinísticos definidos, com os limites de retomada
descritos. Nenhum conteúdo foi aprovado para corpus ou enviado a um tradutor remoto.

Próximo: T3/T5, obter PDF, par de idiomas, glossário/referência, revisão competente
e orçamento para comparar extração e qualidade bilíngue/visual. Selecionar em T6
somente após essa evidência; novos casos determinísticos exigirão nova campanha.
