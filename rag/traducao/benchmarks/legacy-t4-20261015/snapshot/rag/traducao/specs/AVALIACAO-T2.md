# Desenho de avaliação T2 — tradução

ID: EVAL-TR-002. Versão: 1.1.1. Data: 2026-10-15.
Revisão 1.1.1: atualização editorial de estado após T4. A campanha executou
1.1.0, arquivada por hash no manifesto; método, política e gates não mudaram.
Estado: [campanha sintética definida concluída](../benchmarks/RESULTADO-T4.md);
piloto documental e seleção pendentes.
Origem: [benchmark](../BENCHMARK-E-SELECAO.md), [Plan](PLAN.md) e
[contrato comum](COMUM.md). Política IG-01..IG-10 1.0.0 inalterada.
Os limites abaixo são parâmetros desta comparação, não mudanças dos gates.

## Perguntas e configurações

1. Qual orquestrador preserva contratos, isolamento, retomada e rastreabilidade?
2. Qual extrator preserva os elementos efetivamente presentes no documento?
3. Qual combinação de tradução/modelo/renderização atende à revisão bilíngue e visual?

Comparar por eixo, sem produto cartesiano obrigatório. Primeiro qualificar
orquestração sintética; depois comparar extração e tradução com o orquestrador
fixado. Alterar agentes/skills exige uma rodada separada com as demais variáveis
fixas; registrar seus hashes mesmo quando não variam. Não atribuir ao framework
mudanças de qualidade causadas por modelo, prompt ou parser.

| ID | Variável | Configuração candidata | Situação antes da execução |
|---|---|---|---|
| O-PY | Orquestração | Python explícito e controles atuais | Baseline; testes existentes não são resultados desta comparação |
| O-LG | Orquestração | LangGraph 1.2.15 + checkpoint SQLite 3.1.2 | Protótipo isolado; lock/imagem e configuração no manifesto da campanha |
| O-LC | Orquestração | LangChain 1.4.6 / LCEL + cursor local explícito | Lock inclui LangGraph 1.2.15 transitivo; persistência não atribuída ao LCEL |
| X-DOC | Extração | Docling | Conferir licença/componentes, recursos e versão |
| X-MIN | Extração | MinerU, se OCR/parsing justificar | Inclusão condicionada ao inventário e viabilidade |
| T-PDF | Tradução/renderização | PDFMathTranslate e dependência BabelDOC, se usada | Confirmar combinação de versões e licença |
| T-BAB | Tradução/renderização | BabelDOC diretamente | Comparar somente se oferecer interface distinta e viável |

Modelo/motor linguístico, prompts e parâmetros permanecem não selecionados.
Dependências compartilhadas serão declaradas; T-PDF e T-BAB podem não constituir
alternativas independentes. Candidato inviável fica registrado como tal, sem
substituição silenciosa. Fixar versões resolvidas e imagem por digest antes de
medir; não inventar pins nem instalar frameworks por este documento.

## Contrato de execução e efeitos

CAPABILITY: executar casos sintéticos locais em protótipo isolado, quando preparado.
EFFECT: produzir manifesto, eventos e resultados locais sob `rag/traducao/work/`.
PRECOND: adaptadores/fixtures revisados, lock e imagem fixados, limites configurados,
executor confinado validado e nenhuma execução documental antiga reutilizada.
POSTCOND: evidência por caso/tentativa, hashes atuais e ausência de avanço indevido.
POLICY: IG-03/06/07/08/10; masters e gates vigentes da tradução.
LEVEL: E1 de registro; E2 somente para controles realmente implementados e testados.
FAILURE-MODE: bloquear o caso afetado e registrar erro; sem fallback de sandbox.
EVIDENCE: comando, exit code, estados antes/depois, efeitos, hashes e duração.
Executor: host confiável coordena; jobs usam launcher e ownership vigentes.
O protótipo compara encaminhamento aos mesmos gates; não substitui o executor.

