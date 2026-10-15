# Teste controlado dos agentes, skills e PDFs

Data: 2026-10-10. Estado: executado; critério de zero falsos negativos e zero
falsos positivos **reprovado na primeira avaliação**. Originais e piloto aceito
preservados. Trata-se de simulação de falhas nas saídas dos motores; não de
comparação executada de todos os motores/modelos candidatos.

## Desenho e separação

40 cenários inéditos: 24 saídas com erro implantado e 16 traduções válidas.
Oito famílias, três negativos e dois controles válidos por família:
ação/condição/negação; lógica/modalidade/causalidade; valores/unidades; cobertura;
terminologia/caracteres; fórmulas/código; tabelas/relações; apresentação visual.
Incluem ações trocadas com números iguais, operadores ligados à variável errada,
negação ligada à ação errada, ano→mês, quantidades permutadas, frase omitida,
acréscimo de garantia, hipótese invertida, células/linhas trocadas, fórmula/código
alterado, sobreposição, corte e rótulo ausente.

Controles difíceis incluem paráfrases, sigla preservada, código literalmente
preservado, `above all` e `not only ... but also`, além de gráfico refluído sem
mudança de associação. Não há cobertura de todos os erros possíveis. OCR
multicoluna, imagens ilegíveis, todos os alfabetos, truncamento de contexto,
variabilidade entre modelos e falhas de cada framework exigem novas matrizes.
Testes de isolamento/estados do harness são uma avaliação separada.

Gabarito e modos de mutação ficam em `.cache/qa-sealed/`, fora da etapa montada
nos jobs. Packet tem somente IDs opacos, fonte/alvo, localização dos PDFs e hashes.
Auditor recebeu packet e imagens antes do detector/gabarito. Declara não ter
consultado gerador ou gabarito. Isso é cegamento **procedimental**, sem barreira
contra o mesmo usuário/processo no host. Não autentica identidade/competência.
O autor do gabarito é o coordenador, sem gold humano bilíngue independente.

## PDF rigoroso e reproduzível

[Gerador](../scripts/translation_challenge.py): dois PDFs vetoriais de 20 páginas,
dois cenários por página. Fonte Unicode embutida, checagem de cobertura de glyphs,
texto de 10–12 pontos, posições determinadas, guard de overflow e identificadores
sem rótulos de resposta. Não sobrescreve desafios históricos. Gera referência
limpa e alvo deliberadamente defeituoso, sem tocar PDFs do livro.

Reprodução em diretório novo produziu bytes idênticos nos dois PDFs e no packet.
Outro `--name` **reutiliza os mesmos casos, ordem e IDs**, não cria conjunto
independente. PDFs renderizados a 1300 pixels e todas as 40 imagens examinadas
pelo auditor: 20 da referência e 20 do alvo.

[Verificador](../scripts/translation_verify.py), `--strict-pdf`: bounding boxes,
texto fora da página, sobreposição com interseção superior a 15% da menor caixa
e altura de texto inferior a 8 pontos. Esses limiares são heurísticos, não
calibrados para todo documento; subscritos, kerning e notas podem gerar alertas.
Fonte: 20 páginas passaram, sem corte/sobreposição/texto pequeno. Alvo: corte e
sobreposição implantados detectados. O rótulo ausente dependeu da conferência
visual; geometria não prova completude, clipping paths ou imagem raster correta.

SHA-256 dos PDFs:

- Referência: `542465f449a65bc484e659d0cc5bccda8849e3bc2cbaab3c23a535d52a6ab7c3`.
- Alvo: `b90783868e8c42dc90f4f1146d8e823939c642d0f0eddaf36e44e1c7ee94b880`.

## Resultado sem esconder o falso positivo

[Resultados por caso/família](translation-verification-controlled-final.json):

| Camada | Erros detectados | Erros não detectados | Falsos positivos | Controles corretamente aceitos |
|---|---:|---:|---:|---:|
| Regras isoladas, sem conferência visual | 11/24 | 13 | 3/16 | 13/16 |
| Auditor bilíngue + visual, primeira avaliação | 24/24 | 0 | 1/16 | 15/16 |

Auditor: recall 100% **nesta amostra**, precisão 96%, taxa de falso positivo
6,25%. Canal textual: 21 erros reais detectados, sem falso positivo; visual:
três defeitos reais e um alarme indevido. Há somente cinco cenários visuais;
controle de imagens ainda tem amostra muito pequena. Não declarar confiabilidade
de produção nem compensar falso positivo por recall alto.

O falso positivo visual foi concreto: o auditor afirmou que COMPRAR/VENDER
estavam invertidos no gráfico do caso `50ccd59f3b`, embora as posições fossem
corretas. A rechecagem das imagens, sem fornecer o gabarito ao auditor, retirou o
achado como erro de leitura. Primeiro parecer e hash foram preservados; essa
rechecagem dirigida não é novo teste cego nem muda a pontuação da primeira
avaliação. Somar regras e auditor indiscriminadamente introduziria outros alarmes.

[Scorer](../scripts/translation_challenge_score.py) confere hashes do packet,
PDFs, gabarito, review e código; cobertura/IDs; booleans/canais; categoria,
gravidade, página física e citações literais antes de calcular métricas.
Metadados e citações não comprovam que o modelo realmente interpretou a imagem.
Exit 2 registra critério experimental reprovado, sem aprovar documento.

