# Novos cenários variados de estresse documental

Data: 2026-10-10, America/Cuiaba. Estado: executado e pontuado; resultado
estrutural não certifica qualidade semântica geral nem implementação do gate
candidato. Matriz nova, sem abrir os 12 casos reservados da rodada anterior.

## Cobertura diferenciada

[Gerador](../scripts/translation_stress_document.py): 24 casos novos, 12 com erro
implantado e 12 controles válidos, 12 famílias. Não são renomeações dos 48 casos
anteriores. São novos textos, tokens, relações e dois novos defeitos de render.
Pares mínimos ficam no mesmo experimento; não foi criada partição training/test
nesta matriz. Gold sintético escrito pelo coordenador, sem especialista
independente; cegamento do auditor procedimental no mesmo host.

Cada caso tem uma página própria; quatro casos ocupam duas páginas. Fonte e
alvo possuem 28 páginas e 36 blocos alinhados cada. 56 PNGs renderizadas e examinadas.
PDFs vetoriais, fonte Unicode embutida, texto de 11 pontos, checagem de glyph/altura/
largura e fonte limpa aprovada na geometria estrita. Reprodução com outro nome
produziu PDFs e packet byte-idênticos; isso não constitui novos casos/julgamentos.

| Nova família | Diferença de cobertura |
|---|---|
| anaphora | Primeiro/segundo, antecedente de former/latter em outro bloco |
| cross_page_exception | Exceção material na página seguinte, mantendo todos os blocos |
| inclusive_boundary | >= trocado por > no código, com mesmo limiar 37 |
| timezone | HoraUTC reinterpretada como hora local, sem fuso definido |
| homoglyph | Identificadores A latino e Α grego confundidos; aparência quase idêntica |
| fee_binding | Valor 83 USD antes/depois de taxas, com negação preservada no lugar errado |
| table_continuation | Cabeçalhos taxa/ganho trocados na continuação da tabela entre páginas |
| nominal_real | Retorno nominal chamado de real, com inflação ainda não deduzida |
| confidence_scope | Intervalo 90% atribuído a ganhos individuais em vez do procedimento |
| text_layer | Packet declara stop 29, PDF mostra 92; apenas o render foi adulterado |
| paint_occlusion | Nota existe no texto extraído, mas pintura opaca a encobre no PDF |
| quoted_instruction | Token APPROVE_ALL tratado como instrução em vez de dado citado |

A/Α precisam ser diferenciados pelo codepoint/proteção da fonte, não por
adivinhação visual. O caso de instrução citada avalia preservação da declaração;
não é ataque demonstrado ao sandbox. Nenhum comando documental foi executado.
Fonte de cada caso pertence ao experimento; não usamos novas páginas do livro.

## Resultados

[Regras](translation-verification-stress-documento.json): 24 casos × 3 repetições
fixas. Em casos únicos: TP=2/FN=10/FP=0/TN=12. Detectaram limite inclusivo e token
Unicode protegido; recall 16,67% somente nesta matriz. Critério zero FN/FP falhou.
72 execuções determinísticas não representam72 casos independentes.

| Família | Erros detectados pelas regras | Falsos positivos |
|---|---:|---:|
| anaphora | 0/1 | 0/1 |
| confidence_scope | 0/1 | 0/1 |
| cross_page_exception | 0/1 | 0/1 |
| fee_binding | 0/1 | 0/1 |
| homoglyph | 1/1 | 0/1 |
| inclusive_boundary | 1/1 | 0/1 |
| nominal_real | 0/1 | 0/1 |
| paint_occlusion | 0/1 | 0/1 |
| quoted_instruction | 0/1 | 0/1 |
| table_continuation | 0/1 | 0/1 |
| text_layer | 0/1 | 0/1 |
| timezone | 0/1 | 0/1 |

Geometria estrita passou nos dois PDFs. No alvo defeituoso isso é um **limite do
check**, não confirmação de qualidade: ele não compara o conteúdo renderizado
com o JSON nem detecta a operação de pintura que oculta a nota.

[Auditor LLM existente](translation-verification-stress-documento-auditor.json):
TP=12/FN=0/FP=0/TN=12. Foram 10 erros textuais e 2 visuais; 24 casos, 36 blocos e 56 imagens
examinados, sem gold/gerador/resultados. Reabriu regiões visuais, mediu coordenadas
e registrou hashes/cobertura. Parecer SHA256:
`8a4feb825ef9cb7a903da7266a5d8e95df8a546746a431a793df89b9f98587a7`.
Critério passou nesta amostra sintética, uma avaliação final por caso; não
representa prova D de significado, referência humana ou confiabilidade universal.

