# Contrato OCR integrado ao gate de tradução

Data 2026-10-11. Autorização: “prosseguir” após o relatório de pesquisa e a
prioridade de implementar fonte OCR rastreável. Spec/Plan/Tasks:
[OCR-SOURCE-001](../rag/traducao/specs/OCR-SOURCE.spec.md).

O host agora pode congelar uma transcrição revisada ligada ao **PDF original**,
sem substituir o scan por um PDF OCR derivado ou apresentar OCR como texto nativo.
O caminho novo verifica páginas, pixels, crops, blocos, células, relações e
observações brutas antes da referência de destino. O PDF traduzido continua
sujeito a texto/raster reais e perfil global aprovado. Não há aprovação real
do livro nesta entrega.

## Implementação e domínio

- [Validator OCR](../scripts/translation_ocr_source.py): schemas fechados,
  duplicatas/NaN/tipos errados/budgets recusados; original, plano, idioma,
  Poppler e DPI144 vinculados; todas as páginas físicas, inclusive vazias,
  todas as regiões/blocos e todas as células do plano.
- [Adapter](../scripts/translation_production_gate.py): contrato de produção
  v2 exige o hash do contrato OCR congelado. Fonte é verificada por regiões,
  incluindo texto exato de cada bloco e hash de sua estrutura completa. As
  âncoras precisam existir dentro de uma região verificada da página correta.
  V1 conserva exigência de texto nativo; nenhum fallback silencioso para scans.
- [Harness](../rag/traducao/harness/harness.py): `freeze-source-ocr`, consulta
  `verify-source-ocr`, pin do novo módulo no engine, publicação exclusiva de
  bytes originais, hashes de contrato/raw, rechecagem em aprovação, avanço,
  correção, launcher e entrega. Referência OCR não troca durante correções.
- [Regressões](../tests/test_translation_ocr_source.py): fixtures de PDF scan
  reais geradas localmente, sem camada textual, incluindo página vazia; esquema,
  raster/crop, região/célula, ordem/arestas, revisão, alterações após freeze,
  races, crash parcial, profiles-v2 e discrepâncias no PDF/JSON.

V1 OCR suporta 1–64 páginas, até 40MB do original, contrato de até 1MB,
observação bruta de até 2MB, até 512 regiões e 2.048 células. Raster RGB PPM
até 4M pixels/página, executáveis fixos `/usr/bin/pdftotext` e
`/usr/bin/pdftoppm`; subprocessos têm os limites existentes de memória,
CPU, arquivos e timeout. Sem Pillow, modelo novo ou instalação adicional.

Regiões são retângulos inteiros em **pixels do raster canônico**, sem overlap
positivo; bordas podem se tocar. Crop é PPM com cabeçalho canônico que inclui
dimensões e pixels RGB exatos. Não aceitar coordenadas do smoke inclinado/
reduzido como se fossem gold. Polígonos, conversão de coordenadas para pontos
PDF e dewarp/skew externos não estão implementados neste contrato.

Células estão dentro de sua região, são únicas e correspondem à matriz do plano
em linha/coluna/texto. Arestas note/caption/continuation têm alvo existente,
sem duplicata/self/ciclo; continuação aponta a bloco anterior no inventário e
não a página futura. Verdade dessas associações depende da revisão da referência.

Observação OCR bruta contém fonte, engine/weights/config e IDs/páginas/bboxes/
texto. Cada observação aparece uma única vez no contrato; não sobra observação
sem bloco. Texto bruto divergente ou vazio pode ser corrigido pela referência
independente, com motivo explícito; transcrição aprovada vazia é inválida.
Não transformar região realmente ilegível em texto inventado: revisão com
ambiguidade não resolvida bloqueia. O validador verifica declarações/identidade,
não descobre automaticamente ilegibilidade na imagem.

## Como operar em uma nova execução

Exemplos com placeholders; não são instrução de iniciar o livro sem insumos.
O coordenador prepara plano/glossário/inventário e congela o plano normalmente.
Depois prepara contrato revisado e observação OCR bruta em sua área. Review
lista IDs exatos de blocos/células, cobre raster/transcrição/inventário/relações
e ambiguidades resolvidas. Um valor `true` autodeclarado não autentica a pessoa.

