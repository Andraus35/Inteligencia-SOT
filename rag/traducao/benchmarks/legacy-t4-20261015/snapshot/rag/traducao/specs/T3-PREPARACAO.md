# Preparação documental T3 — Evidence-Based Technical Analysis

Data: 2026-10-16 (America/Cuiaba). Estado: **iniciada; fonte e OCR ainda não revisados integralmente**.
Destino escolhido pelo usuário: **pt-BR**. Inglês observado nas páginas inspecionadas.
Decisão operacional local `T3-LANG-20261016-001`, com pergunta/resposta registradas.

## Entrada observada

Foram localizados quatro PDFs em anexos e em `input/`; os pares têm hashes iguais.
Somam 344 páginas. PyMuPDF encontrou zero caracteres de texto nativo em todas
as páginas e pelo menos uma imagem em cada uma. Poppler abriu os quatro arquivos,
sem criptografia ou JavaScript declarado; isso não certifica toda a semântica do PDF.

| Parte | Páginas PDF | SHA-256 |
|---|---:|---|
| 1 | 100 | `c6eb7ad3331672d2d1dc571bad50accde1152cf4ea873a29ef0c0382cbf6433c` |
| 3 | 100 | `5d7c7945bda9873ed79f1e57ef23373e301b230fdd58dfc4b0c70322c8599b65` |
| 5 | 100 | `cfe0f339143c8184065e7931ee62d437adc0e3ae769a56235091eda328d663ea` |
| 6 | 44 | `1b0affba5e7d6ccb127093e92f421c685f7097e1f6778f49cfc837c18ff39e7f` |

As partes 2 e 4 não foram localizadas. Âncoras visuais: parte 1 termina na página
impressa 84; parte 3 começa em 185 e termina em 284; parte 5 começa em 385 e
termina em 484; parte 6 vai de 485 a 528. Não inferir cobertura das lacunas nem
preencher rótulos intermediários sem inspeção. Os originais não foram alterados.

## OCR e proposta de piloto

Amostra local de 22 páginas com Tesseract 5.5.0, eng, PSM3, imagens embutidas em
resolução original e DPI declarado 300. Houve 5.789 palavras reconhecidas, 143 com
confiança menor que 70; confiança não é acurácia nem aceite. Renderização e mapa
de páginas usaram PyMuPDF 1.26.6; pdftotext 25.03.0 confirmou a falta de texto
nativo nas amostras iniciais. Hash do modelo eng e palavras/coordenadas foram
registrados localmente, sem publicar texto ou imagens.

A inspeção local identificou omissão e ordem incorreta junto a uma capitular.
PSM6 continuou com erros. Uma transcrição visual candidata recupera o primeiro
parágrafo e seu marcador de nota; **OCR-001 aguarda revisão independente**.
O OCR bruto foi preservado. Fonte OCR e correção proposta não são transcrição
aceita; revisar contra a imagem antes de congelar blocos.

Foram acrescentadas seis páginas ao OCR: parte 1/PDF 19, parte 3/PDF 6 e 11,
parte 5/PDF 12 e 17, parte 6/PDF 43. São **28 páginas com OCR amostral**, sem
substituir o manifesto inicial. Três erros numéricos no índice receberam patches
candidatos com antes/depois e hashes; OCR-005 aguarda confirmação independente.

O recorte candidato foi refinado por limites visuais: introdução da parte 1/PDF 17;
estatísticas de tendência central/variabilidade na parte 3/PDF 7–9, encerrando
na legenda da figura antes da seção seguinte; operadores de canal/média móvel
na parte 5/PDF 13–17, antes do operador seguinte; índice na parte 6/PDF 43–44.
As páginas adjacentes permanecem contexto. A nota 1 da introdução foi localizada
na parte 5/PDF 93, página impressa 477, e transcrita como candidata com vínculo
entre partes. Um caderno local reúne as 11 páginas candidatas e essa página de
notas, **12 páginas de referência**, sem alterar os PDFs originais.

