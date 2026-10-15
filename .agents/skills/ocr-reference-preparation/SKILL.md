---
name: ocr-reference-preparation
description: Preparar localmente evidências OCR rastreáveis para revisão de scans autorizados, mantendo transcrição automática como rascunho sem aprovação.
---

# Preparação de referência OCR

1. Cumprir entrada geral/local e procedimento do coordenador. Fonte/idiomas
   reais devem existir; ler [spec](../../../rag/traducao/specs/OCR-PREPARATION.spec.md)
   e [operação](../../../docs/PREPARACAO-OCR-PILOTOS-2026-10-13.md).
2. No host autorizado, conferir SHA do original em input/. Usar helper
   `rag/traducao/benchmarks/ocr_review_packet.py build` com SHA e diretório
   novo em work/. Não instalar Tesseract no job nem ampliar rede/montagens.
3. Guardar digest do manifest separado e consultar `verify`. Falha deixa pacote
   bloqueado; não sobrescrever histórico nem conferir pacote incompleto como PASS.
4. Para gold independente, usar versão somente fonte, sem consultar candidato
   OCR/tradução antes de transcrever e selar o inventário. As versões com sugestões
   são para comparação posterior; o helper não autentica cegamento/competência.
   HTML/Markdown são derivados de leitura. Examinar imagem inteira e crops;
   linhas/ordem/confiança/consenso não são gold nem inventário visual completo.
   Manter TXT/TSV/logs e distinção dos PSM3/6 da mesma família.
5. Registrar interpretação LLM como achado/sugestão, nunca revisão humana.
   Não inventar texto ilegível, escolher silenciosamente uma leitura ou baixar
   gravidade de ambiguidade. Localizar decisão necessária por página/hash/crop.
6. Encaminhar referência competente e inventário por bloco/célula/relação.
   Pacote tem review PENDING, schema incompatível com referência revisada e
   flags false. Não preencher aprovação sem evidência nem congelar o próprio
   candidato como referência. Nova run continua exigindo contrato OCR revisado,
   glossário/ref. bilíngue e ambiguidades resolvidas no gate vigente.
7. Entregar relatório de geração/integridade/pendências; preservar PDFs/runs.
   Sem transmissão externa, tradução nova, publicação ou inclusão no corpus.
