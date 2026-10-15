# Preparação OCR dos pilotos reais

Data: 2026-10-13 (America/Cuiaba). Autorização: “avançar”.
Etapa T3, preparação local; sem tradução nova, aprovação ou migração dos runs.
[Spec/Plan/Tasks](../rag/traducao/specs/OCR-PREPARATION.spec.md),
[helper](../rag/traducao/benchmarks/ocr_review_packet.py) e
[testes](../tests/test_ocr_review_packet.py). Procedimento especializado:
[ocr-reference-preparation](../.agents/skills/ocr-reference-preparation/SKILL.md).

O contrato OCR foi integrado na entrega anterior. Agora há um gerador local de
material de revisão do documento real: PDF original → raster PPM RGB144DPI →
PNG lossless de leitura → Tesseract eng PSM3/6 → TXT/TSV/logs brutos → sugestões
de linhas e recortes → HTML/Markdown/manifest com hashes. Nenhuma imagem é
dewarped/reduzida ou confundida com raster canônico. Todos os temporários
configuráveis ficam em work/; binários, traineddata, código dos helpers e
configuração são conferidos antes/depois. Bibliotecas/imagem integral continuam
fora do pin; metadados não autenticam execução ou revisão humana.

## O que foi preparado

Para produzir uma referência independente sem consultar candidatos primeiro,
usar [somente fonte do piloto1](../rag/traducao/work/ocr-review-sample01-20261013-source-only.html)
ou [piloto2](../rag/traducao/work/ocr-review-sample02-20261013-source-only.html).
Essas versões contêm apenas PNGs integrais do original e hashes/páginas, sem
transcrição/crops sugeridos por OCR. Revisor competente transcreve e sela o
inventário antes de consultar sugestões. Isso evita fornecer texto candidato
como ponto de partida do gold; o arquivo não prova que o leitor seguiu a ordem.

- Piloto1: 5 páginas físicas do original de páginas31–35, 336 sugestões de
  linhas agregadas entre dois PSM. Diretório local
  `rag/traducao/work/ocr-review-sample01-20261013/`.
- Piloto2: 3 páginas físicas do original de páginas36–38, 212 sugestões de
  linhas entre dois PSM. Diretório local
  `rag/traducao/work/ocr-review-sample02-20261013/`.

São **8 páginas distintas e 16 execuções OCR**, não 548 blocos aprovados ou dois
motores independentes. PSM3/6 são configurações da mesma família Tesseract5.5.0.
Não calculamos CER/WER sem gold competente nem selecionamos uma configuração
por consenso/confiança. Página física1 do piloto2 foi examinada pelo agente
contra o PNG integral: a redação problemática está no scan. Essa inspeção LLM
não é revisão humana competente nem resolve o achado AUD-SAMPLE02-001.

`index.html` abre localmente depois de extrair o pacote com seus diretórios.
Mostra página inteira, recorte, ID, bbox e texto escapado. `source-ocr-draft.md`
é representação derivada por linhas, com IDs/coordenadas/hashes e texto fenced.
Agrupamento segue TSV e insere espaços entre palavras; não reconstrói parágrafos,
fórmulas, tabelas, relações ou significado. TXT/TSV brutos continuam disponíveis
para conferir essa transformação. Linhas podem omitir notas/figuras ou misturar
colunas; revisar imagem inteira e refazer inventário por bloco é necessário.

Para abrir diretamente, sem extrair imagens ou depender de visualizador PDF:
[HTML autocontido do piloto1](../rag/traducao/work/ocr-review-sample01-20261013.html)
e [piloto2](../rag/traducao/work/ocr-review-sample02-20261013.html).
São derivados locais com PNGs embutidos, texto escapado e CSP permitindo somente
imagens data:, sem scripts/conexão externa. SHA dos PNGs conferidos contra cada
manifest antes do export; isso não acrescenta aprovação. Pacotes completos:
[ZIP piloto1](../rag/traducao/work/ocr-review-sample01-20261013.zip) e
[piloto2](../rag/traducao/work/ocr-review-sample02-20261013.zip), com inventário
exato de 732/462 membros e CRC verificado. Não são versionados/publicados.