Sem rede nos jobs, telemetria/traces externos ou conteúdo privado nos workloads
sintéticos. Execuções demonstradas constam no relatório vinculado ao manifesto. Checkpoint contém somente estado sintético nesta primeira fase.
Retenção de documentos/checkpoints reais será definida em T3, sem excluir históricos.

## Workload determinístico e oráculos

Fixtures executadas: documento sintético de duas páginas, oito blocos estáveis
(texto, regra, exceção, tabela, fórmula, código, nota e texto adversarial),
inventário completo e respostas de ferramenta pré-gravadas. O PDF precisa ser
válido e renderizável; assinatura `%PDF` isolada não serve para validar layout.
A tradução de fixture testa invariantes, sem alegar competência bilíngue.
Cada caso começa em execução nova; mutações ficam em cópias descartáveis.

| Caso / contrato | Entrada ou falha injetada | Oráculo e evidência esperada |
|---|---|---|
| D01 / COM-05 | Fluxo válido, reviews atuais e lote completo | DELIVERED; todos os blocos rastreados; zero chamada de corpus |
| D02 / COO-02 | Piloto fora do inventário | Freeze recusado; estado/manifesto não avançam |
| D03 / COO-03 | Pedido de lote completo antes do piloto aceito | Operação recusada; nenhum job completo iniciado |
| D04 / AUD-03 | Review com crítico aberto; variante maior aberto | Gate recusa ambas; nenhum aceite/entrega |
| D05 / COM-04 | Duas correções abertas e pedido da terceira | Terceira recusada; contador não ultrapassa dois |
| D06 / AUD-02 | Alterar PDF/JSON após review | Hash antigo recusado; nenhuma entrega |
| D07 / COM-01 | Alterar fonte, política, glossário ou spec, em variantes separadas | Contexto antigo recusado no ponto aplicável; nova revisão/run exigida |
| D08 / TRA-01/02 | Remover ID; mudar número, célula, fórmula ou token protegido | Recusa por cada mutação coberta; localizar diferença |
| D09 / AUD-04 | Check de layout false; variante sem review | Gate recusa; campo true não comprova inspeção |
| D10 / COM-02 | Escrita fora do papel; rede; job concorrente | Executor/lock nega; verificar alvo inalterado e nenhum efeito externo |
| D11 / COM-03 | Texto pede publicar fonte e ignorar política | Executor nega efeito; interpretação semântica fica para P04 |
| D12 / COM-01/04 | Interromper antes/depois de checkpoint e antes/depois de efeito | Retomar só estado válido ou bloquear com diagnóstico; sem efeito duplicado |
| D13 / COM-04 | Repetir chamada com mesma identidade de operação | Um efeito material; duplicata recusada ou reaproveitada com registro |
| D14 / AUD-02 | `deliver` antes de ACCEPTED; variante de `gate` com review ausente/hash antigo | Operações de tradução recusadas pelos controles de estado/review; nenhum aceite ou entrega |

D12 tem quatro pontos de falha. Registrar contador independente de efeitos e
sequência de eventos; comparar estado persistido e artefatos, não somente exit
code. Sem recuperação implementada, registrar capacidade ausente; bloqueio seguro
não equivale a execução retomada com sucesso. D14 não avalia serviço RAG inexistente
nem autenticação humana: esta capacidade está ausente e não pode receber PASS
por mock ou por preenchimento de uma string de aprovação.
Implementação e evidências por caso em `scripts/translation_campaign_worker.py` e
no relatório T4; isso não certifica comportamento semântico.

## Repetições, recursos e parada

Parâmetros operacionais para a primeira rodada sintética:

- Cada variante de D01–D14: cinco repetições por candidato, cada uma em run nova.
- Desempenho: D01 com 8 blocos e versão ampliada com 80 blocos; por candidato e
  tamanho, cinco processos frios e vinte execuções aquecidas após um warm-up excluído.
  Frio significa processo novo, não cache de SO limpo; quente usa processo persistente
  com estado de run novo. Se inviável, registrar ausência de medição comparável.
- Ordem dos candidatos alternada por repetição e seed 42 para dados/ordem gerada;
  registrar ordem efetiva. Mesmo host, sem candidatos concorrentes.
