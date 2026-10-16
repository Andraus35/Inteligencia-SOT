# Preparação T3 — geometria e OCR rastreáveis

Registro em UTC,16/10/2026. Documento e idiomas continuam os mesmos:
Evidence-Based Technical Analysis, inglês→pt-BR. Estado documental:
**DRAFT_AWAITING_COMPETENT_REVIEW; NOT_QUALIFIED para98%**.

O novo helper [translation_ocr_projection.py](../../scripts/translation_ocr_projection.py)
prepara regiões no host, antes de qualquer nova execução. O plano congelado,
as duas correções esgotadas do piloto02 e seus arquivos históricos permanecem
intactos. Não houve nova tradução ou aprovação de piloto/corpus nesta rodada.

## O que foi preparado

Onze painéis recompostos sem reamostragem: parte1 páginas locais31–38;
parte5 páginas locais95–96 para notas; parte1 página local39 somente para o
parágrafo de continuação. O ordinal físico global das notas continua desconhecido.
Rasters dos originais e do composto coincidem, inclusive com as imagens anteriores.

Os137 IDs canônicos persistem em79 regiões primárias e58 IDs incorporados:
44 rótulos em cinco figuras, cinco números nas respectivas legendas e nove
marcadores nos respectivos parágrafos. Texto, offset e sobrescrito ficam
explícitos; curvas das figuras permanecem pixels originais. Os registros fonte
completos e relações históricas persistem no sidecar. Nove vínculos de nota
abrangem dez nós e o destino da continuação externa é reconciliado pela extensão;
o grafo OCR emitido tem23 arestas.

Um autor interno examinou as11 páginas e79 regiões;51 caixas foram ampliadas
ou reposicionadas e28 mantidas. Foram corrigidos quatro cabeçalhos vazios nas
sementes e pequenos cortes de glifos/faixas. Auditor distinto viu primeiro todas
as páginas originais e depois todos os overlays, sem tradução ou OCR bruto.
Não observou corte material ou colisão dentro do escopo. O parecer interno tem
modelo exato indisponível, `model_version=null`; não autentica competência humana
ou independência estatística entre modelos.

As imagens incluem conteúdo excluído: moldura/fundo ornamental da abertura;
referências/cabeçalhos anteriores às notas selecionadas; notas10–15 e capítulo2;
texto posterior ao primeiro parágrafo da página local39. Não são11 páginas
inteiras inventariadas/traduzidas. Não sobreposição e presença de tinta não
provam completude visual. A sequência dos painéis é de conferência: notas foram
anexadas antes do painel da continuação da página39. Os vínculos de continuação
persistem, mas essa ordem não homologa a ordem editorial do futuro piloto;
a sequência de leitura deve ser validada no novo plano.

## Controles e adversários

O helper reconstrói grupos e relações das fontes pinadas, exige medições
inteiras, dentro da página e sem sobreposição, confere cada raster contra o
PDF de origem e conserva79 recortes PPM/PNG e79 pares TXT/TSV brutos. Nenhuma
normalização modifica a observação OCR salva.

`verify` exige hash externo do manifesto, inventário exato e hashes de todos
os arquivos. Recompõe fonte, geometria, crops, linhagem, apresentação, observações
e contrato a partir dos dados vinculados. Alterar os JSONs e recalcular seus
hashes internos não basta para aceitar texto ou aprovação fabricados.

O revisor independente encontrou uma falha real no helper inicial: continuação
ausente/contraditória ou com dois sucessores podia ser aceita. A versão final
exige um único vínculo recíproco, inclusive para resolver o sentinel histórico.
Os três ataques repetidos foram recusados. A tipagem estrita da parte/página
também impede injeção de marcação na apresentação por esses metadados.

As flags de revisão humana, gold e aprovação são false. O contrato tem schema
`translation-ocr-source-draft-v1`, com revisão PENDING e checks false. O validador
real de produção recusou esse contrato, mesmo com os hashes corretos. Os três
manifestos de controle históricos permaneceram byte-idênticos.

Tesseract é local, `eng`, PSM6,144DPI, dois threads; binário, pesos, configuração
e helpers ficam identificados. Esta preparação no host não implementa a
sandbox de rede dos jobs. Hashes dos executáveis não fixam todas as bibliotecas,
fontes e plataforma; um manifesto não autentica a autoria da execução OCR.

## Resultado e limites de linguagem

Os79 TXT diferem byte a byte da transcrição candidata, inclusive por quebras
de linha. Após remover somente diferenças de espaços/quebras,50 coincidem e29
divergem; um OCR está vazio. Isso não corresponde a29 erros comprovados:
o diagnóstico precisa confrontar os pixels para distinguir OCR, transcrição,
ordem e associação. O bruto é preservado e não substitui automaticamente a fonte.

O diagnóstico independente dos29 recortes observou20 defeitos no OCR bruto:
2 críticos numéricos,11 maiores e7 menores. Há omissões de cabeçalho, marcadores,
rótulos/sinais de figuras e identificadores. Outros nove casos envolvem somente
representação do traço negativo; pixels não determinam um codepoint Unicode.
Não foi observada discrepância material candidata nesses29 recortes, sem
estender esse parecer aos outros50 ou aprovar qualquer transcrição. Não se
normalizaram sinais nem se calculou CER/WER sem referência competente. TXT e
TSV dos79 recortes concordam entre si após espaços; concordância entre formatos
do mesmo motor não prova verdade.

