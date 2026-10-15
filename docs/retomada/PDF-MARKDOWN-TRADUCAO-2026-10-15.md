# PDF → tradução → Markdown: capacidades, pesquisa e benchmark

Data de consulta: 15/10/2026, America/Cuiaba. Escopo: inglês → português do Brasil.
**Temos capacidades parciais e Markdown de piloto; a cadeia de produção completa
para entregar cada parte traduzida em Markdown ainda precisa de integração e
validação.** Não foi instalado um novo conversor nem executada nova tradução.

## O que existe e foi conferido

| Componente | Estado observado | O que comprova |
|---|---|---|
| Skill `ocr-reference-preparation` | Local, `.agents/skills/ocr-reference-preparation/SKILL.md` | Procedimento de raster/OCR e evidências, sem transformar rascunho em gold. |
| Skill `translation-translator` | Local, `rag/traducao/.agents/skills/translation-translator/SKILL.md` | Extração/tradução/alinhamento/correção com motor e contratos validados; não instala um conversor. |
| Skill `translation-verification` | Local, `.agents/skills/translation-verification/SKILL.md` | Auditoria textual/visual e controles do projeto. Não é conversor PDF→MD. |
| Tesseract/Poppler | CLIs disponíveis | OCR/raster/texto; não traduzem por si. |
| PyMuPDF/pypdf | Host: 1.26.6/6.10.0 | APIs PDF; não equivalem ao pacote PyMuPDF4LLM ou ao PyMuPDF 2.x atual. |
| Pandoc | CLI 3.1.11.1 | Parser/serializador de formatos; não extrai sozinho o texto de um PDF scan nem traduz. |
| Marian/CTranslate2 | Ambiente isolado: CTranslate2 4.6.0, SentencePiece 0.2.1, torch 2.8.0+cpu, transformers 4.55.4 | Motor local já preparado; suas limitações anteriores de decodificação continuam registradas. Não revalidado como cadeia Markdown nesta pesquisa. |
| Markdown bilíngue existente | `work/book-block-validation-20261014/tradutor/bilingual-reference-revision1.md`,149.017 bytes | Rascunho de revisão dos 137 elementos; não é tradução integral monolíngue do livro ou piloto formal aprovado. |
| Docling/MinerU/Marker/PaddleOCR/olmOCR/BabelDOC | Não instalados no Python do host auditado | São candidatos pesquisados, não ferramentas já homologadas neste runtime. |

**Observação real da fonte:** pypdf extraiu zero caracteres em cada uma das oito
páginas dos dois PDFs recortados do piloto. Esses scans precisam de OCR. Isso não
é medição exaustiva das partes ainda ausentes ou de todas as páginas do livro.

As skills cloud registradas nesta conversa tratam de ambiente; as skills de
tradução acima são arquivos locais do projeto. Sua presença não autentica
competência humana, não executa o motor e não aprova saída.

## Ferramentas e skills upstream consultadas

Foram consultados 19 repositórios, fontes oficiais e especificações. Os commits,
URLs, status HTTP e hashes estão no [ledger de pesquisa](pdf-markdown-pesquisa-20261015.json).
Versão de release observada e commit HEAD consultado são campos distintos;
não afirmar que um HEAD é o commit da release sem resolver essa correspondência.

