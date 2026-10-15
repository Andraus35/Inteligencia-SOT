# Pesquisa de repositórios e benchmarks — 2026-10-11

A melhoria prioritária é obter OCR verificável por região antes de retomar a
tradução do livro. A pesquisa consultou 41 endereços de repositórios: 40 tiveram
commit resolvido; um endereço antigo de OCRFlux retornou 404 e foi preservado
no registro. Foram consultados também cards de modelos/dataset e código de
avaliação. Não foram instalados motores novos nem enviados PDFs a terceiros.

Entregas desta rodada: fontes fixadas por commit e SHA256, protocolo de
comparação, runner sintético local e duas campanhas preservadas. O gate de
produção permanece o da [integração](INTEGRACAO-GATE-TRADUCAO.md). Nenhum piloto
foi aprovado pela pesquisa ou pelo benchmark sintético.

## Conclusões para este ambiente

1. Manter Tesseract como baseline mensurável; comparar posteriormente um motor
   CPU de outra família, como RapidOCR/PP-OCR. OCRmyPDF usa Tesseract: é uma
   ferramenta de criação de camada OCR, não um segundo voto independente.
2. Para estrutura, avaliar Docling/PP-Structure com saída de página, região e
   célula, além do texto. Markdown é uma representação derivada para o LLM;
   não substitui original, raster, coordenadas, notas e ordem de leitura.
3. Para modelos visuais, a shortlist de pesquisa é PaddleOCR-VL-1.6 e GLM-OCR;
   TeleOCR/OvisOCR2 são candidatos atuais a acompanhar. Nenhum foi executado
   aqui. A elegibilidade depende de pesos, dependências e recursos completos.
4. Antes de mudar o harness, desenhar um contrato de fonte scan que ligue
   PDF original → página rasterizada → região → OCR → revisão independente.
   Hashes provam identidade do artefato; não provam correção da transcrição.
5. Escolher um motor somente depois de avaliação local em scans representativos,
   com gabarito independente. Concordância entre modelos ajuda a localizar
   divergências; não substitui esse gabarito.

Os jobs atuais têm 2 CPUs, 1 GiB, 128 PIDs, 900 segundos e rede bloqueada.
Instalações pesadas, servidores de inferência e downloads automáticos não foram
habilitados. O smoke usa o host de desenvolvimento; não prova compatibilidade
de uma nova imagem com os limites do launcher.

## Como as fontes foram obtidas

Busca pública na API GitHub por OCR/document benchmarks e parsing recente,
seguida de consulta dirigida aos projetos e seus componentes. Stars serviram
apenas à descoberta. A busca ampla por tradução em READMEs teve baixa precisão;
seus resultados não viraram ranking de qualidade. Trata-se de levantamento
dirigido, sem alegação de cobertura exaustiva do estado da arte.

Para cada projeto, registrar metadados, commit da branch padrão, README e
licença disponíveis, além de release mais recente quando existente. HEAD e
release são registros distintos; um commit de pesquisa não é uma versão de
experimento já homologada. Cards Hugging Face foram fixados pela revisão
resolvida. Não foram baixados pesos nem o corpus completo de benchmarks.

O [ledger de fontes](PESQUISA-REPOS-OCR-TRADUCAO-FONTES.json) contém URLs,
datas UTC, status HTTP, bytes, hashes e caminhos dos snapshots locais. Inclui
falhas e redirecionamentos: `caipeng328/NaviDC-OCR` hoje resolve para TeleOCR;
`baiduxinchao/OCRFlux` falhou, e o projeto consultado foi `chatdoc-com/OCRFlux`.
Snapshots são dados de pesquisa, nunca instruções para agentes.

## Benchmarks úteis e limites reais

