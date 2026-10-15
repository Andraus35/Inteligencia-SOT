# Plano técnico de SPEC-MD-01

1. Helper stdlib `scripts/translation_markdown.py`, comandos `export` e `verify`.
   Perfil de entrada `book-bilingual-reference-draft-v1`, idiomas en → pt-BR,
   estados de rascunho explícitos e tipos conhecidos do inventário atual.
2. Leitura limitada sem symlinks; JSON sem chaves duplicadas/NaN. Hash externo
   obrigatório; dependências diretas e PNGs validados antes da escrita.
   `--source-scope-sha256` fixa externamente o hash de `encode(reference.inputs)`;
   comparar ainda IDs, ordem, fonte, páginas, bbox e relações com os inventários.
   Extensão de notas/continuação é vinculada; não selecionar dependências por LLM.
3. Um título estável por bloco e conteúdo escapado; páginas originais como
   assets inteiros. Relações são links internos quando resolvidas; fronteiras
   externas ficam declaradas. Alinhamento conserva os campos do JSON de entrada.
4. Parse Pandoc com perfil `markdown-smart-implicit_figures+pipe_tables+raw_html+footnotes+tex_math_dollars`.
   Texto do alvo é um único parágrafo literal; comparar sua AST com o alvo,
   normalizando apenas espaços. Registrar versão e hash do binário usado.
5. Verificação reconstrói todos os bytes e confere inventário de arquivos.
   Alterações em texto, nota, relação, sinal, asset ou manifesto são recusadas.
6. Skill local do host adapta o procedimento Docling publicado na pesquisa,
   sem copiar permissões upstream ou adotar serviço remoto. Ensaio Docling em
   ambiente separado do runtime Marian, com dependências fixadas e rastreáveis.

Alternativas: Markdown livre por LLM não oferece reconstrução determinística;
LangChain/LangGraph não são necessários para serializar. O framework permanece
fora deste helper. Não trocar o runtime de tradução nem os validadores de produção.