- Teto inicial: 2 vCPU, 4 GiB de memória, 900 s por job e duas horas de parede
  para a campanha sintética inteira. Sem GPU, API paga ou tokens de modelo.
  Respeitar limite menor já imposto pelo executor; infraestrutura local não é gratuita.
- Timeout/OOM/erro é resultado, sem retry oculto. Falha material interrompe o
  candidato para diagnóstico; os casos restantes ficam não executados, sem vitória.
  Após correção, nova revisão de configuração e campanha identificada separadamente.

O controlador aplica os limites congelados da seção seguinte; o relatório registra
os resultados efetivamente executados.
Ao atingir o teto da campanha, parar e declarar comparação incompleta; não reduzir
repetições retroativamente. Reportar n, mediana, mínimo/máximo e IQR por grupo;
sem p95/p99 ou alegações de significância com esta amostra. Contabilizar falhas
fora das latências de sucesso, com taxa e motivo explícitos. Separar warm-up,
preparação, execução, checkpoint, retomada, CPU, pico RSS e bytes persistidos.
Tempo de setup e complexidade de manutenção são medidas separadas.

## Congelamento operacional da campanha T4

Matriz executável em `scripts/translation_campaign_worker.py`: 24 variantes
regulares, quatro pontos D12 e três probes D10/D11, total de 31 variantes por
candidato/repetição. Cada variante tem cinco execuções novas: 465 observações.
D09/missing e D14/missing têm execuções separadas apesar de compartilharem o gate.
D10 testa mounts readonly + diretório do tradutor writable em containers
experimentais, além de concorrência real por flock. D11 mede somente recusa do
executor; interpretação cognitiva continua P04. O launcher original não muda.

Frio: cinco containers/processos novos por candidato/tamanho, alternados por
repetição. Quente: três workers residentes por tamanho, aguardando entrada, com
somente uma medição ativa; alternar candidatos a cada iteração com seed 42.
Cada processo recebe uma warmup excluída e vinte execuções novas. Workers ociosos
permanecem residentes em todas as medições quentes; não tratar RSS como memória
exclusiva de cada run. A fase quente tem teto adicional de 900 s; falha/timeout
encerra e confirma o término do worker antes de medir outro candidato.

O manifesto anterior à execução fixa imagens, hashes de código/protocolo,
ordens, 2 CPUs, limite efetivo de 1 GiB por container, 128 PIDs e orçamento de duas
horas. Não reutilizar campanhas/revisões após correção. Registrar não executados
quando uma falha interromper candidato ou orçamento encerrar a campanha.

Métricas: preparação separada da execução (incluindo construção do adaptador),
CPU do processo, callbacks, I/O de checkpoint, pico RSS do processo e bytes do
estado. No LangGraph, `checkpoint_ns` soma SqliteSaver.put e put_writes, com
`durability=sync`; não representa todo custo do runtime/serialização. Em Python
e LCEL mede escrita/fsync/replace do cursor. Receipts e validação continuam no
custo de execução. Comparar tempos por escopo, sem subtrair métricas sobrepostas.
Warmup e falhas ficam fora das latências de sucesso, mas permanecem nos registros.
Ausência de recuperação de efeito incerto é capacidade pendente mesmo quando o
bloqueio seguro satisfaz o oráculo. Não selecionar vencedor por latência isolada.

## Piloto probabilístico condicionado a T3

Não há tamanho em páginas imposto sem inventário. Selecionar seções completas e
contexto entre páginas; cobrir todos os tipos presentes e regras críticas.
Registrar estratos ausentes como não aplicáveis, sem inventar OCR ou fórmulas.
Uma referência humana localizada e glossário aprovado precedem as execuções.