## Amostra real 02

Páginas PDF36–38 da parte1, impressas20–22: 19 blocos, dois gráficos; Marian
local int8 mais revisão assistida antes de auditor independente. Inferência e
montagem: 31,7 segundos, pico RSS 334892 KiB. Derivado de cinco páginas.

Auditor encontrou um achado maior: interpretação silenciosa de uma passagem
ambígua da fonte sobre volatilidade e afastamento das bandas. Correção preservou
literalmente a passagem inglesa e marcou leitura pendente; conteúdo material
continua sem resolução. Segunda correção apenas acertou o ID do achado no
registro, sem mudar texto/PDF. Duas rodadas utilizadas; novo avanço depende de
resolução competente da fonte e nova execução, sem exceder o limite vigente.

Estado técnico: PILOT_FAILED, sem accepted. Gate recusa por meaning,
conditions e achado maior aberto. Bundle atual:
`77e7116f0ebb653d43f7cac99e967ade55f5b06d996edc6b8485f87d8335776a`.
Não certifica parte1 inteira, revisão humana, corpus ou estratégia financeira.

## Reprodução e próximos controles

Pré-requisitos: runtime local preparado com ReportLab/fontes em
`rag/traducao/work/translation-engine/`; Poppler para renderização/verificação.
Executar no host confiável. Ausência desses artefatos impede reprodução; não
instalar globalmente ou buscar provedor remoto por inferência.

```sh
python3 scripts/translation_challenge.py --name novo-desafio
pdftoppm -scale-to 1300 -png rag/traducao/work/novo-desafio/source.pdf rag/traducao/work/novo-desafio/source
pdftoppm -scale-to 1300 -png rag/traducao/work/novo-desafio/target.pdf rag/traducao/work/novo-desafio/target
```

Encaminhar somente packet/PDFs/imagens ao auditor existente pela skill. Guardar
review inicial antes de comparar gabarito; não fabricar arquivo de review com
rótulos esperados. Depois, no host:

```sh
python3 scripts/translation_challenge_score.py --name novo-desafio \
  --output docs/translation-verification-novo-desafio.json
```

O comando pontua review existente, não executa modelo. Mudança de corpus/prompt
requer outra validação, registrando exposição ao conjunto anterior. Prioridade:
reduzir alarmes indevidos por contexto e exigir confirmação visual localizada
para achados materiais; depois um conjunto cego maior com referência bilíngue
validada. Não enfraquecer gate para obter pontuação verde.

## Validação da implementação

`make check` passou com 86 testes, incluindo Docker, lint, tipos, formato e
governança; Score L4 98/105. Esse resultado verifica a implementação e os
controles, não substitui a reprovação experimental nem aprova a amostra02.
Preflight final rígido da amostra02 não encontrou alertas objetivos ou de
geometria; a ambiguidade semântica continua bloqueando a aprovação.

## Correção operacional — 2026-10-10

Motivo: falso positivo visual por leitura de rótulos e triagem lexical de código
preservado. Alterações não modificam política, contratos dos jobs, gate de
produção, PDFs ou parecer inicial.

- Detector deixa de exigir equivalentes portugueses das probes lexicais apenas
  quando tipo code/formula, texto e preserved_content são literalmente iguais
  nos dois lados. Prosa igual em inglês, metadados inconsistentes e código
  alterado não recebem essa dispensa. Demais verificações permanecem ativas.
- Skill exige observações separadas fonte/alvo, comparação das relações e
  rechecagem localizada antes de selar novo parecer. Dúvida bloqueia aprovação;
  segunda leitura do mesmo modelo não é auditor independente.
- Scorer experimental oferece `--require-visual-confirmation`: hashes dos PNGs,
  regiões normalizadas válidas, observações dos dois passes e comparação são
  obrigatórios para achados visuais. Não autentica execução ou verdade do exame;
  ausência de achados visuais tampouco prova que toda a página foi conferida.
  Relatórios históricos continuam reproduzíveis sem essa opção.

[Regressão exposta](translation-verification-controlled-correction.json):
mesmos casos e mesmo parecer selado. Regras detectam 11/24, com 2/16 falsos
positivos (antes 3/16). Os dois alertas restantes envolvem expressões idiomáticas;
continuam como riscos para análise contextual, sem whitelist para obter verde.
Auditor mantém 24/24 e 1/16 falso positivo; não foi reexecutado nesta correção.
O conjunto exposto não comprova generalização; critério permanece REPROVADO.

Modo estrito recusou o review histórico por falta de confirmação visual e não
gravou relatório. Isso demonstra recusa por evidência incompleta; não valida a
qualidade do novo julgamento. Testes adversariais cobrem hash divergente, região
invertida, NaN/booleanos, observação ausente, código alterado, metadata inconsistente
e prosa inglesa preservada. Próxima validação: casos inéditos com gabarito
bilíngue/visual independente, selados antes de comparação; medir ambos os tipos
de erro sem substituir primeira avaliação pela rechecagem.

Amostra02 permanece PILOT_FAILED. A correção do auditor não resolve ambiguidade
na fonte nem autoriza terceira correção na run esgotada.

Verificação da correção: `make check` passou com 88 testes, Docker, lint,
tipos, formato e governança; L4 98/105. Não equivale a aprovação semântica.
