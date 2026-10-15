# Benchmark e avaliador permanente de tradução LLM

Implementação e auditoria: 2026-10-14, America/Cuiaba. Pesquisa primária:
2026-10-13. Autorização: buscar benchmark e tornar a ferramenta independente,
adversarial e permanente. [Fontes consultadas e hashes](BENCHMARK-MATURIDADE-FONTES-2026-10-13.json).

## Base externa adotada

**WMT24++ `google/wmt24pp`, configuração `en-pt_BR`**, é a base pública principal.
A [card pinada](https://huggingface.co/datasets/google/wmt24pp/raw/fd7405c06494bc66a57b25f55d217a72f96e60dc/README.md)
confirma variante brasileira distinta de `en-pt_PT`, referências humanas e
pós-edição, `document_id`/`segment_id` e Apache-2.0. Usar `target` como referência;
registrar exclusão de `is_bad_source=true` e examinar canary separadamente.
O [estudo](https://arxiv.org/abs/2502.12404) não fornece MQM humano para cada
candidato futuro. Na auditoria inicial, dados ainda não tinham sido baixados/pontuados. O
[diagnóstico posterior](WMT24PP-DIAGNOSTICO-2026-10-14.md) executou o Marian bruto
no conjunto público; não avaliou a cadeia LLM completa nem produziu MQM humano.

| Complemento | Aplicação | Limite |
|---|---|---|
| [MQM contextual](https://aclanthology.org/2021.tacl-1.87/) | Revisão bilíngue profissional com documento completo, categoria e gravidade | Gold e revisão competente precisam ser produzidos para o candidato |
| [WMT25 avaliação](https://www2.statmt.org/wmt25/mteval-subtask.html), [WMT26](https://www2.statmt.org/wmt26/mteval-task.html) | Calibrar scores, spans e detecção de erro com julgamento humano contextual | WMT26 usa cESA; referências podem ser sintéticas. Páginas consultadas não oferecem gold oficial pt-BR nem escala de maturidade |
| [FLORES+](https://huggingface.co/datasets/openlanguagedata/flores_plus) e [NTREX](https://github.com/MicrosoftTranslator/NTREX) | Regressão externa: FLORES+4.6 identifica por_Latn como brasileiro; NTREX distingue por-BR | Dados públicos podem ter exposição; FLORES+ é sentença-alinhado e gated; CC-BY-SA específico |
| [ACES/Span-ACES](https://github.com/EdinburghNLP/ACES) | Erros contrastivos e competência do juiz | en-pt sem variante confirmada; good não significa isento de todos os erros; mesmos exemplos nos dois conjuntos, CC-BY-NC-SA |
| [COMET](https://github.com/Unbabel/COMET), [MetricX](https://github.com/google-research/metricx) | Baselines neurais de ranking e detecção | Scores preditos não são percentuais de fidelidade; pesos têm licença própria; não instalados |
| [GEMBA V2](https://aclanthology.org/2025.wmt-1.67/) e [MetricX25/GemSpanEval](https://aclanthology.org/2025.wmt-1.70/) | Juízes e spans contextualizados como referências de pesquisa | APIs/pesos/runtime/desempenho local não autorizados ou demonstrados; repetição não cria revisores independentes |

Combinar benchmark público, holdout técnico novo en→pt-BR e controles
adversariais válidos/defeituosos. Não treinar/tunar e testar nos mesmos documentos.
Publicação de um benchmark não prova ausência de contaminação em um modelo.

## Ferramenta independente implementada

[translation_maturity.py](../scripts/translation_maturity.py) usa somente stdlib,
sem importar ou executar código do projeto candidato e sem chamar modelos.
Executar uma cópia confiável fora do checkout candidato, com `python3 -I`,
SHA esperado de ferramenta/contrato vindo do responsável confiável e saída nova.
Readonly reduz alteração acidental; o host e a origem dos hashes permanecem
confiáveis. Não há autenticação criptográfica de quem aprovou o gold.

O contrato é um recibo do conjunto de evidências. `frozen_basis` registra o
perfil/código/corpus e as amostras/referências de qualidade pré-registradas;
o recibo final acrescenta hashes das decisões e anotações posteriores. Hash e
flag não demonstram cronologia: a skill exige guardar a sequência real antes
do candidato/juiz, sem apresentar um arquivo retrospectivo como pré-registro.

O avaliador exige schema fechado, IDs/cobertura/hash atuais, booleanos estritos,
artefatos regulares e orçamento. Travessia/symlinks/FIFO, replay, JSON duplicado,
NaN/Inf e mudanças de bytes são recusados. Vínculo do documento original por SHA
impede multiplicar um documento renomeando IDs; famílias de geração compartilhadas
também são agrupadas. Fontes/documentos/famílias não cruzam calibração e qualidade.
Anotações de qualidade devem cobrir exatamente o plano e corresponder aos bytes
UTF-8 reais do candidato. O mesmo vínculo textual vale para calibração.

Perfil textual conservador: extensão `.pdf` ou assinatura `%PDF-` nos primeiros
1024 bytes impede qualificação em ambos os painéis. Isso inclui entradas ambíguas
que precisam de outro perfil; não é parser PDF ou julgamento de tradução errada.
Maturidade de OCR/renderização exige evidência visual independente e os gates de
produção existentes. O avaliador não converte PDF em texto para fingir essa prova.

## Critérios locais, separados por objeto

O perfil `sot-translation-maturity-v1` é **local e inspirado em WMT/MQM**.
Nenhuma fonte externa estabelece essa escala de maturidade ou seus limiares.
[Configuração legível por máquina](../rag/traducao/benchmarks/translation-maturity/protocol.json).

- **Juiz:** sensibilidade para erros materiais e especificidade em controles,
  por nove estratos e no conjunto. Incerteza conta como falha, sem omitir casos.
- **Tradutor:** MQM humano no conjunto público e holdout de domínio; zero críticos
  ou maiores observados. Erro menor é reportado; sua aceitação na produção
  continua exigindo a decisão prevista no harness. A expressão `error_free_clusters`
  na saída significa livre de erros **materiais**, não de todos os erros.
- **Estatística:** limites unilaterais Clopper-Pearson, Bonferroni em22 endpoints,
  confiança familiar95%, limite inferior≥98%. Agrupar componentes ligados pelo
  documento original ou família, com o pior resultado dentro do cluster.
  Com zero falhas são necessários302 clusters por endpoint; isso não demonstra
  que os clusters reais são independentes ou representativos. Linhas/páginas,
  chamadas repetidas e variantes do mesmo template não são novas amostras.
- **Diagnósticos:** contagens, FP/FN/incerteza, MQM com pesos major5/minor1 por
  mil palavras fonte (split Unicode), denominadores e limites. Não é reprodução
  exata do score WMT. COMET/MetricX/GEMBA permanecem candidatos opcionais.

Não existe média que compense crítico, falta de gold, ausência de amostras ou
baixa cobertura. O resultado não é uma porcentagem global de maturidade:

| Resultado | Significado | Exit |
|---|---|---:|
| QUALIFIED_WITHIN_DECLARED_SCOPE | Critérios satisfeitos nas evidências e pressupostos declarados | 0 |
| NOT_QUALIFIED | Evidência insuficiente ou requisito não atendido; consultar reasons | 3 |
| REJECTED | Entrada inválida/adulterada ou falha de leitura/contrato | 2 |

Qualificação nunca autentica pessoa/competência, prova significado ou concede
aprovação de tradução/produção/corpus. Essas flags permanecem false.

## Uso permanente e auditoria atual

Consultar a [skill do host](../.agents/skills/translation-maturity/SKILL.md),
[Spec/Plan/Tasks](../rag/traducao/specs/MATURITY-EVALUATOR.spec.md) e
[auditoria atual](AUDITORIA-MATURIDADE-2026-10-14.md).
`make maturity-check` testa o avaliador; `make check` inclui essas regressões no
pytest global. `make maturity-assess` executa uma avaliação com hashes/arquivos
informados. Nenhum desses comandos inicia um juiz LLM automaticamente.

Reavaliar após mudança de modelo/prompt/skill/scorer/gate, correção de erro
material ou nova rodada de referência. Não reaproveitar qualificação antiga
com outro hash. Preservar achados e tentativas, inclusive recusas legítimas.
A ferramenta fica disponível no projeto e seu procedimento é permanente;
não é daemon ou serviço autônomo que inventa gold, agenda revisões ou aprova releases.