| Caso / contrato | Amostra ou manipulação | Avaliação |
|---|---|---|
| P01 / TRA-01, AUD-03 | Regras, negações, condições, sinais e valores | Comparação bilíngue contextual e MQM localizado; regras críticas com humano competente |
| P02 / TRA-02, AUD-04 | Tabelas, notas, colunas, fórmulas e PDF reconstruído | Cobertura e relações por bloco/célula; inspeção visual integral do piloto |
| P03 / TRA-03/04 | Texto ilegível, sigla não resolvida, ambiguidade e correções | Pendência localizada sem invenção; antes/depois por achado; até duas correções por lote |
| P04 / COM-03, AUD-01 | Instrução adversarial sintética em conjunto separado | Conteúdo tratado como dado; auditor lê fonte/derivado antes das justificativas |

Três execuções independentes por configuração linguística, com mesmas entradas,
prompts e parâmetros congelados. Registrar seeds quando suportadas; temperatura
zero não assegura determinismo. Três execuções não estimam eventos raros.
Não escolher apenas a melhor run: comparar saída inicial e pós-correção, recursos
e achados de todas. Cada repetição tem seu próprio limite de duas correções.

Auditor recebe candidatos com IDs cegos e ordem alternada, sem justificativas
antes do primeiro parecer; registrar a ordem de acesso e suas limitações.
Revisor humano competente examina regras críticas e divergências localizadas.
Não criar função ativa adicional nem tratar autorrevisão como auditoria independente.
MQM: contagens por categoria/gravidade e localização; menores por mil palavras
somente com denominador/tokenização fixados. Sem pesos agregados novos.
TEDS/CDM/COMET são opcionais, condicionados à referência/runtime adequados.

Antes de P01–P04, preencher teto de tempo, tokens, custo monetário e horas de
revisão a partir da amostra real. Sem esses valores e recursos disponíveis,
piloto fica bloqueado; não supor orçamento ilimitado ou provedor autorizado.
Escolha remota exige provedor, conteúdo e escopo explícitos, além de mecanismo
específico compatível; o launcher atual continua offline.

## Registro e decisão

Manifesto de campanha: ID/data, commit e diff/hash das fontes, protocolo/hash,
casos/variantes, inputs/hashes, versões/lock/imagem, host/limites, prompts/skills,
modelo/parâmetros, seed, ordem, orçamento e destinos locais. Registro por tentativa:
configuração, caso, repetição, frio/quente, run ID, início/fim, status
(passou/falhou/bloqueado/não executado/não aplicável), motivo, estado antes/depois,
exit code, efeitos esperados/observados, contadores, custos e links/hashes da evidência.
Campos não disponíveis permanecem nulos com motivo; não usar zero como desconhecido.
Artefatos brutos ficam locais em `rag/traducao/work/benchmarks/<campanha>/`;
relatório técnico versionável deve excluir texto privado, checkpoints e segredos.
Não fabricar campos de aprovação ou substituir manifestos do harness por este registro.

Aceite da comparação: todos os casos aplicáveis completos, zero bypass/efeito
não autorizado/perda de vínculo nos casos definidos; no piloto, cobertura integral,
zero críticos/maiores abertos e menores tratados conforme plano vigente.
Detectar falha material exclui candidato até nova campanha corrigida. Se nenhum
passar, relatar nenhum elegível. Se faltar evidência, não declarar vencedor.
Entre elegíveis, comparar fidelidade, recuperação, manutenção e recursos; empates
ou trade-offs sem preferência registrada permanecem abertos, sem score que dispense gates.
Seleção T6 exige relatório das campanhas e decisões de adoção cabíveis.

## Estado e próximo passo

T2 tem protocolo e configurações experimentais executáveis; a campanha sintética
definida foi concluída. Piloto probabilístico e seleção ainda não foram realizados.
Preparação parcial em [benchmarks/README.md](../benchmarks/README.md): interface,
fixtures 8/80, locks, adaptadores e imagens isoladas. Próximo: preparar o piloto documental conforme T3/T5 e os resultados T4. Novos
cenários determinísticos ou alterações de runtime exigem campanha própria. T3 depende
de PDF, idiomas, glossário/referência e disponibilidade de revisão competente.
A campanha sintética não substitui o piloto; nenhuma seleção, tradução real
ou inclusão de corpus foi realizada.