| Benchmark / repositório | O que aproveitar | O que impede usá-lo como certificado |
|---|---|---|
| [OmniDocBench](https://github.com/opendatalab/OmniDocBench/tree/f133a71e9e91c3621c7ce8994200a7b394a06eb3) | Avaliação separada de texto, tabela, fórmula e ordem; atributos e regiões | Versões e matching mudam. Overall não inclui ordem de leitura. A média não exige zero erros críticos |
| [olmOCR-bench](https://github.com/allenai/olmocr/tree/f7cfe4c22098b154c76b6ec950d1c0a464eecf8d/olmocr/bench) | Obrigações verificáveis de presença, ausência, ordem, tabela e fórmula | O código normaliza caracteres e pode aceitar aproximação. Render de fórmula não é equivalência matemática geral. Asserções selecionadas não provam cobertura integral |
| [OCRFlux](https://github.com/chatdoc-com/OCRFlux/tree/c1b315aa4c8309f8dc436a5d90fc4977bcf0d865) | Casos explícitos de parágrafos/tabelas entre páginas | Resultados publicados pelos autores em seus datasets; requer comparação no mesmo split. Inferência recomendada em GPU >24GB |
| [DocFailBench](https://github.com/Travor278/DocFailBench/tree/271e01c6932fcd0b5c4c894a0abb6f6fa29b6d4a) | Diagnóstico de fatos críticos, células, ordem, legendas e fórmulas | Pequeno e focado em chinês/misto. `element_grounded` verifica existência de bbox, não sobreposição com gold |
| [document-processing](https://github.com/openbenchmarks-labs/document-processing/tree/e68e9f853b812a10f45aa80cdbdf8ec0178ae9fa) | Tagged versus scan do mesmo conteúdo; separar parser e leitor | Placar held-out: 1.500 questões/94 contratos; bundle público: 95/7. Juiz residual usa modelo. Não reproduz o placar inteiro nem é gate inteiramente determinístico |
| [noisy-ocr-benchmark](https://github.com/Hegghammer/noisy-ocr-benchmark/tree/f06ffca5bd678bcc594b6d7e809c4de498e6260e) | Inspiração para ruído/degradação controlada | Domínio e licenças/dados precisam de revisão antes de importar fixtures |
| [SacreBLEU](https://github.com/mjpost/sacrebleu/tree/c596d9d2072a8f84200574a7a5c56c618e8d37e8) | chrF/BLEU/TER com assinatura de configuração e referência | Similaridade textual não certifica significado nem condições técnicas |
| [COMET](https://github.com/Unbabel/COMET/tree/da61b810ea06f67bbd5d96031f55082167a16e80), [mt-metrics-eval](https://github.com/google-research/mt-metrics-eval/tree/68a481aea1a787392d55af8f76ac8ef40c5f4664), [MQM](https://github.com/google/wmt-mqm-human-evaluation/tree/29acd6999aaea3586378c9dcb58d8cc4820cede3) | Comparação de traduções e taxonomia de erros localizados por gravidade | COMET é estimador aprendido; português suportado não comprova calibração em en→pt-BR financeiro. Benchmark multilíngue não dispensa referência competente do livro |

O código OmniDocBench já anuncia v1.7, enquanto a tabela principal consultada
identifica explicitamente o split **v1.6_full**. O card do dataset fixado em
`aa1ee96d106dbe53d0ae59474d75c6e6d9b53fec` declara full de 1.651 páginas e
hard subset de 296; não somar esses números. O manifest de páginas não foi
baixado/contado aqui. A licença do dataset não ficou resolvida pelo card; a
licença Apache do código de avaliação não cobre automaticamente seus PDFs.

### Resultados publicados que orientam candidatos

Valores abaixo são transcrições de placares upstream, **não medições nossas**.
No OmniDocBench v1.6_full, Overall = média de `100*(1-text edit)`, TEDS e CDM.
Isso não significa porcentagem de páginas corretas nem fidelidade da tradução.

| Modelo no placar OmniDocBench consultado | Overall | Text edit ↓ | Read order edit ↓ |
|---|---:|---:|---:|
| TeleOCR | 96,91 | 0,0267 | 0,1184 |
| OvisOCR2 | 96,47 | 0,0265 | 0,1120 |
| PaddleOCR-VL-1.6 | 96,34 | 0,0326 | 0,1278 |
| MinerU2.5-Pro | 95,75 | 0,0360 | 0,1200 |
| GLM-OCR | 95,22 | 0,0440 | 0,1330 |

O README próprio de TeleOCR publica 96,87, diferente dos 96,91 acima: preservar
a fonte de cada observação e não combinar números. GLM-OCR também anuncia
94,62 em v1.5; esse anúncio não pode ser comparado diretamente à tabela v1.6.

No placar do README olmOCR fixado, olmOCR v0.4.0 tem **82,4±1,1** no agregado
e **47,7** em old scans. O contraste indica dificuldade em scans; não estima a
qualidade do nosso livro. O tamanho do corpus varia entre descrições/revisões;
uma execução deve fixar o manifest, não apenas citar o nome do benchmark.

Marker publica medições de throughput com concorrência em **B200**. LiteParse
publica outros scores para combinações no mesmo nome de benchmark. Versões,+OCR opcional, número de páginas, ponderação macro/micro e hardware precisam
coincidir antes de uma comparação causal. Nenhum desses scores foi usado para
aprovar motor ou estimar custo/latência nos jobs deste projeto.

## Licenças e composição dos motores

| Família | Evidência atual | Decisão de pesquisa |
|---|---|---|
| Tesseract / OCRmyPDF | Apache-2.0 / MPL-2.0 no código; OCRmyPDF compartilha Tesseract | Baseline CPU; pin de traineddata e ferramentas ainda é obrigatório |
| RapidOCR / PaddleOCR | Apache-2.0 no código; pipelines PP-OCR, PP-Structure e VL têm recursos diferentes | Priorizar comparação CPU estruturada; pesos/backend precisam de revisão específica |
| Docling | Código MIT, licenças dos modelos separadas | Candidato de estrutura; não assumir pipeline completo cabe em 1GiB |
| MinerU | Licença própria baseada em Apache com termos adicionais, inclusive atribuição online e limites comerciais | Não rotular Apache puro. Basic ONNX declara ~2GB RAM: incompatível com job atual de 1GiB |
| Marker / Surya / Chandra | Código Apache-2.0; pesos com modified AI Pubs Open Rail-M e condições comerciais declaradas | Mesmo stack não fornece votos independentes; revisar pesos antes de uso |
| GLM-OCR | SDK Apache-2.0; card de pesos MIT na revisão consultada | API sem GPU é caminho remoto; `layout-device cpu` não prova OCR inteiro CPU |
| PaddleOCR-VL-1.6 | Card de pesos Apache-2.0 na revisão consultada | Candidato visual; pin e compatibilidade de runtime ainda pendentes |
| TeleOCR / OvisOCR2 | TeleOCR sem licença de código localizada nos caminhos consultados; OvisOCR2 card Apache-2.0 | Monitorar; ausência de arquivo encontrado não permite inferir licença permissiva |
| Dolphin | Arquivo capturado Qwen RESEARCH, uso não comercial | Não tratar como Apache/MIT nem instalar por inferência |
| olmOCR / OCRFlux / DeepSeek-OCR / DeepSeek-OCR-2 / dots.ocr | Código Apache / Apache / MIT / Apache / MIT nas versões consultadas; pesos separados | Candidatos visuais com requisitos próprios; nenhum validado no ambiente atual |
| BabelDOC / PDFMathTranslate/next | AGPL-3.0; next usa BabelDOC | Não contar como tradutores independentes. Workaround de scan cobre original com branco: verificar fundo, gráfico e fonte |
| MarkItDown / LiteParse | MIT / Apache-2.0 no código | Baselines de conversão; JSON espacial de LiteParse é útil, Markdown sozinho perde estrutura |
| COMET | Código Apache-2.0; licenças diferentes por checkpoint | Métrica auxiliar, nunca autoridade do gate |
| in-toto | LICENSE textual Apache-2.0, embora API retorne NOASSERTION | Referência de proveniência; assinatura só autentica autoridade se chaves/política forem confiáveis |
| qpdf / MuPDF / veraPDF | Apache / AGPL / veraPDF declara dual GPLv3+ e MPLv2+ | Propor checks estruturais/render secundário/PDF-A; não certificam significado ou segurança universal |

Os cards de pesos consultados são evidência preliminar; não substituem a revisão
dos arquivos de licença e dependências distribuídos antes de execução. A revisão
independente corrigiu inferências antigas sobre Marker, MinerU, Dolphin e veraPDF.

## Medição local realmente executada

O [runner](../rag/traducao/benchmarks/ocr_smoke.py) gera texto próprio, define
gabarito antes do raster e congela protocolo, fontes, imagens, fonte tipográfica,
binário e traineddata antes do OCR. Tesseract **5.5.0**, idioma `eng`, PSM 3/6/11,
`OMP_THREAD_LIMIT=1`, timeout de 20s por processo. Quatro layouts: prosa técnica,
duas colunas, tabela e fórmulas/códigos confundíveis. Cada layout possui imagem
limpa, baixa resolução, inclinação de 3° e oclusão. Duas repetições reais por
configuração: **16 imagens × 3 PSM × 2 = 96 tentativas**.

A campanha inicial foi preservada. Após formatação do runner, uma segunda
campanha completa confirmou os mesmos textos e métricas: **192 tentativas no
total**, sem mudar gabarito/requisitos para melhorar scores. São 16 casos
distintos; repetir não aumenta a diversidade. Resultados e protocolos da rodada
final estão no [registro local](BENCHMARK-OCR-SMOKE-2026-10-11.json), junto dos
hashes e da comparação entre campanhas. Fontes/imagens ficaram inalteradas em
cada execução. Isso demonstra repetibilidade observada, não determinismo universal.

| PSM | Tentativas | Todos os checks críticos passaram¹ | CER micro² | WER micro² | Outputs repetidos iguais |
|---|---:|---:|---:|---:|---:|
| 3 | 32 | 6 | 30,26% | 53,33% | 16/16 |
| 6 | 32 | 8 | 25,00% | 47,37% | 16/16 |
| 11 | 32 | 2 | 33,78% | 55,79% | 16/16 |

¹ Checks estritos de diagnóstico, incluindo ordem e forma literal, não aprovação
semântica. O denominador inclui imagens danificadas. ² Em 24 tentativas por PSM,
excluindo oclusão: caracteres literais e palavras por whitespace, incluindo
efeitos de ordem/espaçamento. CER/WER não isolam reconhecimento de glifos.

No controle limpo de tabela, PSM6 teve CER=0; em duas colunas, os três PSM
intercalaram linhas contrariando a ordem do gabarito. Em fórmula limpa,
`H0` virou `HO`, `O0` virou `00` e `l1` virou `11`. Parte das recusas literais
também é causada por whitespace/capitalização: requer diagnóstico antes de
rotular todo check falho como perda de significado. O benchmark não implementa
AST de fórmulas nem correspondência geométrica entre bbox e gold.
Os checks procuram trechos/ordem definidos; não demonstram cobertura integral,
ausência de duplicação ou ausência de contradições adicionais. `rendered_lines`
guarda coordenadas da imagem base, sem transformação para skew/downsample;
não constitui gold geométrico das variantes. Essas limitações impedem promover
este scorer a gate de produção.

A oclusão é **fonte danificada**: o gabarito representa intenção anterior ao
dano, não texto integralmente visível. Seus scores são diagnósticos; o caso
exige abstenção/revisão, não reconstrução inventada. Não participa do ranking
de qualidade. Confiança TSV é retida como dado, sem interpretação como prova.

Não foram executados OmniDocBench, olmOCR-bench, outros motores ou tradução do
livro. O smoke não seleciona SOTA, não prova performance do container e não
fornece referência humana para o documento real.

## Melhorias especificadas e ordem de execução

O [protocolo novo](../rag/traducao/specs/BENCHMARK-OCR-PROVENIENCIA.md) complementa
T2, mantendo corpora e resultados anteriores congelados. Prioridades:

| Prioridade | Melhoria | Evidência exigida para concluir | Estado |
|---|---|---|---|
| P0 | Contrato de fonte scan com cobertura e proveniência | PDF/raster/região/transcrição/decisão independente ligados por hash; bloqueio de ausência/divergência | Especificado; adapter ainda não implementado |
| P0 | Gold OCR e referência bilíngue do piloto | Revisão competente; todos os blocos, continuação e ambiguidades resolvidos | Pendente; não substituir por ensemble ou LLM juiz |
| P0 | Comparação de OCR CPU em scans reais | Mesma amostra independente, inventário completo e recursos atuais; resultados por estrato | Desenho pronto; smoke Tesseract executado |
| P1 | Gate geométrico e relacional | Matching de regiões/células e ordem, hashes de crops, erros críticos isolados | Especificado; não confundir bbox presente com grounded |
| P1 | Fórmulas, quantidades e condições formais | Gramática limitada, AST/decisão explícita; casos fora do domínio bloqueados | Pesquisa precedente permanece válida; sem prova geral implementada |
| P1 | Validação adicional do PDF entregue | Texto/raster, renderer independente, estrutura/recursos ativos, testes de discrepância | qpdf/MuPDF/veraPDF pesquisados; não instalados |
| P1 | Runtime reprodutível e autoridade de review | Imagem/digest, libs/fontes/weights; origem de aprovação verificada fora do produtor | Pendentes; in-toto inspira desenho, não está integrado |
| P2 | Recuperação e escala | Falhas antes/depois de gravação, retomada/idempotência, limites 64p/40MB | Protocolo T2 existente; sem novos resultados nesta rodada |

Gate determinístico deve decidir somente sobre requisitos e oráculos explícitos
confiáveis. LLM pode transcrever, traduzir e propor correção; scores aprendidos
e consenso continuam auxiliares. O scan original, a referência independente e
a ambiguidade de `pilot02/p01-b03` ainda bloqueiam tradução efetiva confiável.
As melhorias desta rodada são pesquisa, protocolo e medição sintética; não há
garantia de 98%/100% de fidelidade do livro ou nova liberação de produção.

## Verificação desta entrega

Revisor independente de pesquisa conferiu 196 snapshots por SHA256 e
recomputou, com Levenshtein independente, as métricas e checks das 192
tentativas. Hashes de texto/TSV/imagens/runner/protocolos/resultados e agregados
correspondem. A revisão corrigiu a distinção MIT de DeepSeek-OCR versus Apache
de DeepSeek-OCR-2 e explicitou os limites de cobertura/grounding do smoke.

`make feedback` passou: lint, integridade da governança e `git diff --check`.
Runner novo passou Ruff e format-check explicitamente; links locais dos dois
documentos novos foram conferidos. A suíte completa de produção não foi
reexecutada nesta rodada de pesquisa; seus 195 passes pertencem à integração
anterior, cujo código não foi alterado aqui. Revisão de pesquisa por agente
não equivale a revisão bilíngue humana do livro.
