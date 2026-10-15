# Markdown e controles de julgamento — 15/10/2026

Foi implementado um exportador local de **rascunho pt-BR**, com skill própria,
alinhamento, imagens e verificação determinística. A proteção de sinais foi
corrigida também no harness e no revisor híbrido usados pelo gate de produção.
Não houve nova tradução do livro, aprovação de piloto ou liberação ao corpus.

## O que foi executado

- [Skill local](../../.agents/skills/pdf-markdown-local/SKILL.md) e
  [Spec](MARKDOWN-SPEC.md), [Plan](MARKDOWN-PLAN.md), [Tasks](MARKDOWN-TASKS.md).
- [Exportador](../../scripts/translation_markdown.py): 137 IDs, 132 textos,
  cinco figuras e 11 páginas PNG originais, sem recortes estimados. A saída
  verificada é `rag/traducao/work/markdown-pilot-20261015-v3/parte-1.pt-BR.md`,
  acompanhada de `alignment.json`, `manifest.json` e `assets/` no mesmo diretório.
- Pandoc 3.1.11.1 fez o parse real: cada alvo conserva seu texto, normalizando
  somente espaços de apresentação. A reconstrução compara todos os bytes com a
  referência identificada externamente, incluindo notas, relações e assets.
- **262 testes dedicados passaram**: controles válidos e mutações, incluindo PDF
  WinAnsi real com `–10`, PNG truncado/CRC/paleta/chunk inválido, injeção de markup,
  inventário, extensão de nota, fonte, sinais e parecer favorável falso.
- Revisão independente do código: 261 testes na versão que antecedeu apenas um
  teste adicional de retirada integral de extensão; 18 replays independentes
  adicionais. Os três hashes revistos coincidem com os arquivos finais.
- **836 testes passaram com Docker em613,18 s**, sem falhas ou pulados. Lint,
  mypy, formato, governança e L4 passaram; L4 permanece98/105. Detalhes e hashes
  no [ledger técnico](markdown-judgment-validation-20261015.json). Os262 testes
  dedicados estão incluídos nos836; L4 não é avaliação linguística.
- Eval A no perfil determinístico existente full/A: zero BROKEN; não houve
  nova rodada B/C. A verifica referências, sem executar tradução.

## Falhas de julgamento e respectivos controles

| ID / risco | Gate objetivo e ponto de aplicação | Ensaio rastreável / limite |
|---|---|---|
| JUDG-01: “está fiel” apesar de sinal perdido | Harness e híbrido recalculam os literais, incluindo U+2013, `±`, `∓`, sinais compostos, super/subsinais e notação contábil/postfixa coberta | `test_sign_change_is_blocked_despite_false_favorable_judgment`, `test_additional_numeric_notation_cannot_disappear_under_favorable_opinion`, `test_real_production_gate_recomputes_en_dash_even_with_favorable_review` |
| JUDG-02: declarar tokens imaginários como protegidos | Fonte deve conter cada token; lista tem tipo, unicidade e orçamento validados | `test_llm_invented_or_malformed_protected_inventory_refused`; pin de fonte depende do coordenador |
| JUDG-03: retirar uma extensão inteira do escopo | `--source-scope-sha256` independente fixa o conjunto ordenado de dependências; não vem da resposta LLM | `test_entire_note_extension_cannot_be_dropped_with_new_candidate_hash` |
| JUDG-04: reescrever a fonte ou mover nota/figura para justificar o alvo | Exportador compara IDs/ordem/texto fonte/páginas/bbox/relações com os inventários prévios | `test_fresh_candidate_hash_cannot_hide_changes_to_earlier_source_inventory`; inventários continuam rascunhos |
| JUDG-05: interpretar `success` do parser como OCR completo | Não substituir fonte congelada; omissão/substituição exige novo vínculo e revisão | Duas falhas observadas no Docling foram reproduzidas e bloqueadas antes de criar output |
| JUDG-06: números corretos na célula errada | Gate compara células e forma da tabela individualmente | `test_numbers_are_bound_to_table_cells_not_just_whole_table_counts`; o exportador Markdown v1 recusa tabelas estruturadas |
| JUDG-07: conteúdo virar comando/HTML/Markdown ativo | Escape determinístico e AST textual real, sem filtros nem consulta de URLs | `test_markup_is_literal_and_unicode_signs_survive_real_ast`; não é sandbox do host |
| JUDG-08: aprovar output adulterado junto ao manifesto | Reconstrução a partir do hash externo, escopo separado e inventário completo de arquivos | `test_sign_mutations_refused_even_if_attacker_updates_manifest_hash`, testes de omissão/symlink |
| JUDG-09: inventar evidência, revisão humana ou hash atual | Validadores existentes recusam citação sem suporte, hash obsoleto, `human_review=true` e `semantic_proof=true` no parecer LLM | `test_envelope_corruptions_fail_closed`, `test_probabilistic_report_adversarial_faults_block`; campos não autenticam pessoas |
| JUDG-10: modalidade, condição, negação ou associação errada em prosa | Revisão contextual continua obrigatória; D não afirma equivalência semântica | `test_free_prose_association_remains_explicitly_unproven`; referência/revisão competentes continuam pendentes |

