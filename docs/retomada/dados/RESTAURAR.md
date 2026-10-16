# Retomada T3 no repositório existente e privado

Destino: Andraus35/Inteligencia-SOT. O GitHub confirmou private=true em16/10/2026.
Não usar Inteligencia-SOT-dados: nenhum repositório novo é necessário.
Documento: Evidence-Based Technical Analysis; inglês → português do Brasil.

Esta Release transporta os insumos existentes. Fonte, OCR, referência e glossário
continuam candidatos; não há novo piloto, gold ou aprovação de regras críticas.
Nenhum revisor humano foi designado. A especialização de auditor bilíngue técnico
foi solicitada e permanece PAUSADA/PENDENTE no handoff da sessão de origem.

## Arquivos

- fontes-pdf-20261016.tar.gz: seis PDFs disponíveis, incluindo partes1/3/5/6 e
  dois recortes dos pilotos. Partes2/4 ainda ausentes.
- ocr-referencia-t3-20261016.tar.gz: caminhos originais de OCR package-v1,
  book-block-validation-20261014, pacote consolidado v2 e provas selecionadas.
  Test scratch/symlinks/bytecode foram excluídos e estão listados no inventário.
- t3-review-ready-20261016-v2.zip: versão compacta para leitura humana; não
  restaura sozinha todos os caminhos/dados dos dois pacotes anteriores.
- contexto-documental-origem-20261016.tar.gz: cópia dos seis documentos locais
  da origem. Extrai sob contexto-documental-origem/, para comparação/integração
  manual, sem substituir docs ou masters do checkout de destino.
- inventario.json e SHA256SUMS: conferência por arquivo e por pacote.

## Restaurar com segurança

No checkout existente do repositório, preservar git status e arquivos locais.
Baixar os assets desta Release por GitHub autenticado ou gh release download.
Não inferir token ausente por variável vazia: usar autenticação existente.

1. Conferir privacidade do repositório antes de baixar/reenviar conteúdo.
2. Executar sha256sum -c SHA256SUMS no diretório de download.
3. Inspecionar tar -tzf para os três tar.gz. Extrair em diretório NOVO de staging
   fora do checkout com tar --keep-old-files --no-same-owner --no-same-permissions.
4. Conferir TODOS os arquivos usando inventario.json: paths são relativos ao
   staging. Recusar caminhos absolutos/.., duplicatas, symlinks e hash divergente.
5. Comparar cada caminho com o checkout de destino: se já existe e tem mesmo
   SHA, preservar; se SHA difere, NÃO substituir. Registrar conflito e integrar
   explicitamente. Só copiar arquivos ausentes depois de verificar os hashes.
6. Os documentos sob contexto-documental-origem/ são cópias para revisão do diff;
   não copiar sobre a governança atual automaticamente. O main remoto avançou
   desde o commit local da origem; esta Release não faz merge/reset/force-push.
7. Usar o helper de verificação DO CHECKOUT REVISADO para o pacote OCR:

python3 -B scripts/translation_ocr_projection.py verify \
  --output rag/traducao/work/ocr-region-projection-20261015/package-v1 \
  --manifest-sha256 32ce4bcc63793831fdf18669ad89a18785935e602942e32135394fd70328ebcf

O helper pode recusar ferramenta alterada: preservar dados/histórico e registrar
incompatibilidade; não editar hashes antigos para ocultar o drift.

## Entrada da revisão e hashes externos conhecidos

rag/traducao/work/t3-review-ready-20261016-v2/INICIAR-AQUI.md
OCR manifest:32ce4bcc63793831fdf18669ad89a18785935e602942e32135394fd70328ebcf
Referência tradutor/bilingual-reference-revision1.json:
7b143369fc6e27e7fa5f837dc490e77bec470d6675384d4b9a82a6f7d3bb4e74
Glossário tradutor/glossary-candidate.json:
5f7edd4d26e95ee23912b1729768ea5ab23bd9e7e0a88e68961e12d677b3a686
V2 manifest:026c380c0c063dde6804aef6ade05b633e25fe58530025e3680fd82b6614d944

O arquivo documento-ativo.json e os masters históricos foram preservados byte a
byte. Seus campos antigos sobre repo público/Inteligencia-SOT-dados são históricos;
o destino atual é esta Release privada no MESMO Inteligencia-SOT. Copiar o pacote
não aprova OCR, ordem editorial, glossário, referência, piloto ou corpus. Modelos,
venvs, Docker e a totalidade dos históricos NÃO estão neste transporte T3.