Há nove registros de inspeção visual de fórmulas, condições, sinais, índices e
colunas. O denominador original da fórmula estatística foi preservado. A fonte
apresenta expressões de defasagem com agrupamentos potencialmente distintos e
notação de média ponderada que exige revisão competente: SRC-006 aberto. Nenhuma
fórmula foi corrigida por convenção. Esses recortes não constituem inventário
integral revisado nem autorizam exclusões/divisões/fusões em plano congelado.

## Planos e decisões pendentes

Há quatro runs em CREATED, com hashes de fonte/governança/contratos atuais e
rascunhos em coordenador/plan.json. Nenhum freeze ou job de tradução foi lançado.

| Parte | Run | Estado |
|---|---|---|
| 1 | `ebta-p01-c6eb7ad3-ptbr-20261016` | CREATED; plano rascunho |
| 3 | `ebta-p03-5d7c7945-ptbr-20261016` | CREATED; plano rascunho |
| 5 | `ebta-p05-cfe0f339-ptbr-20261016` | CREATED; plano rascunho |
| 6 | `ebta-p06-1b0affba-ptbr-20261016` | CREATED; plano rascunho |

Glossário `EBTA-GLOSS-PTBR-001` v0.1.0: **20 termos e cinco identificadores
aprovados pelo usuário**, decisão local `T3-GLOSS-20261016-001`. Evidência:
resposta “avançar” à pergunta explícita “Aprova o glossário v0.1.0 ou deseja
ajustar algum termo?”. A decisão vincula o SHA-256 da proposta apresentada.
Proposta e pedido originais foram preservados; aprovação está em artefatos novos.
Os quatro planos rascunho registram a decisão, sem freeze. A escolha do idioma
é decisão separada; nenhuma dessas decisões aceita tradução ou corpus.

Pendências: revisão independente das correções do OCR e inventário estável
completo de blocos; tratamento de SRC-006 e IDs finais do piloto; modelo/motor/runtime e
prompt; referência/revisor competente; orçamento e critérios operacionais do
piloto. As quatro runs são drafts; tools registra pré-análise no host, sem declarar
essas ferramentas instaladas/validadas na imagem de tradução.

## Evidências locais e verificação

`work/t3-20261016/`: intake-inventory.json (primeira captura),
intake-confirmed-language.json, language-decision.json, ocr-sample-manifest.json,
preparation-findings.json, pilot-candidate.json, glossary-proposed.json,
glossary-review.md, glossary-review-request.json e runs-created.json. Continuação:
glossary-approval-decision.json, glossary-approved-v0.1.0.json,
ocr-supplemental-manifest.json, source-correction-ledger.json,
source-critical-elements.json, preparation-findings-v2.json,
introduction-note-context.json e pilot-boundaries-v3.json. Este último vincula
o caderno de fonte por hash e mapeia cada página para parte/PDF original.
Os PDFs, OCR, imagens, glossário derivado e runs continuam em áreas ignoradas
pelo Git. Este documento contém somente metadados e estado técnico.

Verificação desta preparação: abertura PDF, hashes anexos/input iguais, inventário
de páginas/imagens/texto, OCR amostral e inspeção visual de páginas selecionadas.
Não reexecutar ou reutilizar os resultados T4 como prova de OCR, tradução ou corpus.
A página aparentemente em branco da amostra não foi excluída automaticamente.

Verificação da continuação: `continuation-verification.json` PASS; hashes dos
quatro originais e contratos/governança das quatro runs válidos; 20 termos e
cinco identificadores idênticos à proposta aprovada; hashes de 28 textos OCR,
quatro correções candidatas e nove referências visuais conferidos. As 12 páginas
do caderno de referência produziram rasters idênticos aos respectivos originais
na escala comparada. Selfcheck PASS e `git diff --check` sem erros. Áreas de dados
continuam ignoradas pelo Git; sem freeze, jobs de tradução, commit ou push nesta
continuação. Essas checagens não substituem a revisão independente pendente.