O travessão usado como pontuação antes de um número pode gerar recusa lexical
conservadora. O teste registra esse **falso positivo conhecido**, sem classificar
automaticamente a tradução como errada ou trocar o glifo para fazer passar.
As gramáticas cobertas não representam toda notação matemática/financeira.
Formas não cobertas precisam de proteção literal explícita/revisão. Contar
tokens não prova sua associação semântica, condições ou fidelidade integral.

No adaptador de desenvolvimento do livro, os132 textos passaram no D corrigido;
**14 retiradas controladas de U+2013 foram bloqueadas**, sem o suplemento de
`protected_tokens` usado no diagnóstico anterior. O ensaio com PDF WinAnsi
comprovou a recusa no gate real e o controle válido aceito, sem alterar runs antigas.

## Ensaio probabilístico separado

Um auditor interno em contexto novo examinou **20 casos textuais sintéticos
próprios**, sem autor/gabarito/resultado D. O relatório foi selado antes da
comparação; depois conferimos hash, ordem, 20 IDs e citações literais contra o
packet. Resultado em relação ao gabarito controlado: **TP11/TN9/FP0/FN0**.
Sozinho, D bloqueou três defeitos; os outros oito exigiram julgamento semântico
nessa amostra. O combinado bloqueou os11, sem transformar isso em prova geral.

Não é gold MQM humano nem estimativa da margem de erro do livro. Não há holdout
qualificado ou calibração de confiança; versão específica do LLM permanece
`null`. Contextos separados não provam famílias diferentes de modelo. Os
pareceres deliberadamente falsos dos testes de gate são simulações, separados
desse ensaio com LLM efetivamente executado.

## Docling: ensaio local, ainda sem seleção

Venv isolado do Marian: `rag/traducao/work/docling-local-20261015/.venv`.
Pacotes: Docling-slim 2.139.0, core 2.101.1, modelos 4.0.3, torch 2.8.0+cpu,
torchvision 0.23.0+cpu, transformers 5.20.0, Tesseract CLI `eng`, duas threads.
[Lock com hashes](docling-probe/requirements.lock),
[entradas](docling-probe/requirements.in), [revisões dos pesos](docling-probe/models.json).
Não confundir o commit consultado na pesquisa com a origem exata do wheel PyPI.

Quatro páginas expostas de desenvolvimento: parte1 PDF31/33/36 e parte5 PDF95.
Todas concluíram conversão; os tempos observados somaram **14,629 s**, sem
incluir instalação/downloads. Pico RSS do processo: 1.299.092 KiB; medição única,
sem comparação de desempenho. Tentativas iniciais falharam por `cv2` e `rtree`
ausentes nos extras escolhidos; o lock final inclui OpenCV headless e convert-core.

Falhas observadas na PDF31: capítulo ausente do texto reconhecido, título retido
como filho de uma imagem no JSON mas omitido pelo exportador Markdown padrão,
e capitular inicial ausente do primeiro parágrafo. O raster original foi
inspecionado. Nenhuma dessas falhas foi “corrigida” por completar conteúdo com LLM.
O ensaio não valida OCR integral, layout, fórmulas, tabelas ou tradução.

Os pesos foram baixados antes da leitura dos PDFs, com revisões resolvidas e
arquivos locais hashados. Durante a conversão: `enable_remote_services=False`,
offline HF/transformers e bloqueio de sockets Python; **zero tentativas observadas**.
Isso não é isolamento de rede por kernel nem substitui o launcher de produção.
Licenças declaradas dos pesos: layout Apache-2.0; TableFormer CDLA-Permissive-2.0.
Componentes têm condições próprias; binários/pesos não são publicados no Git.

## Uso e continuidade

Na raiz, para verificar a saída privada existente:

```sh
python3 scripts/translation_markdown.py verify \
  --reference rag/traducao/work/book-block-validation-20261014/tradutor/bilingual-reference-revision1.json \
  --reference-sha256 7b143369fc6e27e7fa5f837dc490e77bec470d6675384d4b9a82a6f7d3bb4e74 \
  --source-scope-sha256 1d0074c592e7f5ef60777f88245f8b416d954cd33666a5baa443b6757c732fca \
  --output rag/traducao/work/markdown-pilot-20261015-v3
```

`export` exige diretório novo. Nunca sobrescrever histórico. O pin de escopo
atual foi reconstruído no host a partir das dependências já existentes e
verificadas; não prova que foi selado antes do autor histórico. Nas novas runs,
o coordenador deve fixá-lo antes de receber o candidato. O helper é preparação
do host; ainda falta a integração de entrega Markdown aos estados do launcher.

Uma suíte exploratória foi interrompida com527 passados e uma recusa de manifesto:
o helper foi alterado entre exportação e verificação durante o desenvolvimento.
O guard detectou a mudança de hash. Esse ensaio não conta como suíte concluída;
a rodada final usa código estabilizado e seu resultado está no ledger.

Próximo passo documental: revisar OCR/inventário e relações contra originais,
aprovar glossário/referência competentes, fixar cadeia disponível e criar nova
run formal. A cláusula sobre volatilidade já decidida permanece intacta.
Piloto02 histórico e seus limites de correção não foram alterados. Partes2/4
ainda não foram transferidas. Conteúdo do livro permanece privado no ambiente;
publicação técnica no Git e snapshot do ambiente são operações distintas.
