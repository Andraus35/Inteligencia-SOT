# Benchmark público e contenção de decodificação — 2026-10-14

**O baseline Marian foi medido no WMT24++ en→pt-BR: BLEU33,70 / chrF2 57,65.**
Foram encontrados seis estouros de decodificação com repetição degenerada.
Uma contenção testada eliminou os estouros nos seis casos, mas omitiu ocorrências
legítimas nos dois controles. **Essa configuração não foi adotada.** O gate D
existente recusou ambos os controles alterados. A maturidade continua sem
qualificação de98%; não há MQM humano nem homologação do tradutor LLM completo.

## Dados, baseline e resultado

Dataset `google/wmt24pp`, revisão `fd7405c06494bc66a57b25f55d217a72f96e60dc`,
configuração `en-pt_BR`, referência `target`, licença Apache-2.0 na card pinada.
JSONL825656bytes, Git blob `b34b77514c70b66e145a763d4915f319fd47e050`,
SHA256 `502fa1c3eef72f8a53b1f88554bc1bc89b0ed31962091310b38024b14795ff35`.
Download conferido contra tamanho/blob da árvore na revisão, com SHA256 local.
Não foi executado builder remoto ou código do dataset.

Das998 linhas, 37 fontes inadequadas e1 canário foram excluídos com motivos
preservados. Os960 segmentos elegíveis pertencem a170 documentos. Um texto
exatamente duplicado aparece duas vezes no mesmo documento; não foi removido
retrospectivamente. Quase-duplicatas e contaminação não foram descartadas.

| Domínio | Segmentos | Documentos | BLEU | chrF2 |
|---|---:|---:|---:|---:|
| Corpus completo | 960 | 170 | 33,70 | 57,65 |
| news | 149 | 17 | 34,95 | 60,94 |
| social | 494 | 34 | 36,84 | 59,31 |
| speech | 111 | 111 | 33,19 | 59,13 |
| literary | 206 | 8 | 25,62 | 50,50 |

[Score exato e assinaturas](../rag/traducao/work/wmt24pp-diagnostic-20261014/auditor/score-candidate.json).
SacreBLEU2.5.1, BLEU case:mixed/tokenize13a/smooth:exp/eff:no e
chrF2 char6/word0/beta2/space:no. Controle de referência idêntica produziu
BLEU100 e chrF100 em960 segmentos. São scores de similaridade, não percentuais
de fidelidade, MQM ou comparação suficiente para escolher o melhor motor.
As seis saídas problemáticas permanecem no score completo.

Baseline: `Helsinki-NLP/opus-mt-tc-big-en-pt`, revisão
`9f2863d807ecf91a374bdbecb8d01e402e90622e`, convertido previamente com
CTranslate2 4.6.0 int8, SentencePiece0.2.1, CPU2, beam4 e tag `>>pob<<`.
Modelo convertido SHA `5c2b607d9f0c00e935a00a497aa4c523225288697fbca57ddb7f9ee96fe80006`.
Não houve download/instalação de modelo nesta rodada. A instalação local
isolada de métricas tem dependências e arquivos pinados no work/.

O [plano anterior ao candidato](../rag/traducao/work/wmt24pp-diagnostic-20261014/coordenador/plan-before-candidate.json)
fixou fontes, referências, código, dependências e parâmetros. A inferência em
Docker durou706,17s (709,31s incluindo lançamento), peak RSS730,8MiB;
entrada máxima237 tokens, abaixo do limite512. Limites: CPU2/RAM1GiB,
filesystem readonly, rede none, imagem pinada. Referências/raw/raiz/socket não
foram montados no candidato; inspeção independente confirmou os mounts efetivos.
Documentos/contexto são preservados na entrada, mas Marian traduz segmentos
sem consumir seus vizinhos. **Não é a cadeia completa com pós-edição/auditor LLM.**

## Falhas reais e teste controlado de correção

Os segmentos145,177,211,608,698,719 chegaram a512 tokens de saída. O
[registro das evidências](../rag/traducao/work/wmt24pp-diagnostic-20261014/auditor/decode-cap-evidence.json)
mostra repetição de palavras/subpalavras/símbolos e crescimento anormal. Isso
exige correção/revisão; aumentar o limite não foi tratado como solução.

Um [experimento separado](../rag/traducao/work/wmt24pp-diagnostic-20261014/coordenador/probe-plan.json),
registrado antes da execução, comparou no_repeat_ngram_size0 e3 em seis fontes
problemáticas e dois controles novos com repetição legítima de identificadores.
Foram16 inferências sobre8 fontes, desenvolvimento exposto, não holdout cego.
Modelo, tag, beam, limite512 e tokenizers permaneceram fixados.

| Predicado observado | A: configuração original | B: impedir trigramas repetidos |
|---|---:|---:|
| Limite512 atingido nas seis fontes problemáticas | 6/6 | 0/6 |
| Controle X9: ocorrências preservadas/esperadas | 3/3 | 2/3 |
| Controle ABC123: ocorrências preservadas/esperadas | 3/3 | 2/3 |
| Gate D nos dois controles válidos | 2 passam | 2 recusados |

