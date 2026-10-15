# Fonte OCR revisada — Spec

ID OCR-SOURCE-001, versão 1.0.0, 2026-10-11. Estado: implementado e validado no
domínio de identidade declarado. Autorização: “prosseguir”, após a pesquisa.
Origem: [BENCH-TR-OCR-003](BENCHMARK-OCR-PROVENIENCIA.md), IG-03/04/05 e regras
vigentes de tradução. Não altera política, permissões, papéis ou limites.

## Missão e fronteira

Verificar identidade e cobertura de uma transcrição revisada ligada a scan
original. O host continua confiável: digest de aprovação recebido separadamente
é autorização externa assumida pelo host, não autenticação humana implementada.
O validador não demonstra que reviewer examinou crops, que OCR foi executado
com os pesos declarados, nem que o inventário humano é completo na imagem.
Esses limites serão explícitos nos relatórios; sem referência competente não
há afirmação de correção da transcrição/semântica.

O contrato cobre todos os blocos do plano, inclusive fora do piloto, sem
exclusão/fusão/divisão. V1: região retangular em pixels do raster RGB144DPI,
uma região por bloco, regiões não sobrepostas, células retangulares para tabela,
relações declaradas e ordem do inventário. Polígonos, skew/dewarp e mudanças de
coordenadas não são aceitos como se suportados; exigem versão futura.

## Comportamentos atômicos e cenários

| ID | QUANDO → ENTÃO | PORQUE / referência | VERIFICADO POR (planejado antes da implementação) |
|---|---|---|---|
| OCR-01 | Fonte/hash/runtime/DPI não correspondem → bloquear | IG-04, identidade do original | Troca de PDF/binário/DPI; controle scan válido |
| OCR-02 | Página/raster diverge → bloquear | IG-04, vínculo físico | Página faltante/trocada/dimensão/hash divergente; página vazia explicitamente inventariada |
| OCR-03 | Região/crop é inválido → bloquear | IG-04/05, evidência localizada | Bool/int, bbox vazio/fora/overlap/crop trocado; bbox válido |
| OCR-04 | Inventário/texto/bloco diverge do plano → bloquear | TRA-01/02 | ID omitido/extra/duplicado, texto/número/tipo/página/ordem alterados |
| OCR-05 | Observação OCR bruta diverge de digest/geometry/engine → bloquear | IG-04, transformação rastreável | Raw editado/extra/missing/página/crop/engine errado; correção literal com motivo explícito |
| OCR-06 | Célula/aresta declarada é inválida → bloquear | IG-05, relações preservadas | Célula ausente/trocada/fora/overlap, alvo inexistente, ciclo, continuação retrocedendo |
| OCR-07 | Review não é independente/completo ou há ambiguidade → bloquear | AUD-03, TRA-04 | Campo falso, numérico em vez de bool, ilegibilidade pendente; aprovação externa confiável de fixture |
| OCR-08 | Freeze ocorre após candidato ou freeze de referência controlados, ou muda durante correção → recusar | COM-01/04, referência anterior | Freeze tarde/repetido/race; fonte e plano estáveis antes da publicação |
| OCR-09 | Prova scan aprovada é usada → manter original e vincular contrato de destino à prova | IG-04, gate de artefato | Fonte scan sem v2/prova recusada; texto nativo v1 preservado; referência/PDF/JSON mesmo perfil |
| OCR-10 | Avanço/entrega/revalidação → recalcular contra bytes congelados atuais | IG-03/04, AUD-02 | Raw/review/crop/contrato/prova alterados após aceite; nenhuma migração de run legada |

## Efeito e interfaces

CAPABILITY: host `freeze-source-ocr`. EFFECT: publicação exclusiva/aditiva de
contrato revisado e observações brutas no controle da run. PRECOND: engine e
plano pinados, state PLANNED, freeze de referência e candidato controlados ainda ausentes, digest externo
válido, fonte original intacta, contrato completo e review independente.
POSTCOND: manifesto vincula hashes; nova tentativa não substitui a anterior.
POLICY: IG1.0.0 e política de tradução vigente. LEVEL: D/E2, sem E3 de identidade
humana. FAILURE: recusa sem avanço; publicação incompleta é órfão bloqueado,
nunca sucesso; novos arquivos históricos não são sobrescritos automaticamente.
Não se demonstra cronologia de referências criadas fora desse fluxo.
EVIDENCE: testes positivos/negativos/races, hashes e relatórios locais.

Contrato `translation-ocr-source-v1`: run/plano/fonte/idioma, runtime Poppler,
DPI144, todas as páginas com hash/dimensões/IDs, regiões com bloco/página/tipo,
bbox/crop/texto/hash do bloco, ID da observação OCR, motivo de correção,
células/arestas, SHA do output bruto, engine/weights/config e review completo.
Observação `translation-ocr-observation-v1`: fonte, engine e regiões brutas.
Schemas fechados, byte/contagem limitados, NaN/duplicatas/tipos errados recusados.

Contrato de destino v2 adiciona `source_ocr_sha256`; o v1 continua exigindo texto
nativo do original. Não fornecer source_pages arbitrários ao checker antigo.
Checker experimental congelado permanece intacto; caminho scan usa somente
regiões verificadas e obrigações reais do PDF alvo, com perfil global coerente.
Referência bilíngue/review/JSON/PDF do destino continuam obrigatórios.

## Plan e tarefas

Plan: `scripts/translation_ocr_source.py` usa somente stdlib e Poppler existente,
render bounded de bytes do original, PPM RGB/crops canônicos e matching exato;
adapter de produção carrega módulo atual por bytes; harness inclui módulo no
pin do engine, congela dois arquivos readonly e revalida em todos os efeitos.
Runtime pin limita-se a executáveis Poppler: bibliotecas/fontes/imagem completas
permanecem pendentes. OCR raw pinado é observação, não atestação de execução.
Nenhum modelo/dependência nova, rede ou ampliação do launcher.

Tasks: escrever módulo → testes de schema/raster/crop/inventário/células/review
→ integração scan/v1/advance/late freeze → revisão independente adversarial
→ `make check` real → ledger/handoff. Implementação só é declarada concluída
depois dos resultados; gold sintético não resolve o livro/piloto02.

Fechamento: módulo/adapter/harness integrados; 94 testes OCR novos e 195
regressões anteriores passaram em `make check` (289, zero falhas/pulados),
incluindo Docker real, lint/tipos/formato/governança. Revisão independente
executou 18 repetições de casos, todas passando; correções de serialização
bruta e troca pós-cálculo incorporadas. Preservação dos históricos, tentativa
preliminar com fixture defeituosa e limites estão no
[ledger](../../../docs/translation-verification-ocr-source.json) e
[operação](../../../docs/CONTRATO-OCR-IMPLEMENTADO.md). Tasks técnicas fechadas;
referência competente/ambiguidades e comparativo de motores continuam abertos.