| Candidato | Função e evidência consultada | Uso indicado nesta avaliação |
|---|---|---|
| [Docling](https://github.com/docling-project/docling) | Exporta Markdown e `DoclingDocument` JSON; suporta OCR, ordem, tabelas, figuras e execução local. Código MIT, modelos com licenças próprias. Release observada v2.139.0. Há [skill oficial](https://github.com/docling-project/docling/blob/6fadbae317b09c4dd4051c0f1fc1746c6baf04bc/docling/.agents/skills/docling/SKILL.md). | **Primeiro protótipo recomendado** de extração estruturada, com OCR inglês e perfis controlados. A recomendação é arquitetural; não é vencedor medido no livro. |
| [PaddleOCR/PP-StructureV3](https://github.com/PaddlePaddle/PaddleOCR) | JSON/Markdown, tabelas e coordenadas; família PaddleOCR-VL também oferece parsing por VLM. Código Apache 2.0; release observada v3.7.0. Skills upstream de parsing e reconhecimento. | Comparador da extração; registrar separadamente PP-StructureV3 e VLM, com seus modelos e recursos. |
| [PP-DocTranslation](https://github.com/PaddlePaddle/PaddleOCR/blob/dab3fe35379033fdcb2d0e9572fac0b36c9a9ebf/docs/version3.x/pipeline_usage/PP-DocTranslation.en.md) | Pipeline documenta parsing, concatenação multipágina, `translate(...)` e `save_to_markdown(...)`. Aceita serviços LLM compatíveis, inclusive locais. | **Candidato integrado diretamente aderente ao pedido.** Os exemplos usam destinos/modelos específicos; pt-BR, glossário, contexto e qualidade precisam ser avaliados. `target_language` é documentado como ISO639-1; não inventar uma flag pt-BR ou assumir competência regional. |
| [MinerU](https://github.com/opendatalab/MinerU) | 4.0 oferece modelo documental e múltiplos exports, incluindo Markdown e saídas estruturadas; configura modelos pequenos/VLM e runtimes. Release observada 4.0.12; [skill oficial](https://github.com/opendatalab/MinerU/blob/b7f3dd0c5f6e6d66a298239ffd02b328b873918e/skills/mineru/SKILL.md). Licença Apache com condições adicionais; pesos separados. | Comparador de estrutura/tabelas/fórmulas, conforme orçamento CPU/GPU. Fixar tier/runtime: não confundir resultados MinerU 2.5 com CLI 4.0 nem acionar serviços remotos por conveniência. |
| [Marker](https://github.com/datalab-to/marker) | Markdown/JSON/HTML e modos de parsing; release observada v2.0.0. Código Apache 2.0; pesos com condições próprias OpenRAIL-M conforme README. | Candidato adicional, com modo/modelos/servidor local registrados. Não transportar automaticamente os scores anunciados pelo fornecedor. |
| [olmOCR](https://github.com/allenai/olmocr) | Conversão para Markdown com modelos VLM e benchmark próprio. O README indica GPU para a inferência local de 7B. | Comparador quando houver recursos; o benchmark é utilizável independentemente de escolher esse motor. |
| [OCRFlux](https://github.com/chatdoc-com/OCRFlux) | Markdown e fusão de parágrafos/tabelas entre páginas; VLM 3B e benchmarks single/cross-page. | Complemento relevante para fronteiras e notas do livro, condicionado a recursos. |
| [Dolphin](https://github.com/bytedance/Dolphin) | Parsing de documentos por layout/elementos; versão do modelo e recursos precisam ser registrados. | Alternativa especializada; não é tradutor en→pt-BR por si. |
| [PyMuPDF/PyMuPDF4LLM](https://github.com/pymupdf/PyMuPDF) | **Mudança relevante:** o HEAD de `pymupdf4llm` consultado informa ser pacote vazio de compatibilidade; a funcionalidade4llm migrou para PyMuPDF 2.x. Há API nativa Markdown documentada no repo PyMuPDF atual. Licença AGPL/comercial conforme componentes. | Baseline para PDFs com texto e perfil OCR explicitamente habilitado. Não sugerir instalar `pymupdf4llm` sem fixar geração/versão; nosso 1.26.6 não é 2.x. |
| [MarkItDown](https://github.com/microsoft/markitdown) | Conversão de arquivos para Markdown. Plugin OCR documentado usa cliente/modelo de visão; sem cliente, pode pular OCR e usar conversor padrão. | Baseline leve, não primeira escolha automática para estes scans. Não enviar PDFs para serviços externos ou aceitar saída vazia como conversão concluída. |
| [BabelDOC](https://github.com/funstory-ai/BabelDOC) / [PDFMathTranslate-next](https://github.com/PDFMathTranslate/PDFMathTranslate-next) | Tradução/reconstrução de PDF e comparação bilíngue; o segundo usa BabelDOC. | Úteis se o PDF diagramado também for entrega. Não são dois motores independentes e não se deve presumir que resolvam o export Markdown ou scans deste livro sem teste. |

A fronteira de parsing consultada inclui VLMs especializados como
PaddleOCR-VL-1.6 (0.9B), GraniteDocling (258M) e os modelos configuráveis do
MinerU4.0. Modelo, pipeline e versão de benchmark são escolhas distintas:
nenhum desses nomes demonstra tradução pt-BR ou liderança neste livro.

**Existem, portanto, skills upstream prontas para conversão/parsing.** Ainda não
estão adaptadas/instaladas no projeto. A skill Docling, por exemplo, não traduz
por si; sua adoção não substitui tradutor, auditor, launcher ou gates atuais.
Não foram executadas instruções dessas skills durante a pesquisa.

## Arquitetura recomendada

```text
PDF original imutável + páginas rasterizadas
 → OCR e análise de layout
 → inventário JSON revisável, com página/bloco/região/relações
 → texto inglês por bloco + tradução pt-BR por bloco
 → auditoria independente e correções permitidas
 → exportador determinístico
 → parte-N.pt-BR.md + assets/ + alinhamento/manifesto
 → validação do Markdown e revisão visual contra o original
```

O JSON de um parser não é automaticamente verdadeiro ou gold: ele deve guardar
texto, incertezas, relações e origem, e ser revisado. Markdown é a entrega de
leitura pedida; JSON e rasters preservam informação que Markdown não representa
completamente, como caixas, ordem visual, células mescladas e relações espaciais.

Recomenda-se aproveitar o tradutor/auditor existentes e implementar um adaptador
Markdown em vez de substituir toda a cadeia por uma chamada livre ao LLM.
O LLM traduz o conteúdo textual com contexto/glossário; código serializa e valida.
Comparar essa composição com PP-DocTranslation evita escolher pela conveniência
de um comando único. Todo backend deve permanecer local no escopo atual.

A implementação futura precisa adaptar skill/conversor com versões/modelos
pinados, downloads prévios verificados e execução conforme o isolamento vigente.
Ausência de OCR, modelo ou referência impede a operação afetada; não alternar
silenciosamente para API externa ou outro modelo. Não instalar LangChain/LangGraph
apenas para exportar Markdown.

## Perfil de Markdown e melhores práticas de preservação

- UTF-8 e dialeto/extensões declarados. Para o primeiro protótipo, usar um perfil
  compatível com GFM/Pandoc que declare tabelas, notas e matemática; validar no
  renderer efetivamente escolhido. CommonMark puro não define todos esses recursos.
- Um ID estável por unidade lógica, com página da fonte e alinhamento EN/PT em
  sidecar. A fronteira física de página não pode truncar condições/parágrafos;
  notas e continuações mantêm seus vínculos. Não inventar limites de regras.
- Guardar o Markdown inglês de extração e o Markdown pt-BR como derivados
  separados, com os hashes do PDF, JSON, modelos, prompts e assets correspondentes.
- Figuras são assets locais identificados por hash, com legenda/rótulos traduzidos
  e associados. Não redesenhar curvas ou inferir valores ilegíveis. Se a figura
  original permanece em inglês, declarar essa preservação e mapear seus rótulos.
- Tabelas simples podem usar pipes. Células mescladas exigem estrutura preservada
  em HTML/sidecar ou outro perfil explicitamente validado; não achatar para prosa
  perdendo linha/coluna. Math/LaTeX/código têm segmentos protegidos.
- Não traduzir URLs, IDs, delimitadores, código ou nomes protegidos por impulso.
  Não confundir um termo legitimamente mantido em inglês com falha de tradução.
- Escapes de Markdown podem mudar bytes do markup. Comparar texto/células após
  parsing com a estrutura canônica, preservando separadamente os literais
  protegidos. Não aplicar smart punctuation/NFKC/normalização de sinais sobre
  campos protegidos. `+1`, `–1`, `−1`, `-1`, `<`, `>` e operadores têm controles próprios.
- JSON/AST, assets e HTML de prévia devem concordar. Cobertura textual e links
  resolvíveis não provam que uma legenda ou valor ficou associado corretamente.
- Não promover rascunho/OCR ou tradução gerada a referência competente. As
  pendências de revisão/inventário/glossário do livro continuam vigentes.
- PDFs e traduções completos continuam no ambiente; no Git público ficam esta
  pesquisa, especificações e metadados, conforme a organização já confirmada.

### Observação local de sintaxe, não benchmark de conversores

Foi criada uma fixture sintética própria e parseada com Pandoc 3.1.11.1:

| Perfil testado | Nota tipada | Tabela tipada | Imagem | Matemática tipada | Formas de sinais presentes no texto |
|---|---:|---:|---:|---:|---|
| `markdown` |1|1|1|1|Todas as cinco formas testadas |
| `gfm` do Pandoc |1|1|1|1|Todas as cinco formas testadas |
| `commonmark` |0|0|1|0|Todas as cinco formas testadas |

A ausência de nó tipado não significa que o texto desapareceu, mas impede
tratar o parsing como prova de uma relação de nota/tabela/fórmula. O perfil
`gfm` desse Pandoc aceita extensões; isso não implica que toda implementação da
especificação GFM aceite as mesmas extensões. A tabela mesclada ficou como HTML
bruto, exigindo validação própria/sidecar. Nenhum desses testes avalia OCR,
tradução, qualidade de figura, idioma ou fidelidade do livro.

## Benchmark proposto: camadas independentes

| Camada | Referência/benchmark | O que medir e limite |
|---|---|---|
| OCR/layout/estrutura | [OmniDocBench](https://github.com/opendatalab/OmniDocBench) | Texto, tabelas, fórmulas e ordem; fixar dataset, commit, matching e versão. A documentação atual traz histórico 1.5/1.6/1.7 e mudanças de matching. Não comparar scores de versões distintas nem chamar score global de porcentagem de fidelidade. |
| Fatos/células/ordem | [olmOCR-Bench](https://github.com/allenai/olmocr/tree/f7cfe4c22098b154c76b6ec950d1c0a464eecf8d/olmocr/bench) | Asserções de presença/ausência, vizinhos e leitura. **Normaliza Unicode, hífens e aspas:** complementar com checks estritos de literais do projeto. Não alterar o benchmark e ainda anunciar o score como oficial. |
| Falhas localizadas | [DocFailBench](https://github.com/Travor278/DocFailBench) | Complementar: RC combinado 116 casos / 877 asserções descritos no README. Forte foco chinês/misto; não garante generalização para en→pt-BR ou regras financeiras. |
| Fronteiras multipágina | [OCRFlux-bench](https://github.com/chatdoc-com/OCRFlux) | Fusão de parágrafos/tabelas entre páginas, além do conteúdo por página. Fixar conjunto/revisão e referência de relações. |
| Casos Markdown adicionais | [pdf-to-markdown-benchmark](https://github.com/pdfmarkdownapp/pdf-to-markdown-benchmark) | Nove conversores/cinco documentos segundo o autor. Publicador participa com produto próprio; amostra pequena. Usar para casos/adversários, não como vencedor universal independente. |
| Tradução en→pt-BR | [WMT24++](https://huggingface.co/datasets/google/wmt24pp) + MQM contextual | Manter seleção de 960 segmentos / 170 documentos elegível já usada pelo projeto e revisão competente do candidato; conjunto exposto é desenvolvimento, não holdout. chrF/BLEU/COMET não medem preservação de layout nem equivalem a 100% de fidelidade. |
| Export Markdown | Referência estruturada revisada + parser/renderer pinados | Todos os blocos/IDs esperados, literais, links/assets, notas, fórmulas, linhas/células e associações. Export deve falhar se não puder representar uma obrigação, sem omitir silenciosamente. |

Não foram executados novos OmniDocBench/olmOCR-Bench ou concorrentes nesta
pesquisa. Scores do README são alegações/medições dos autores; esta entrega não
os reproduz e não proclama um novo SOTA universal.

### Experimento mínimo para escolher no livro

Os inventários atuais foram preparados/revistos por LLM, sem autenticação de
gold humano. Pontuar contra um rascunho não o torna verdade; até revisão
competente, resultados contra essa referência devem ser rotulados diagnósticos.

1. Preservar fonte/renders/referência/decisão já existentes. Usar as oito páginas
   expostas e os três suplementos como desenvolvimento, não holdout privado.
   Usar páginas novas representativas somente após definir revisão e escopo.
2. Comparar baseline Tesseract atual, Docling+OCR e PP-StructureV3; acrescentar
   MinerU/VLM conforme os recursos. Registrar configuração completa. Comparar
   extração com o mesmo gabarito antes de variar o tradutor.
3. Separar fidelidade da transcrição (CER/WER/erros materiais), cobertura de
   blocos, ordem, estrutura TEDS e fórmulas CDM, quando houver referência válida.
   Não tratar impossibilidade de calcular métrica como resultado aprovado.
4. Fixar a extração para comparar a tradução em contexto. Primeiro parecer P
   do auditor antes de justificativas/D/métricas. MQM por gravidade/categoria,
   termos, condições, negações, operadores e omissões; regras críticas exigem
   revisão competente, não apenas um judge LLM.
5. Medir a exportação separadamente com fixtures próprias de notas, tabelas
   mescladas, fórmulas, código, escapes, sinais e fronteiras. Implantar omissão,
   inversão de sinal, troca de célula e legenda incorreta, além de controles
   válidos; registrar detecção e falsos positivos por cenário.
6. Recalcular gates contra o candidato atual e conferir visualmente o Markdown
   renderizado com os scans. O gap `D-SIGN-001` não foi integrado em produção
   por esta pesquisa; a camada de export não o resolve automaticamente.
7. Fixar número de repetições, limites CPU/RAM/GPU, timeout e orçamento antes
   das campanhas. Registrar tempo frio/quente, memória, falhas/retries e saída
   vazia/repetida; a alternativa com erro material não vence por velocidade.
8. Congelar configuração somente após os requisitos de produção serem cumpridos.
   Zero críticos/maiores abertos continua obrigatório; comparações públicas ou
   esta pesquisa não iniciam/aprovam o novo piloto nem liberam o corpus.

## Próxima implementação concreta

Adaptar a skill upstream de Docling ao host/procedimento do projeto e desenvolver
um exportador do JSON de tradução para Markdown+assets, com perfil e validação
estrutural explícitos. Usar PP-DocTranslation como candidato integrado de
comparação, sem substituir os três papéis ou os gates. A sequência é adaptação
controlada → benchmark local → integração → novo piloto; instalação não é aceite.

**Estado desta entrega:** auditoria de capacidades, pesquisa atual e protocolo
registrados. Nenhum novo motor/skill upstream instalado, exportador de produção
implementado, documento enviado a API de OCR/tradução ou tradução aprovada.
