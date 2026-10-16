# Retomada da tradução

Documento: **Evidence-Based Technical Analysis**.
Idiomas confirmados: **inglês (`en`) → português do Brasil (`pt-BR`)**.

Saída de tradução requerida: **Markdown pt-BR**, com alinhamento estruturado e
assets preservados. Ver [capacidades, ferramentas e benchmark](PDF-MARKDOWN-TRADUCAO-2026-10-15.md).
[Exportador local de rascunho e controles de julgamento](MARKDOWN-E-JULGAMENTOS-2026-10-15.md)
implementados/validados; a integração de entrega Markdown ao launcher ainda está
pendente. A proteção de sinais já foi corrigida no gate de produção. Ler essa
atualização antes do handoff histórico, cujos registros foram preservados.

Esta pasta reúne os metadados e instruções da retomada no mesmo repositório.
O Git contém somente documentação/metadados nesta pasta. Para o trabalho em
nuvem, a organização recomendada mantém PDFs, modelos e evidências no snapshot
do ambiente, com controle de acesso separado do repositório público. Não há
autorização de publicação desses dados brutos no Git público.

## Começar por aqui

1. Ler a [preparação OCR atual](OCR-PROJECTION-2026-10-16.md) e conferir [documento.json](documento.json): partes disponíveis, hashes e ausências.
2. Ler a [atualização atual](MARKDOWN-E-JULGAMENTOS-2026-10-15.md), o
   [handoff histórico](../HANDOFF-PROXIMA-SESSAO-2026-10-15.md) e as
   [pendências atuais](pendencias.md).
3. Consultar o [manifesto do documento ativo](../../rag/traducao/documento-ativo.json).
   Se o arquivo estiver ausente em outro ambiente, restaurar o artefato indicado;
   os idiomas e o documento já foram informados pelo usuário.
4. Consultar [pacotes.json](pacotes.json) para hashes/tamanhos dos pacotes preparados.
   `local_verified_not_published_here` significa preparado/verificado localmente,
   sem conteúdo binário versionado nesta pasta ou upload confirmado desses dados.
5. Seguir o [procedimento entre sessões](../CONTINUIDADE-NUVEM-2026-10-15.md),
   preservando eventuais alterações T4 existentes em outro checkout.

## Reenvio dos seis PDFs em15/10/2026

Partes1/3/5/6 foram baixadas e são byte-idênticas às versões já disponíveis.
Partes2/4 foram mencionadas nos anexos, mas a ferramenta recusou a transferência
por excederem32MiB por arquivo; seu conteúdo não foi lido ou validado.
Essas partes precisam ser disponibilizadas em arquivos menores para ingresso
pelo mecanismo de anexos atual. O piloto atual usa recortes da parte1 e notas
provenientes da parte5; não confundir o escopo desse piloto com o livro integral.

Organização confirmada pelo usuário: documentação/metadados no Git público e
PDFs, traduções, evidências e modelos no snapshot do ambiente. O arquivo
`docs/Livros PDFs` foi removido por solicitação expressa; não é o local dos dados.
O envio de anexos não cria autorização de divulgação pública do seu conteúdo.
Nada nesta pasta aprova OCR/gold, referência bilíngue, piloto ou corpus.