[Resultados brutos](../rag/traducao/work/wmt24pp-diagnostic-20261014/probe-output/probe-result.json)
e [execução do D existente](../rag/traducao/work/wmt24pp-diagnostic-20261014/auditor/probe-existing-D-gate.json).
O D recusou B por `literal_numbers` e `protected_token`; seu código não foi
alterado. Eliminar loop não demonstra preservar conteúdo. B não passou nos
controles de preservação, não substituiu o baseline nem entrou em produção.
Não foram atribuídos rótulos MQM humanos a esses resultados.

## Correção do helper e validação técnica

O [helper permanente](../scripts/translation_wmt24pp.py) prepara painéis
fonte-only/referências separados, filtra com registro de exclusões e exige
cobertura/ordem/documento/SHA para pontuar. A
[spec](../rag/traducao/specs/WMT24PP-DIAGNOSTIC.spec.md) e a
[skill](../.agents/skills/translation-maturity/SKILL.md) documentam seus limites.
Origem dos hashes e host permanecem confiáveis; este helper não substitui o
gate de produção com openat nem autentica pré-registro contra o próprio host.

Preparação reproduzível a partir do raw já conferido, usando uma saída nova:

```sh
python3 -I scripts/translation_wmt24pp.py prepare \
  --dataset rag/traducao/work/wmt24pp-diagnostic-20261014/raw/en-pt_BR.jsonl \
  --dataset-sha256 502fa1c3eef72f8a53b1f88554bc1bc89b0ed31962091310b38024b14795ff35 \
  --output rag/traducao/work/SEU_NOVO_DIAGNOSTICO
```

`SEU_NOVO_DIAGNOSTICO` é placeholder; não reutilizar uma saída existente. O CLI
`score --help` documenta os quatro vínculos de arquivo/SHA e a saída nova.
Inferência e pontuação isoladas efetivamente executadas estão nos scripts e
recibos pinados em `work/wmt24pp-diagnostic-20261014/coordenador/`;
`run_score.py` monta snapshot confiável e as métricas instaladas separadamente.
Não executar o candidato com referência/raw montados nem acrescentar seu caminho
de código ao import do scorer. Para nova rodada, preparar novos caminhos e plano,
mantendo dados/resultados anteriores.

A revisão independente encontrou referências malformadas aceitas pelo score
quando mutadas junto com o candidato: ID negativo, documento vazio e SHA
numérico; documento-lista causava TypeError. Os painéis reais pinados eram
válidos e não foram afetados. A correção passou a exigir ID inteiro não negativo,
documento string não vazio/budget e SHA hexadecimal64 nas duas entradas.
Os contraexemplos agora recebem exit2/REJECTED, sem criar score.

A geração/pontuação inicial usou snapshot60034d67635e, congelado previamente.
O helper corrigido é `a7ccf4ca08b3dfac53a8438359d039b679a9b6b736226a4f7255b4faa309070d`.
Revisor independente repetiu a pontuação com as duas versões: relatórios inteiros
idênticos nos960 segmentos, inclusive domínios e assinaturas. A mudança endurece
entrada inválida; não ajusta score, filtro ou modelo com base no resultado.

- Suíte geral iniciada na versão anterior:473 testes PASS em1021,05s, Docker,
  lint/tipos/formato/governança e L4 estrutural98/105 (93%). Ela não inclui os dez
  novos casos adicionados depois da coleta.
- Versão final:37 testes do helper e51 do avaliador de maturidade, **88 PASS
  em11,08s**; nova revisão isolada do helper37/37 e replays CLI.
- Lint, mypy20 arquivos, formato35 arquivos, governança e diff conferidos novamente
  após a correção. Não declarar483 testes como executados nesta rodada.

[Revisão independente](../rag/traducao/work/wmt24pp-diagnostic-20261014/independent/REVIEW.md)
e seu fechamento aditivo ficam no work/; hashes/recibos no
[ledger desta entrega](wmt24pp-diagnostic-20261014.json).

## Pacote MQM e próxima dependência real

[HTML para revisão](../rag/traducao/work/wmt24pp-diagnostic-20261014/auditor/MQM-review-pending/review.html)
e [rascunho de anotação](../rag/traducao/work/wmt24pp-diagnostic-20261014/auditor/MQM-review-pending/annotation-draft.json):
960 amostras/170 documentos,1132 assets vinculados, fontes contextuais, candidatos
UTF-8 exatos e referências. A página local orienta fonte→candidato→referência;
não autentica cegamento. Todos os campos critical/major/minor/errors permanecem
null e o estado PENDING. Null não significa zero erros.

Mesmo supondo170 documentos independentes sem qualquer falha, o limite inferior
hipotético com alpha0,05/22 seria96,48%, abaixo de98%; não é taxa observada.
O perfil exige302 clusters independentes sem falhas por endpoint. Dados públicos
adicionais e holdout técnico privado precisam de desenho/competência próprios.

Próximo avanço: corrigir/revisar as seis falhas com preservação integral da fonte,
sem impor corte textual; avaliar o tradutor/pós-editor LLM real com identidade
fixada; obter MQM bilíngue competente e holdout de domínio. No livro, continuam
pendentes o inventário OCR/referência e `AUD-SAMPLE02-001`. Os63 arquivos dos
pilotos e dois originais permanecem intactos; não houve tradução nova do livro,
transmissão documental, migração de runs ou liberação ao corpus.