```sh
python3 -B rag/traducao/harness/harness.py freeze-source-ocr \
  --run-id NOVA_RUN \
  --contract runs/NOVA_RUN/coordenador/source-ocr.json \
  --observations runs/NOVA_RUN/coordenador/observations.json \
  --trusted-contract-sha256 DIGEST_APROVADO_EXTERNAMENTE

python3 -B rag/traducao/harness/harness.py verify-source-ocr --run-id NOVA_RUN
```

Caminhos são relativos à etapa. Freeze exige PLANNED, nenhum contrato de
destino congelado e nenhum diretório candidato. Não demonstra cronologia de
referências preparadas externamente ou fora do fluxo controlado. Arquivos
congelados ficam no controle readonly dos jobs; host continua confiável.

Fonte v2 de destino acrescenta `source_ocr_sha256` com o SHA do arquivo realmente
congelado. Os demais campos/obrigações/perfis/review bilíngue seguem a
[integração anterior](INTEGRACAO-GATE-TRADUCAO.md). Executar
`freeze-artifact-contract` com referência independente antes do candidato.
Depois, tradução/auditoria/gate e até duas correções por lote seguem o fluxo atual.
O contexto de job fornece caminhos e hashes da fonte OCR, sem alterar montagens.

Dois arquivos OCR são publicados separadamente, com bytes exatos, fsync e link
exclusivo. Se houver crash parcial, fica órfão bloqueado e o manifesto não
concede aprovação; não há recuperação automática nem overwrite do histórico.
O gate recalcula evidência antes do aceite e rechecagens rejeitam trocas
visíveis após o cálculo. Não há transação global ou defesa contra host malicioso,
troca ABA transitória de bibliotecas/runtime ou escrita depois da última checagem.

## Fronteira de confiança e bloqueios reais

`passed=true` em `verify-source-ocr` significa identidade da cadeia e cobertura
do **inventário declarado/revisado**. Não significa OCR verdadeiro, inventário
visualmente completo ou tradução fiel. Digest externo é assumido confiável no
host; keyring/assinatura/revogação e competência humana não estão implementados.
Engine/weights/config são metadados da observação pinada, não atestação da
execução do OCR. Bibliotecas, fontes e imagem completa não estão congeladas.

Relatórios preservam `transcription_accuracy_proven=false`,
`reviewer_authenticated=false`, `ocr_execution_authenticated=false` e
`semantic_fidelity_proven=false`. Requisito `semantic_equivalence` permanece
UNPROVEN/BLOCKED. PDF-A, segurança universal de PDF, scene graph e prova lógica
geral não foram adicionados. Checker experimental e corpus reservado preservados.

O código de produção mudou: execuções antigas exigem **nova run**, sem migração,
relabeling ou atualização retroativa de aprovação. Pilotos reais permanecem
históricos e seus arquivos/originais são preservados. Para o livro ainda faltam
referência OCR competente, inventário revisado independente, referência bilíngue
e resolução da ambiguidade material do piloto02. Nenhum PDF foi retraduzido ou
enviado a terceiros nesta entrega.

## Validação

`make check` PASS: **289 testes passaram em 647,19s**, zero falhas/pulados;
94 testes novos de OCR/scan e 195 regressões anteriores. Docker real verificou
escritas/rede bloqueadas e limpeza por timeout. Lint, tipos (17 arquivos),
formato, governança e score L4 98/105 (93%) passaram. Esse score mede
infraestrutura, sem medir maturidade global ou qualidade da tradução.

[Ledger](translation-verification-ocr-source.json) registra hashes, consultas
readonly e preservação dos 63 arquivos históricos e dos dois originais. Uma
rodada preliminar parou após 56 passes e uma falha de preparação da fixture:
helper recebeu argumento `batch` que não admite. Corrigido apenas o teste;
a suíte final acima passou. Não omitir essa tentativa no histórico da avaliação.

Revisão independente identificou e verificou correção de serialização dos
bytes brutos e rechecagem pós-cálculo em efeitos já aceitos. O revisor executou
18 testes, todos passando; são repetições de casos da suíte, não exemplos
independentes adicionais. Gold dos testes é sintético; nenhuma aprovação humana
foi inventada. Competição entre motores OCR e homologação documental permanecem
pendentes conforme o roadmap.