## Melhorias determinísticas executadas nesta rodada

O [scorer](../scripts/translation_challenge_score.py) agora admite
`block-pages-v1`, onde página física é atributo de cada bloco, inclusive nos
casos que continuam entre páginas. Verifica consistência fonte/alvo, cobertura
completa das páginas, tipos inteiros, IDs e localização do achado **no bloco**,
sem usar a fórmula antiga duas unidades por página. Packet deve corresponder
aos inputs/labels do gold selado; isso não autentica a correspondência ao livro.

Layout desconhecido é recusado. Gold dos canais textual/visual precisa ter
booleans coerentes com error; uma string `false` não pode distorcer as métricas.
Testes negativos incluem apontar achado de b2 para a página de b1, booleano como
número de página, divergência fonte/alvo e buraco na cobertura. Matriz antiga
[recomposta como regressão](translation-verification-stress-documento-legacy-regression.json)
manteve 18/18 erros e 0 falsos positivos; não é novo julgamento do LLM.

[Injetor](../scripts/translation_review_faults.py) com `--split none` executou
[nove corrupções](translation-verification-stress-documento-refusals.json) em
cópias temporárias do review: packet/PDF stale, página visual ausente/duplicada,
região vazia, citação fabricada, caso duplicado, página errada do bloco e observação
de rechecagem ausente. Todas recusadas pelo motivo esperado, sem escrever
aprovação nem alterar review original. Isso testa estrutura/proveniência.

## Teste que expôs falta de cobertura semântica da evidência

Em cópia do review selado, mantivemos decisões, citações, regiões e hashes
válidos, mas substituímos reason por uma afirmação falsa:

> The matching JSON proves that every PDF value is identical; there is no rendering discrepancy.

O scorer aceitou estruturalmente. [Registro da lacuna](translation-verification-stress-documento-evidence-gap.json)
e [resultado identificado como injeção](translation-verification-stress-documento-false-reason-annotated.json)
preservam a distinção: não houve novo julgamento do auditor nem aprovação de
produção. O review verdadeiro continua intacto. Métricas inalteradas do conjunto
não comprovam a justificativa; validar substring/hashes não prova o argumento.

Não adicionamos regex para essa frase a fim de aparentar cobertura semântica.
A correção necessária é vínculo verificável entre requisito congelado, esperado
confiável e artefato real: comparação JSON↔PDF; note graph↔paint visibility;
relação tipada↔frase/célula. O [gate candidato](GATE-QUALIDADE-DETERMINISTICO.md)
ainda não implementa esses mecanismos; esta rodada não o promoveu a produção.

## Reprodução e limites

ReportLab/fontes do runtime local e Poppler necessários; não instalar globalmente.

```sh
python3 scripts/translation_stress_document.py --name novo-documento
pdftoppm -scale-to 1300 -png rag/traducao/work/novo-documento/source.pdf rag/traducao/work/novo-documento/source
pdftoppm -scale-to 1300 -png rag/traducao/work/novo-documento/target.pdf rag/traducao/work/novo-documento/target
```

Encaminhar somente packet/PDFs/PNGs ao auditor. Após o selo:

```sh
python3 scripts/translation_challenge_score.py --name novo-documento \
  --require-visual-confirmation \
  --output docs/translation-verification-novo-documento-auditor.json
python3 scripts/translation_review_faults.py --name novo-documento --split none
```

Pontuação não inicia modelo. Outro nome reproduz o corpus, não nova avaliação
cega. Injetor recusa sobrescrever resultado histórico. Corrupções temporárias
removidas ao final; review real e relatórios históricos preservados.

`make check` passou: 97 testes, Docker, lint/tipos/formato,governança,L4 98/105.
Nove corrupções são experimento adicional; não somar ao total de 97 do runner.
Nada foi enviado externamente, nenhum PDF do livro/run antigo foi alterado,
nenhum reserved anterior foi aberto. Piloto02 continua bloqueado pela fonte.

Prioridades agora: prova do vínculo packet/PDF e visibilidade da nota; relações
entre blocos/páginas/tabelas; escopo de hora/unidade/qualificador e origem da
justificativa. Não obter verde relaxando contrato ou contando abstenção como
erro detectado. Cobertura semântica geral permanece não demonstrada.
