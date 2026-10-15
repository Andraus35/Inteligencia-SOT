# Conferência em blocos do livro — 2026-10-15

Estado: **preparação bilíngue revisada internamente; novo piloto formal NÃO aprovado**.
A escolha explícita do usuário resolveu a redação proposta para a ambiguidade,
sem aprovar o lote inteiro, transformar a referência em gold ou alterar os
limites/históricos dos pilotos anteriores. Idiomas: inglês → português do Brasil.

## Material concreto para revisão

- [PDF de conferência — revisão1](../rag/traducao/work/book-block-validation-20261014/coordenador/block-review-revision1.pdf), 40 páginas.
- [Alternativa HTML com páginas originais incorporadas](../rag/traducao/work/book-block-validation-20261014/coordenador/block-review-revision1.html).
- [Glossário para revisão](../rag/traducao/work/book-block-validation-20261014/coordenador/glossary-review.html), 77 entradas com escopo/status.
- [Referência bilíngue JSON atual](../rag/traducao/work/book-block-validation-20261014/tradutor/bilingual-reference-revision1.json).
- [Prontidão e dependências reais](../rag/traducao/work/book-block-validation-20261014/coordenador/production-readiness.json).

São artefatos locais ignorados pelo Git; o relatório técnico não publica o texto
do livro. PDF/HTML são derivados para conferência, não a tradução final diagramada.
No PDF, cada imagem original precede os respectivos blocos EN/PT. No HTML,
“Abrir página original inteira” mostra o raster integral. Figuras permanecem
nas imagens, com traduções dos rótulos em entradas próprias; não houve redesenho.

Livro-razão técnico: [hashes, resultados e limites](book-block-validation-20261015.json).

## 1. Fonte, OCR, inventário e relações

Dois contextos de agentes leram a fonte visualmente, selaram inventários e depois
compararam os candidatos. O contexto obrigatório do auditor continha metadados
operacionais sobre o piloto ambíguo, sem os alvos ou o trecho antes dos selos;
não se alega cegamento absoluto autenticado. Foram examinadas 8 páginas-base, PDF31–38, mais três
imagens suplementares: notas1–9 do capítulo1 nas impressas479–480 e o primeiro
parágrafo de PDF39, necessário para concluir a frase de PDF38. Os demais textos
visíveis nos suplementos estão fora do escopo. Não é conferência de toda a parte1.

Inventário: 126 elementos visuais principais e 11 segmentos suplementares,
137 entradas no total. Cinco entradas-pai representam figuras; 132 são textuais.
Há nove chamadas de notas e seus corpos, incluindo a continuação da nota8.
Relações entre parágrafos, rótulos, legendas e chamadas foram examinadas; a nota5
sobre igualdade aplica-se à média móvel, sem acrescentar ramos ≥/≤ a limiares40/60.
A nota6 é bibliografia; o livro citado não foi consultado.

Os pacotes OCR anteriores passaram na verificação de integridade. A comparação
posterior examinou16 TXT e16 TSV, além dos53 blocos históricos, e registrou21
grupos localizados de divergências. Incluem ordem de leitura de capitular,
sinais, rótulos, escala75 omitida em um PSM e flip-flop reconhecido incorretamente.
Não é CER exaustivo nem taxa estatística de erro. Quatro diferenças pontuais nos
inventários históricos foram separadas de erros semânticos e preservadas no
histórico; os originais/runs não foram corrigidos retroativamente.

As coordenadas atuais são estimadas. Há54 pares de caixas sobrepostas,
principalmente pais/filhos, marcadores e rótulos. Isso é um inventário de revisão,
**não um contrato OCR de produção homologado**. A projeção de regiões de produção
precisa distinguir elementos aninhados e ser validada contra a fonte, sem
congelar automaticamente o rascunho como verdade.

## 2. Ambiguidade e correção aditiva

Após oferecer uma alternativa do Google Tradutor, o usuário escolheu
explicitamente “o afastamento das bandas pode variar com base na volatilidade
recente”, sem acrescentar “dos preços”, com nota preservando a construção inglesa
irregular. A decisão está em `coordenador/ambiguity-user-decision.json`.
A revisão1 incorporou a cláusula, sem acrescentar janela/fórmula ou referente.
Isso resolve a **decisão de redação na nova preparação**. O registro histórico
AUD-SAMPLE02-001 e suas duas correções esgotadas permanecem intactos;
não houve terceiro ciclo no lote antigo nem liberação automática daquela run.

Outra correção menor substituiu “por definição” por “por padrão” para *by default*
em pdf032-b04. O autor a revelou após seu selo; o auditor a avaliou em adendo
posterior à revisão inicial. O auditor já discutia esse par em suas alternativas;
não se apresenta a revelação como detecção cega ou falso negativo estatístico.

Somente pdf032-b04 e pdf036-b05 mudaram. Os outros135 alvos e todos os campos
fonte, IDs, imagens, páginas, tipos, caixas e relações das137 entradas são iguais.
V1, seus selos e todos os pareceres anteriores permanecem disponíveis. A revisão
aditiva do auditor reexaminou os dois blocos e as páginas32/36/37, selou P antes
de D/editoriais/PDF e depois conferiu a nota requerida. BIL-ADD-001 ficou resolvido
apenas no candidato novo; não identificou novo defeito material nesses blocos.