Validação e diagnóstico finais ficam no ledger técnico desta entrega.
O componente determinístico já existente também foi exercitado sobre os79 OCRs:
59 passaram no controle literal,19 foram bloqueados e um bloco vazio foi recusado;
os dois casos numéricos críticos observados pelo auditor foram bloqueados por D.
O controle válido fonte→fonte passou. Essas19 recusas incluem diferenças Unicode
conservadoras e não equivalem a19 erros semânticos. Nenhum suplemento de tokens
foi acrescentado e nenhum resultado D concede aprovação da fonte.
Nove dos20 defeitos de OCR observados pelo revisor passam no D numérico;
essa é uma limitação concreta, não um falso selo de qualidade. As nove variantes
de traço são recusadas conservadoramente. A comparação literal completa conserva
essas diferenças e o contrato de rascunho bloqueia avanço até revisão competente.

Os testes sintéticos não medem taxa populacional de erro nem fidelidade do livro. Consenso
de agentes internos e identidade de hashes não substituem revisão competente.

O relatório de geometria foi selado antes da consulta ao OCR bruto. O segundo
relatório de transcrição tem selo separado; ambos mantêm revisão humana/gold/
aprovação false. Semântica e competência continuam condições fora da prova de
integridade. O próximo piloto não pode usar esses achados como aprovação automática.

Um complemento separado examinou os outros50 recortes contra os pixels, antes
de abrir seus textos nesta fase. Não observou novo defeito material no candidato
ou no bruto. Foi declarada a exposição anterior ao inventário na fase geométrica;
não se alega cegamento cognitivo. Os dois diagnósticos cobrem79 grupos/137 IDs,
sem sobreposição, e preservam seus selos separados. Todos seguem sem aprovação.

## Validação de desenvolvimento

Os52 testes dedicados passaram com Poppler/Tesseract reais, além da repetição
independente dos mesmos52. São verificações de software, não104 casos distintos.
Cobrem agrupamentos/linhagem, marcadores e notas, continuações, filtros PNG,
limites geométricos, fonte/imagem alterada, pacote incompleto, symlink, versões
obsoletas, aprovação/texto/observação/configuração fabricados com novos hashes.

A primeira rodada completa teve875 passados e uma falha: o helper foi editado
com um teste em andamento e seu controle de toolchain recusou a preparação.
A tentativa foi preservada; a rodada final usa a versão estabilizada. Contagens
e hashes finais estão no [ledger](ocr-projection-validation-20261016.json).
A rodada final de `make check` passou:888 testes com Docker habilitado, sem
falhas ou pulados, em655,95s. Governança, lint, tipos e formato passaram;
Eval A completo teve zero achados/BROKEN. L4 permanece98/105 (93%), estrutural.
Não modificar o helper durante validação ou atualizar selos antigos para ocultar
esse tipo de divergência.

## Configuração disponível

`coordenador/chain-current-components.json` acrescenta hashes atuais dos sete
helpers/controles e sete documentos de governança à configuração histórica,
sem reescrevê-la. Tradutor e auditor internos continuam com identificador,
revisão e parâmetros de amostragem indisponíveis; nenhum valor foi inferido.
O doctor atual passou para Docker/imagem. Isso não é execução da cadeia deste
livro pelo launcher, escolha de motor ou reprodutibilidade integral; o novo plano
com referências competentes e prompts de fase continua pendente.

## Retomar no ambiente

Área privada: `rag/traducao/work/ocr-region-projection-20261015/`.
Pacote: `package-v1/`, incluindo `review.html`, originais, crops, projeção,
observações, contrato rascunho e manifesto. Auditorias ficam em `auditor/`;
provas e logs, em `coordenador/`. Esses arquivos não estão no Git público.

```sh
python3 -B scripts/translation_ocr_projection.py verify \
  --output rag/traducao/work/ocr-region-projection-20261015/package-v1 \
  --manifest-sha256 32ce4bcc63793831fdf18669ad89a18785935e602942e32135394fd70328ebcf
```

Esse comando foi executado com sucesso contra o pacote real. Modificação do
helper invalida o vínculo de ferramenta: preservar o pacote e preparar outro,
sem atualizar hashes antigos para ocultar divergências.

Próxima sequência: fechar divergências OCR e revisão competente do inventário;
aprovar referência bilíngue/glossário por escopo/hash; fixar configuração
tradutor–auditor com versões indisponíveis declaradas; criar novo plano e piloto;
revisar texto/visual sem críticos/maiores abertos. A frase sobre volatilidade já
foi escolhida pelo usuário e não precisa ser perguntada de novo. A entrega
Markdown no launcher e o tratamento estruturado de tabelas/fórmulas continuam
pendentes. O [exportador atual](MARKDOWN-E-JULGAMENTOS-2026-10-15.md) é de rascunho.

A nuvem reutiliza esses dados somente por snapshot privado do ambiente preparado.
Git transfere código/documentação/metadados. Salvar instruções não publica
snapshot nem confirma restauração em nova tarefa.

Especificação, plano e tarefas: [SPEC](OCR-PROJECTION-SPEC.md),
[PLAN](OCR-PROJECTION-PLAN.md), [TASKS](OCR-PROJECTION-TASKS.md).
