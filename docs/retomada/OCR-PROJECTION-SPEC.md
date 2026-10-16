# SPEC-OCR-PROJ-01 — preparação de regiões sem sobreposição

Estado: preparação operacional autorizada; política IG-01..10 inalterada.
Missão: preservar a fonte hierárquica e preparar uma projeção verificável para
revisão anterior a qualquer nova run. Não alterar o plano congelado histórico,
dispensar revisão competente ou aprovar transcrição/tradução.

Entradas: inventários fonte já identificados, PDF composto derivado dos originais,
mapa de páginas/raster, medições propostas por autor interno e hashes externos.
Saída: inventário candidato, 79 regiões/crops e observações OCR brutas, com
linhagem dos137 IDs. Efeito: somente diretório novo em `rag/traducao/work/`.
Executor: helper no host; Tesseract local, sem novo modelo, rede ou job lançado.
Falha: recusar/incompleto; nenhuma escrita em `runs/`, `input/` ou aprovações.

| BASpec / quando | Então / motivo | Verificado por |
|---|---|---|
| PROJ-01: fonte/seed/medição/hash divergente | Recusar antes de OCR; o autor não escolhe a fonte | Mutação de hash/path/arquivo e controle válido |
| PROJ-02: pai/filho compartilha região | Agrupar antes de nova run, com todos os IDs e transformação explícitos |137 IDs→79 primários+58 incorporados; perda/duplicação recusada |
| PROJ-03: rótulo de figura/número de legenda/marcador | Preservar texto/offset/glyph/relação na linhagem; não redesenhar curvas | Reconstrução literal de cada grupo; marcador simples versus sobrescrito declarado |
| PROJ-04: região fora de página/sobreposta/sem cobertura declarada | Bloquear construção, sem apertar bbox para mascarar perda | Casos negativos geométricos e inspeção independente contra página inteira |
| PROJ-05: fonte composta | Conferir raster de cada página contra PDF de origem, sem reamostragem |11 páginas, hashes/pixels e mapa parte/página local; física global desconhecida permanece desconhecida |
| PROJ-06: OCR automático diverge do texto fonte candidato | Conservar bruto e apontar divergência; não corrigir pelo consenso | TXT/TSV/config/binary/weights e registro da diferença |
| PROJ-07: conferir pacote salvo | Exigir hash externo do manifesto; comparar arquivos, fontes, ferramentas e crops | Tamper/omissão/extra/symlink/stale recusados |
| PROJ-08: preparação concluída | Manter review PENDING/flags false e schema draft recusado pelo gate vigente | Rejeição real do contrato rascunho; nenhum efeito em controle de run |

Determinístico: hashes, geometria, bytes, inventário e linhagem. Semântico:
completude visual, leitura, relações e significado. Humano: competência e aprovação.
Medição LLM por pixels não é OCR gold. Regiões de notas/página de continuação
têm conteúdo fora do escopo explicitamente excluído; não alegar tradução das11
páginas inteiras. Associações sem representação no gate v1 permanecem na fonte
e no sidecar; nenhum relacionamento é apagado para obter compatibilidade.

Agrupamento é candidato de preparação, anterior ao plano de uma futura run.
O launcher não foi ampliado para fundir/dividir blocos durante uma execução.
O contrato de produção continua exigindo referência revisada e todos os vínculos.
