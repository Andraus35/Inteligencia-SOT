# Plano técnico de SPEC-OCR-PROJ-01

1. Compor somente páginas fonte selecionadas, mantendo mapa parte/página local,
   PDF original e hashes. Comparar rasters Poppler144DPI dos originais e composto.
2. Reconstituir inventário de126+11 elementos a partir dos dois arquivos fonte.
   Cinco figuras agregam44 rótulos; cinco legendas agregam números; nove
   marcadores são ocorrências incorporadas nos parágrafos. IDs canônicos persistem.
3. Autor interno mede/confere79 caixas contra11 páginas integrais. Auditor
   distinto examina a fonte e a proposta; não consulta tradução ou justificativas.
   Coordenador integra achados sem convertê-los em revisão humana.
4. `scripts/translation_ocr_projection.py` usa stdlib e os verificadores locais,
   sem alterar gates de produção. Reconstruir grupos/offsets/relações da fonte;
   rejeitar propostas com perda, duplicação, sobreposição ou página inválida.
5. Guardar PPM/crops lossless, TXT/TSV e execução Tesseract `eng`, PSM6, dois
   threads,144DPI. Observações brutas e transcrição candidata são campos distintos.
6. Manifesto pinado por hash externo, arquivo completo e verificação reprodutível
   de fonte/raster/crops. Preparação tem schema draft e revisão incompleta; o gate
   vigente deve recusá-la. Não inventar plano/run/aprovação para fazê-la passar.
7. Executar testes novos e regressões afetadas, além do make check exigido pela
   skill de qualidade. Preservar a tentativa preliminar se houver alteração de
   helper detectada pelos próprios hashes; validar a versão final estabilizada.
   Registrar contagens completas e limites sem confundir integridade com fidelidade.
