# Preparação local de evidências OCR

ID OCR-PREP-001, versão 1.0.0, 2026-10-13. Autorização: “avançar”.
Missão: preparar material rastreável para T3 sem criar aprovação, migrar runs
ou selecionar significado por consenso. Complementa OCR-SOURCE-001, IG-04/06.

| BASpec | QUANDO → ENTÃO | Verificação prevista |
|---|---|---|
| PREP-01 | Fonte/path/hash inválido → recusar antes de OCR | traversal, symlink, hash divergente, controle válido |
| PREP-02 | PDF admitido → preservar página física/raster canônico144DPI | página vazia, dimensões, hashes, PNG lossless |
| PREP-03 | OCR → guardar TXT/TSV/logs e configurações, sem escolher gold | PSM3/6 da mesma família, raw imutável, divergência exposta |
| PREP-04 | TSV inválido → pacote sem marcador de conclusão | tipos/ranges/NaN/bbox/duplicatas/budgets |
| PREP-05 | Conteúdo hostil → apresentar como dados escapados | HTML sem scripts/URLs externas; Markdown fenced |
| PREP-06 | Publicação → apenas novo work/, sem controle de run | overwrite/traversal recusados; partial crash não verificável |
| PREP-07 | Consulta de integridade → exigir digest separado e conferir todos os arquivos | omissão/extra/tamper/replay de fonte ou toolchain |
| PREP-08 | Pacote concluído → continuar rascunho e sem prova semântica | review PENDING, flags false, schema não aceito pelo gate |

Plan: helper stdlib no host com Tesseract eng existente, duas configurações
PSM3/6, --dpi144, dois threads; ferramentas e traineddata pinados antes/depois.
Até 8 páginas, 40MB/PDF, 4M pixels/página, 2048 linhas/config/página, 200MB
de derivados por pacote. Subprocessos têm limites CPU30s/memória768MiB,
timeout30s e arquivos24MB. Recursos do host, não homologação de job/modelo.
Todos os artefatos e temporários configuráveis ficam sob work/. Publicação
terminal do manifesto só após conclusão; falha deixa diretório bloqueado para
consulta/overwrite. Host confiável, sem garantia de transação contra escritor
malicioso ou autenticação da execução/competência humana.

Tasks: implementar parser/PNG/apresentação/CLI → regressões adversariais →
gerar pacotes dos dois originais piloto → revisão independente de integridade
→ checagens e handoff. Linhas OCR são sugestões e podem omitir figuras, fórmulas,
notas ou misturar colunas. Examinar página inteira e redesenhar inventário é
obrigatório; ordem/consenso/confiança não demonstram completude ou significado.
Ambiguidade do piloto02 continua aberta. Nenhum insumo é promovido a gold.

Fechamento técnico PREP-01–08: helper/skill/pacotes implementados, 42 regressões
novas passaram; `make check` PASS331 testes, Docker real, lint/tipos/formato/
governança e L4 98/105. Revisor independente repetiu42 testes e conferiu1194
arquivos,548recortes e exports; sem achado material remanescente nesse escopo.
Helper passou lint/tipos/formato explícitos. Referência/humano/semântica seguem
pendentes. [Ledger](../../../docs/translation-verification-ocr-preparation-20261013.json).
