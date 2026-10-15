# SPEC-MD-01 — exportação local de rascunhos

Estado: implementação operacional autorizada por “prosseguir”. Não altera política,
launcher, três papéis, contratos congelados ou estados de execuções históricas.
Referências: IG-02/04/05/06/08/09/10; [pesquisa](PDF-MARKDOWN-TRADUCAO-2026-10-15.md).

Missão: serializar uma referência bilíngue existente em Markdown pt-BR para
conferência. Entrada: JSON de rascunho, SHA-256 fornecido pelo chamador, dependências
e PNGs locais; hash independente do conjunto ordenado de dependências fixado pelo
coordenador. Produto: texto, assets originais, alinhamento e manifesto. Efeito:
escrita exclusiva em diretório novo de `rag/traducao/work/`; executor: helper no
host, sem rede e sem chamadas a tradutor. Não é integração ao gate de produção.

## Comportamentos verificáveis

- **MD-01, determinístico:** QUANDO o hash de entrada, dependência ou imagem
  divergir, ENTÃO recusar exportação antes de criar o destino, PORQUE o rascunho
  deve ser identificável. Verificado por mutações de texto, PNG e dependência.
- **MD-02, determinístico:** QUANDO houver IDs repetidos, relação desconhecida,
  texto ausente, tipo não suportado ou JSON ambíguo, ENTÃO recusar. Referência
  externa só pode ser uma fronteira explicitamente tipada `outside_sample_...`;
  deve aparecer como pendência, sem link fictício. Verificado por entradas inválidas.
- **MD-03, determinístico:** QUANDO exportar texto, ENTÃO preservar o conteúdo
  textual após parse pelo Pandoc, incluindo `–1`, `−1`, `-1`, `+1`, Unicode e
  caracteres de Markdown/HTML como dados. Apenas espaços de apresentação são
  normalizados. Verificado por AST real e mutações do arquivo exportado.
- **MD-04, determinístico:** QUANDO exportar figura, ENTÃO copiar a página PNG
  original, conferir hash e declarar seu escopo; não recortar coordenadas estimadas
  nem redesenhar curvas. Notas, rótulos, relações e metadados mantêm entradas
  próprias no alinhamento. Verificado por cinco figuras e hash de cada asset.
- **MD-05, determinístico:** QUANDO verificar o resultado, ENTÃO reconstruir a
  saída a partir da referência identificada externamente e comparar cada byte,
  arquivos esperados, hashes e AST. Alterar manifesto junto ao texto não basta
  para passar. Não sobrescrever diretório existente nem seguir symlinks.
- **MD-06, estrutural/semântico/humano:** QUANDO a exportação passar, ENTÃO
  registrar somente rascunho verificado tecnicamente. Não inferir fidelidade da
  tradução, aprovação humana, OCR gold ou corpus; essas revisões continuam
  pendentes. Campo de aprovação declarado não autentica uma pessoa.
- **MD-07, determinístico:** QUANDO houver tabela ou fórmula não representada
  neste perfil, ENTÃO bloquear explicitamente, sem achatamento automático.
  Tabelas mescladas e notação matemática estruturada requerem próximo adaptador
  e ensaios próprios. Texto que contém sinais ou barras continua texto literal.
- **MD-08, determinístico:** QUANDO o autor omitir uma extensão inteira, alterar
  fonte, página, bbox, nota ou associação, mesmo com novo hash de candidato,
  ENTÃO recusar por escopo externo ou vínculo com inventário. PORQUE o autor não
  escolhe sozinho quais fontes conferir. O coordenador fixa separadamente
  `sha256(encode(reference.inputs))`; o helper não aceita esse pin da resposta LLM.
  VERIFICADO POR: retirada integral de duas partes de nota, controles válidos de
  extensão, omissão de títulos e substituição pelo OCR defeituoso observado.

## Falhas e limites

Entradas limitadas em bytes, blocos e assets; PNG RGB8 não entrelaçado, com
CRC, stream e dimensões conferidos; outros perfis são recusados. Caminhos locais confinados, sem
symlinks. Pandoc recebe texto por stdin, sem filtros, HTML de entrada executável,
renderização remota ou acesso ao PDF. O helper não é uma sandbox do host nem
autentica quem fornece hashes. Um erro durante escrita deixa resultado incompleto
que não passa na verificação. Figuras mantêm inglês no raster; os rótulos traduzidos
são apresentados separadamente. Coordenadas estimadas continuam estimadas.