## Comandos e limites

Da raiz, os caminhos dos argumentos são relativos à etapa:

```sh
python3 -B rag/traducao/benchmarks/ocr_review_packet.py build \
  --source input/part1-pilot-pages-031-035.pdf \
  --source-sha256 7527e5bca0bb8dd7faa7e1f38d5a789169feabbeec9a97f50a32f67c8fda0868 \
  --output work/NOVO_PACOTE

python3 -B rag/traducao/benchmarks/ocr_review_packet.py verify \
  --output work/NOVO_PACOTE --manifest-sha256 DIGEST_REGISTRADO_SEPARADAMENTE
```

CLI do host de desenvolvimento; Tesseract não foi instalado nos jobs/imagem.
Nenhuma chamada de rede foi realizada; o helper não é sandbox de rede do host.
Sem novo motor/framework ou mudança de sandbox/política. Até8 páginas,
40MB/PDF, 4M pixels/página, 2048 linhas por configuração/página, TSV2MB,
manifest8MB, membro12MB e total200MB. Processos: CPU30s, memória768MiB,
timeout30s, arquivos24MB, dois threads OCR. São limites do helper no host,
sem benchmark/homologação de execução em job de 1GiB.

Saída deve ser novo diretório sob work/, fonte deve estar em input/, sem symlink
ou traversal. Falha/interrupção deixa pacote incompleto e não publicável como
concluído. Falha do processo preserva logs e status INCOMPLETE (logs acima8MB
são truncados e declarados). Não há overwrite/recuperação automática; retomar
exige nova tentativa em novo diretório, preservando a falha anterior.

Verificação exige digest do manifest recebido separadamente, compara conjunto
exato de arquivos, fonte/toolchain atuais, páginas físicas ordenadas, PPM→PNG
exato e TSV→linhas/crops recompostos. Não é autenticação da origem do digest.
Não cobre host malicioso/ABA ou alteração após a última leitura. HTML não executa
conteúdo do PDF: texto escapado, CSP sem scripts/formulários/conexão externa;
Markdown usa delimitador maior que qualquer sequência de backticks do texto.

## Fronteira do aceite e próxima ação

Schema é `ocr-review-packet-draft-v1`, diferente do contrato revisado aceito
pelo gate. Manifest mantém review PENDING e flags de aprovação/fidelidade/
transcrição/inventário visual completo/execução autenticada como false.
Consulta de integridade PASS não muda essas flags nem escreve em runs/control.
Todos os originais e arquivos dos pilotos anteriores permanecem históricos.

Próximo: referência independente competente usando páginas/crops, inventário
completo por bloco/célula/relação, glossário e referência bilíngue, decisão
localizada sobre a ambiguidade. Só então nova run conforme
[contrato OCR integrado](CONTRATO-OCR-IMPLEMENTADO.md). Não converter texto
automático ou marcação true em gold humano. Não inclui corpus ou certificação.

Resultados finais, hashes e preservação ficam no
[ledger](translation-verification-ocr-preparation-20261013.json).

Validação final: **331 testes passaram em 856,84s**, sem falhas/pulados,
`make check` incluindo Docker real, lint/tipos/formato/governança e L4 98/105
(93%). Helper, fora do alvo padrão de lint/tipos, passou também Ruff,
format-check e mypy explícitos. 42 testes novos passaram no root e na repetição
independente (1,89s no revisor); não somar repetições como novos casos.

Revisor técnico conferiu 1194 arquivos, PPM→PNG por pixels/CRC, 548 recortes,
556 PNGs embutidas nos HTMLs, texto escapado/CSP e inventário/conteúdo/CRC dos
ZIPs. Resultados independentes estão nas saídas das ferramentas da revisão,
sem arquivo adicional inventado. Views somente fonte foram verificadas no root.
Nenhum achado material técnico remanescente no escopo examinado. Gates/cores,
63 arquivos históricos e dois originais conferidos sem mudança; consultas
readonly continuam bloqueadas sem alterar estado. Score é infraestrutura;
não mede confiabilidade populacional, cegamento humano ou fidelidade semântica.