## 3. Glossário e referência

Nove pares previamente aprovados foram preservados com sua evidência real;
apenas dois ocorrem neste recorte. Existem60 novas propostas técnicas e8
nomes/códigos protegidos propostos, todos sem nova aprovação. As70 citações de
apoio conferem literalmente com os respectivos blocos fonte.

O auditor não encontrou conflito material novo na conferência terminológica.
Porém, a extração da fase3B expôs justificativas/alternativas aninhadas do autor.
Essa limitação está registrada; a fase3A textual já havia sido selada antes disso.
Contextos distintos não demonstram modelos diferentes nem revisão humana.
A referência atual é rascunho LLM revisado internamente, **não referência bilíngue
competente autenticada/gold**. Não preencher esses estados com base em parecer LLM.

## 4. Configuração e controles executados

`chain-configuration-frozen.json` registra a cadeia e a indisponibilidade das
versões específicas dos modelos internos (`null`). Não há prova de família
diferente ou reprodutibilidade integral. Prompts posteriores foram salvos/hashados
antes da chamada; os primeiros constam da conversa, sem hash prévio por arquivo.
Os agentes internos desta preparação não foram executados dentro do launcher
Docker de produção; não inferir isolamento de suas ferramentas.

O baseline opcional disponível permanece Marian en-pt, revisão
`9f2863d807ecf91a374bdbecb8d01e402e90622e`, CTranslate2 4.6.0/int8/CPU,
SentencePiece0.2.1, beam4, limite512 e no_repeat0. Foram conferidos12 arquivos de
modelo/dependências diretas e1892 arquivos do mapa de bibliotecas. Nenhuma nova
inferência Marian foi feita nesta preparação; suas seis falhas históricas de cap
não foram corrigidas no decoder por este trabalho.

Verificações desta rodada:

- `selfcheck` passou; `doctor` registrou Docker/imagem disponíveis. Isso não
  revalida sozinho o isolamento dos agentes internos nem a qualidade da tradução.
- D existente passou nos131 textos iniciais disponíveis; excluiu cinco figuras
  e uma decisão pendente. Após a decisão/revisão, passou nos132 textos atuais.
- Trocar +1 por -1 em cópia de controle foi recusado. Fonte/candidato reais intactos.
- **Lacuna real detectada:** o regex numérico básico não inclui U+2013 (`–`),
  presente em15 ocorrências da fonte. Uma mutação –1→1 passou no D básico.
  A configuração diagnóstica foi reforçada usando a capacidade existente
  `protected_tokens` para os literais fonte em13 blocos. O candidato passou,
  e a mutação foi recusada. Não houve normalização do original/alvo ou mudança
  do checker. Auditor distinto reproduziu os resultados, vinculou os132 textos
  à view atual e conferiu os13 bindings; seus14 casos locais por bloco/literal
  foram recusados como esperado. Não é cobertura total. Essa configuração local
  ainda **não está integrada à produção**.
- O adapter inicial com página original nula/fora de1..64 foi recusado. A correção
  usa ordinais explícitos dos11 painéis somente no diagnóstico, guardando o mapa
  de páginas originais. Tipos textuais são projetados como texto; isso não aprova
  geometria, associação visual, tabelas/fórmulas ou o contrato de produção.
- PDF final abre em parser independente, contém todos137 IDs e todos132 alvos
  extraíveis, não apresenta caracteres de substituição ou caixas textuais fora
  da página e foi rasterizado em todas40 páginas. A tentativa inicial que
  interrompia dois alvos na extração foi rejeitada e preservada; ajuste de
  paginação manteve os parágrafos sem alterar a tradução. Há registro de tentativas.
- Auditor independente examinou as quatro folhas de contato e13 páginas do PDF
  em resolução plena; confirmou132/132 alvos,11 rasters com RGB idêntico às
  fontes e figuras completas. A nota editorial está legível. Recomendação menor:
  melhorar navegação quando EN/PT ficam em páginas distintas. Isso não equivale
  a inspeção plena das40 páginas em resolução alta nem aprovação final.
- Conferidos149 vínculos históricos,63 arquivos dos pilotos, dois PDFs dos
  pilotos e2264 assets dos dois pacotes MQM públicos, sem divergências.

Passar D prova somente os predicados conferidos. Ele não prova significado,
associação entre elemento/valor ou ausência de todo erro. Não foi repetida a suíte
geral de574 testes, pois não houve mudança de código de produção/testes nesta
rodada. O PASS histórico de574 não é teste da referência atual.

## Próximo efeito autorizado e dependências

Continuar pela preparação do contrato OCR de produção e revisão competente do
inventário/referência/glossário. Depois, congelar um plano atual e **criar nova
run**, vinculando também a proteção literal dos sinais, executar o piloto pelo
launcher, produzir/revisar artefatos finais e obter aprovação real sem críticos
ou maiores abertos. O material de conferência torna a revisão concreta, mas não
substitui essas dependências.

Nenhum piloto novo iniciado/aprovado, publicação, envio documental externo,
inclusão RAG ou alteração de política/limites de correção. Maturidade permanece
**NOT_QUALIFIED**; não há evidência de98% global ou fidelidade100%.
