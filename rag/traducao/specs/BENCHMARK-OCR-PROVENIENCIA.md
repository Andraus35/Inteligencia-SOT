# OCR, proveniência e estrutura — complemento do T2

ID BENCH-TR-OCR-003, versão 1.0.0, data 2026-10-11. Escopo: desenho de
comparação e contrato proposto para fontes scan. Não altera políticas, gates,
runs antigos nem o corpus reservado. [T2](BENCHMARK-T2.md) continua vigente;
[pesquisa](../../../docs/PESQUISA-REPOS-OCR-TRADUCAO-2026-10-11.md) fixa fontes.

## Contrato de fonte proposto

Schema fechado, versão explícita, sem campos extras; rejeitar booleans como
números, IDs duplicados, NaN, regiões fora da página, arquivos especiais,
path traversal e requisitos vazios. Imagem/digest do ambiente e revisão de
aprovação precisam de origem confiável; o produtor não autoriza seu output.

| Camada | Campos/obrigações mínimas |
|---|---|
| Original | SHA256 e bytes do PDF preservado; página física, contagem; nenhum texto OCR passa por texto nativo do original |
| Raster | Renderer/binário/libs/fontes/versão; DPI, dimensões, rotação; SHA256 do raster; transformação inversível de coordenadas para pontos PDF |
| Região | ID estável, página, bbox/polígono finito, tipo e ordem; hash do crop; relação com célula, fórmula, nota e continuação; inventário sem regiões relevantes omitidas |
| OCR | Texto literal, idioma, engine/backend/weights/digests/parâmetros; confidence opcional; saída bruta preservada, normalização declarada; referência ao crop/hash |
| Review | Fonte/raster/crop/texto efetivamente revisados; decisão e defeitos localizados; independe do candidato e antecede seu freeze; autoridade demonstrada externamente |
| Destino | IDs do texto aprovado ligados aos blocos traduzidos e ao PDF final; nenhum aceite com requisito crítico/maior aberto ou fora do domínio |

O adapter deverá verificar a cadeia inteira e a cobertura contra inventário
revisado, não apenas verificar presença de strings. O gate atual exige fonte
textual no PDF original e **ainda não implementa este contrato scan**. Criar uma
camada OCR derivada não autoriza trocar silenciosamente o hash do original.

Independência do review não é demonstrada por `independent=true` ou nome em
JSON. Assinatura exige keyring e política de papéis confiáveis, com vínculo ao
hash e proteção contra replay/revogação; não há essa infraestrutura implantada.

## Corpus e prevenção de contaminação

Gold sintético próprio serve a regressões controladas. Gold real é transcrito e
revisado por pessoa competente contra raster/crops antes de examinar candidatos;
regiões ilegíveis ficam explicitamente sem gabarito de significado. Nenhuma
referência automática ou consenso é promovido a gold humano.

Antes de testar motores, congelar manifest de casos/splits, hashes, dimensões,
anotações, relações, normalização, oráculos e configs. Não usar outputs para
ajustar gold. Separar desenvolvimento e holdout novo por documento/origem,
evitando páginas vizinhas da mesma obra em splits diferentes. O reserved antigo
continua fechado. Dataset externo requer versão/manifest e direitos verificados.

Cobrir os estratos efetivamente presentes no livro: fonte pequena, itálico,
baixo contraste, skew, ruído, artefato de compressão, margem/gutter, cabeçalho,
rodapé, notas, índices/sobrescritos, fórmulas, tabelas com células mescladas e
conteúdo entre páginas. Casos inexistentes são N/A justificado, nunca PASS.
Incluir scans com e sem camada OCR, fonte danificada, página duplicada/omitida,
mudança de sinal/decimal/unidade, Unicode confundível e instrução hostil como dado.

## Comparação de configurações

Baseline Tesseract pinado; candidato CPU RapidOCR/PP-OCR; estrutura Docling ou
PP-Structure. Registrar família compartilhada: OCRmyPDF/Tesseract, Marker/Surya
e PDFMathTranslate-next/BabelDOC não são motores independentes. VLMs pesquisados
ficam NÃO EXECUTADOS enquanto recursos/weights/licenças não forem validados.

