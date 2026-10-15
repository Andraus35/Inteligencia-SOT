# Pós-edição das seis falhas públicas — 2026-10-14

**As seis saídas degeneradas do Marian receberam novas traduções desde a fonte,
por LLM interno em papel de tradutor.** Um auditor em contexto distinto examinou
as fontes antes de receber os alvos; não identificou defeito ou dúvida material
nos oito blocos examinados: seis correções e dois controles válidos.
O D existente passou nos oito e recusou uma mutação numérica controlada.
Isso não certifica fidelidade integral, revisão humana ou maturidade de 98%.

## Resultado observado

| Predicado | Resultado |
|---|---|
| Fontes públicas corrigidas | 145,177,211,608,698,719 |
| Revisão P interna | 8 clear, 0 defect, 0 uncertain; visual/PDF inaplicável |
| D recalculado | 8 blocos passam, números e tokens protegidos conservados |
| Controle negativo | Trocar 2009 por 2010 no alvo é recusado |
| Candidato público derivado | 960 linhas; apenas 6 alvos alterados, 954 preservados |
| Controles com repetição legítima | X9 e ABC123 continuam com 3/3 ocorrências |
| Produção/livro/corpus | Nenhum parâmetro, run ou aprovação alterados |

As correções preservam URLs, handles, marcas, nomes, soletração, valores e
proibições da fonte. O texto completo foi reconstruído a partir do original;
não foi aplicada limpeza de repetição ou corte de cauda ao baseline. A restrição
no_repeat_ngram_size=3 continua não adotada: na rodada anterior ela omitiu identificadores
legítimos. A geração Marian original e seu relatório de seis caps permanecem
intactos; não se atribui metadado de decodificação do Marian ao texto do LLM.

[Comparação local das seis fontes/versões completas](../rag/traducao/work/wmt24pp-postedit-20261014/coordenador/comparison.html).
[Verificação D/P e cobertura](../rag/traducao/work/wmt24pp-postedit-20261014/coordenador/verification.json).

## Métricas auxiliares no corpus completo

| Candidato | BLEU 13a | chrF2 |
|---|---:|---:|
| Baseline Marian bruto | 33,6979 | 57,6504 |
| Mesmo baseline com seis pós-edições LLM | 33,7239 | 57,9588 |

[SacreBLEU 2.5.1 e assinaturas exatas](../rag/traducao/work/wmt24pp-postedit-20261014/coordenador/score-postedited.json).
Scorer confiável a7ccf4ca08b3, snapshot fora do candidato, Python -I/Docker sem
rede, referências e arquivos vinculados por SHA. P foi selado antes de D,
referências e scores. Métricas não foram usadas para selecionar redação.
O BLEU social caiu ligeiramente enquanto chrF subiu; uma média de similaridade
não substitui julgamento contextual ou preservação de invariantes.

O conjunto é público e os seis casos foram escolhidos por falhas já observadas:
**desenvolvimento exposto, não teste cego/holdout**. Os outros 954 alvos continuam
sem nova revisão LLM nesta rodada. Não é avaliação da cadeia LLM completa em 960
fontes nem benchmark competitivo de modelos. A versão específica do LLM interno
não está exposta e foi registrada como desconhecida, sem inventar identidade.

## Separação entre autoria, auditoria e controle

O [plano original](../rag/traducao/work/wmt24pp-postedit-20261014/coordenador/plan-frozen.json)
fixou fontes/contexto/escopo antes de iniciar o tradutor. O autor recebeu somente
seis fontes/contextos e tokens, sem targets WMT, baseline defeituoso ou scores.
Os dois controles válidos foram copiados exatamente pelo coordenador da versão
original, fora das 960 linhas públicas. Não houve reescrita do autor pelo host.

