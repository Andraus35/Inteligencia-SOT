# Executar e interpretar a campanha sintética T4

Protocolo: [AVALIACAO-T2.md](../specs/AVALIACAO-T2.md), revisão operacional 1.1.
Código: `scripts/translation_campaign.py` (host),
`scripts/translation_campaign_worker.py` (casos/medições) e
`scripts/translation_worker.py` (adaptadores/callbacks/checkpoints).
O runtime de tradução e seus gates não foram alterados.

A partir da raiz, em host não root com Docker local e CA do ambiente:

```sh
python3 -B scripts/translation_experiment.py build --name campanha-nova
python3 -B scripts/translation_campaign.py --name campanha-nova
```

O build cria imagens por candidato usando wheels com hashes, sem instalar os
frameworks no host. O controlador confere o contexto do build e cria, antes de
executar, `campaign-plan.json`, cópia congelada do protocolo e do controlador.
Preserva imagens/locks, hashes das fontes, commit/diff, seed, fixtures, ordem e
limites. O plano usa criação exclusiva; um nome existente não é reaproveitado.
Saídas ficam em `rag/traducao/work/benchmarks/<nome>/`, ignoradas pelo Git.

São 24 variantes regulares, quatro interrupções e três probes de executor,
com cinco repetições por candidato: 465 observações de controle. Casos executados
em cópias novas usam os mesmos callbacks e gates reais. Reviews e entradas são
fabricados, sem modelo, aprovação humana ou documento real.

Cada probe de papel monta uma etapa sintética readonly, expõe somente a pasta
do tradutor como writable e verifica escrita permitida e recusas `EROFS` com
hashes inalterados. O lock usa outro processo real. Esses testes verificam as
imagens experimentais/controlador; não instalam frameworks no launcher atual.
D11 cobre recusa do executor; interpretação de instrução embutida é o caso P04.

D12 encerra processos abruptamente com exit 75 antes/depois de efeito e de
checkpoint de freeze, em seguida inicia outro processo com a mesma configuração.
Receipt pending bloqueia a retomada sem repetir efeito; checkpoint íntegro permite
retomar e exige sete efeitos e exatamente um evento de freeze-plan. Bloqueio de
efeito incerto não é contado como recuperação automática. Os estados, receipts,
eventos e saídas dos dois processos são preservados.

As cinco execuções frias por tamanho alternam candidatos. Frio significa processo
novo, sem esvaziar cache do sistema operacional. Na fase quente existem três
workers residentes, aguardando entrada; apenas um recebe trabalho por vez. Cada
um tem um aquecimento excluído e vinte runs novas, com ordem alternada. A memória
dos workers ociosos faz parte da condição do ensaio; RSS é pico do processo,
sem estimativa de incremento por run. O controlador mata e confirma o término
de uma sessão que falhe antes de medir outra, e preserva a execução incompleta.

Limites efetivos: 2 CPUs, 1 GiB e 128 PIDs por container, rede none, root readonly,
usuário não root, capacidades removidas e no-new-privileges. `/tmp` usa tmpfs de
64 MiB; somente saídas sintéticas são montadas. Teto global de duas horas,
900 s por job/fase quente. Falha interrompe o candidato; trabalho restante fica
não executado. Não há retry oculto nem redução retroativa da amostra.

Métricas separam preparação, execução, callbacks, I/O de checkpoint, CPU e bytes
persistidos. Execução inclui construção do adaptador e validação de receipts.
CPU inclui preparação. I/O de checkpoint mede cursor/fsync/replace em Python e
LCEL, ou SqliteSaver.put + put_writes em LangGraph com durability sync; não cobre
todo trabalho do runtime. Esses tempos se sobrepõem e não devem ser somados.
Registrar n, mediana, extremos e IQR inclusivo; sem percentis de cauda ou teste de
significância com esta amostra. Warmup, falhas e não executados ficam explícitos.

O relatório consolidado deve conferir contagens e hashes antes de interpretar
as estatísticas. Todos usam o mesmo harness: sucesso demonstra integração dos
adaptadores com esses controles, sem certificar semântica ou superioridade do
framework. Seleção T6 depende também do piloto, recursos, manutenção e decisões
cabíveis; corpus e envio remoto permanecem atos separados.