Comparar um fator por vez: mesma fonte/raster/anotação/modelo tradutor para
extração, mesma extração aprovada para tradução. Comparação end-to-end recebe
ID do stack completo, sem atribuição causal a um só componente. Nenhum OCR
ganha autoridade para alterar contratos ou aprovar sua referência.

Execuções locais/offline nos jobs; sem ampliar 2CPU/1GiB/128PIDs/900s por
inferência. Se não couber, BLOQUEADO_RECURSO, sem score zero inventado. Registrar
binários, traineddata/modelos, transitive locks, imagem/digest, hardware, CPU/RSS,
timeout e todas as tentativas. Repetições e teto conforme T2. Smoke de host fica
separado da avaliação de job. Falhas/timeouts não saem do denominador.

## Oráculos e medidas

| Aspecto | Medida determinística | Limitação / gate |
|---|---|---|
| Texto | CER e WER por região/página/estrato; literal e normalização declarada separadamente | Similaridade não decide fidelidade; não esconder símbolos/whitespace em normalização |
| Fatos críticos | Sinal, número, operador, unidade, negação, exceção e identificador ligados à localização | Zero defeitos críticos/maiores abertos; ocorrência em outra página não satisfaz obrigação |
| Regiões | Crop/raster hash; matching one-to-one por tipo/posição, coordenadas transformadas e IoU | Definir threshold geométrico antes da campanha; bbox existente ou texto certo em bbox errado falha |
| Cobertura | Todos os IDs/inventário; recall/precision por tipo e área; notas/cabeçalhos/continuações vinculados | Inventário deve ser independente, não criado só pelo motor avaliado |
| Ordem/relações | Arestas de precedência e referência/célula/nota; sem ciclos ou vinculação incorreta | Ordem parcial permite interleavings autorizados; nunca inferir permissões após ver output |
| Tabelas | TEDS e TEDS-S auxiliares; conteúdo, sinal e associação por célula como checks próprios | Média estrutural não compensa valor na célula errada |
| Fórmulas | Match literal ou AST de gramática definida; CDM auxiliar | Render semelhante não prova equivalência; fora da gramática => UNPROVEN/BLOCKED |
| Tradução | MQM localizado; invariantes/glossário; chrF/SacreBLEU opcional com assinatura | COMET/XCOMET são estimadores aprendidos, nunca requisito determinístico de aprovação |
| PDF | Texto/raster reais; estrutura/renderer adicional; vínculo ao mesmo perfil aprovado | PDF/A não é prova de significado, grounding ou segurança universal |
| Repetição | Comparação de hashes/outputs em processos distintos | Igualdade observada não prova determinismo universal nem qualidade |

Threshold de IoU e budget de erros não críticos ainda não foram calibrados
para scans reais: devem ser propostos e congelados com gold independente,
antes de qualquer comparação competitiva. Não extrair um threshold favorável
do smoke. Reportar macro/micro e estratos separados; CER/WER podem exceder 100%
com inserções, não truncar. Timeout/falha é estado explícito, não N/A.

Controles válidos devem incluir reflow e paráfrase autorizados. Corrupções
incluem valor correto em região/célula errada, origem/raster/crop/weights trocado,
gold autoproduzido, replay de review, PDF divergente do JSON e página faltante.
Medir falso bloqueio e falso aceite por requisito, sem média compensatória.
Incluir recuperação D08/D09, race após freeze e execução truncada; usar cópia
descartável, preservando controles/históricos/arquivos reais.

## Critério de avanço

Pesquisa documental concluída quando fontes/versões/limites forem revisados.
Prototipagem OCR real só conclui quando contrato scan estiver implementado,
revisado e submetido a negativos/controles; referência humana competente e
inventário devem existir para avaliação de fidelidade. Não relabelar piloto
antigo nem exceder duas correções. Ambiguidade do piloto02 exige resolução
contra fonte competente antes do novo gabarito.

Smoke sintético executado conforme seu protocolo próprio; não fecha T3/T5/T6
nem homologa novos motores. A próxima implementação técnica é o adapter de
fonte scan; sua spec detalhada e testes precisam preceder integração em produção.
O runner do smoke guarda coordenadas da base, não gold geométrico transformado,
e seus checks de trechos não verificam integralmente duplicatas/contradições.
Não reutilizar esses checks como implementação do contrato acima.