O auditor primeiro escreveu e selou
[source-reading.json](../rag/traducao/work/wmt24pp-postedit-20261014/auditor/source-reading.json),
SHA d8b809bddbe20491c93e84f6c6f80eb25a1df990435a7b4aa0e1b157e6a0cd8f.
Só depois foi divulgado o pacote de alvos c5d765576e5be1b7aadffd3efba60f7d96899f79ce5957fdbb2ad377d1303b44.
O [P selado](../rag/traducao/work/wmt24pp-postedit-20261014/auditor/probabilistic-review.json),
SHA 76e6f23a9d00dfd1d16a4152f63eedfab88dfd11b3018bd861d2648670bcd732,
contém trechos literais, alternativas e limites por ID. Uma ambiguidade de
vínculo causal da fonte admite a leitura do alvo; não foi tratada como
falso positivo por exigir interpretação única que o original não determina.

Essas são separação de contexto/autor e sequência procedimental observada;
não provam cegamento cognitivo, família de modelo diferente, identidade humana
ou sandbox de agentes da interface. Não foi usada API externa nova nem conteúdo
do livro. D usa o motor híbrido existente e inalterado, após o selo P.

## Inconsistências de plano detectadas e esclarecidas

O autor corretamente apontou que os hashes dos seus arquivos de seis blocos
não coincidiam com os hashes do plano, que correspondiam ao pacote completo de
oito. O host verificou a projeção exata: objetos e bytes dos seis arquivos
atribuídos são a seleção correspondente do pacote congelado. O plano original
não explicitava os SHA dos arquivos de subconjunto; essa omissão é uma limitação
procedimental preservada, não uma alteração de fonte ignorada para passar.

O texto do plano também dizia outros 952 alvos, confundindo os oito blocos de
revisão com seis mudanças no benchmark. A contagem correta é **960−6=954**;
os dois controles sintéticos são externos ao benchmark. A verificação efetiva
compara todas as linhas e exige seis IDs mudados, nenhum outro alvo modificado.

[Projeção conferida](../rag/traducao/work/wmt24pp-postedit-20261014/coordenador/assignment-projection-check.json)
e [esclarecimentos posteriores](../rag/traducao/work/wmt24pp-postedit-20261014/coordenador/plan-clarifications.json).
O plano original e o alerta do autor foram mantidos. Esses recibos posteriores
não são apresentados como pré-registro original dos arquivos filhos. Para novas
rodadas, vincular cada caminho, hash, cardinalidade e papel, incluindo a regra
de projeção e a distinção entre controles externos e segmentos públicos.

## Revisão humana e próximo avanço

Foi gerado [novo pacote MQM para este candidato](../rag/traducao/work/wmt24pp-postedit-20261014/auditor/MQM-review-pending/review.html),
com 960 amostras/170 documentos/1132 assets. Todos os campos de erro humano
permanecem null/PENDING; a revisão LLM favorável não foi convertida em MQM humano
zero. O pacote anterior continua vinculado ao candidato anterior, sem sobrescrita.

Não houve mudança de código dos motores, decoder ou isolamento. A validação
funcional usa os dados novos: cobertura/delta, D atual e negativo, evidências
P literais e pontuação vinculada; as suítes históricas 473/88 não são contadas
como novamente executadas nesta rodada. Após selar P, o auditor realizou
[27 verificações técnicas independentes](../rag/traducao/work/wmt24pp-postedit-20261014/auditor/technical-final-review.md),
todas satisfeitas: recalculou D, reproduziu o negativo, conferiu a integração,
os 1132 assets e reexecutou a pontuação com resultado idêntico. As duas
limitações do plano acima permanecem registradas. O
[ledger desta entrega](wmt24pp-postedit-20261014.json) registra preservação,
evidências, verificações e hashes finais.

Próximo: avaliação da cadeia LLM com identidade/versão fixada em dados novos,
MQM bilíngue competente e holdout de domínio. A coleção pública de 170 documentos
continua abaixo do mínimo local de 302 clusters por endpoint mesmo no cenário
hipotético sem falhas. T3 do livro, referência/OCR e AUD-SAMPLE02-001 continuam
pendentes; nenhuma aprovação ao livro, produção ou corpus decorre deste lote.
