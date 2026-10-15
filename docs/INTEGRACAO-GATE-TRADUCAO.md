# Gate integrado à tradução — 2026-10-11

Autorização nesta conversa: **“integrar e garantir”**. A integração operacional
fortalece os controles existentes, sem alterar a política 1.0.0, os papéis,
as duas correções por lote, a sandbox ou a aprovação separada do corpus.

O harness agora chama obrigatoriamente o gate de identidade do PDF na aprovação
real. Antes do avanço para o lote completo e da entrega, recalcula a prova sobre
os bytes atuais. A garantia demonstrada é o bloqueio das exigências verificáveis
abaixo. Não constitui garantia universal de fidelidade semântica da tradução.

## Condições obrigatórias

1. Nova execução vincula SHA-256 de harness, adaptador de produção e checker.
   Alteração bloqueia os efeitos; não há opção para desabilitar o gate.
2. Host confiável recebe digest do contrato por canal separado do candidato.
   Contrato fechado vincula run, lote, plano, idiomas, fonte, perfis de PDF,
   JSONs de referência e registro de revisão independente.
3. Antes de iniciar o candidato, o host verifica os PDFs de referência contra
   hashes e texto/raster por página e congela o contrato em `control/`. Jobs
   não podem editar essa área. Referência não muda durante correções.
4. Cada bloco fonte do lote deve constar no texto extraído do PDF original,
   com sua página física. Não basta cobrir páginas alvo ou citar uma âncora curta.
5. O PDF candidato atende todas as exigências de texto e raster em um mesmo
   perfil preautorizado. O JSON traduzido deve corresponder ao JSON revisado
   desse mesmo perfil; metadados corretos não escondem outro texto no PDF.
6. Auditoria contextual existente continua obrigatória, com cobertura integral,
   zero achados abertos e demais regras de gravidade. O hash do relatório lido
   é conferido novamente após calcular a prova: troca durante o gate bloqueia.
7. Evidências de artefato são aditivas por tentativa, sem sobrescrever a anterior.
   Relatórios salvos são recalculados e comparados canonicamente; `true`/`1`,
   extras falsos e replay de outro lote não são equivalentes.
8. Tradução, revisão, fonte, plano, contrato e engine são revalidados nos pontos
   de avanço. Falha de execução/parsing no gate reprova, sem aprovar por fallback
   ou consumir correções automaticamente.

## Operação do host

Todos os comandos abaixo partem de `rag/traducao/`. O
[template do contrato](../rag/traducao/templates/artifact-contract.json) é
intencionalmente incompleto e deve ser recusado. Nunca preencher evidências ou
checks com aprovação inventada. O modelo pode interpretar/traduzir livremente;
apenas variantes previamente revisadas são aceitas pelo perfil de identidade.

Após `init-run` e `freeze-plan`, preparar uma referência independente já revisada,
o JSON correspondente e contrato em `runs/<id>/coordenador/`. Cada página alvo
exige `exact_page_text` e `exact_page_raster`; em profiles-v2, `expected` mapeia
cada perfil ao texto normalizado ou digest PPM RGB a 144 dpi. `translations`
mapeia perfis à lista completa de blocos revisados. `reference_review` registra
revisor, fundamento e hashes dos PDFs efetivamente revisados. O host confere
esses PDFs, não deriva gold do candidato para fazê-lo passar.

```sh
python3 -B harness/harness.py freeze-artifact-contract \
  --run-id documento-001 --batch pilot \
  --contract runs/documento-001/coordenador/artifact-contract.json \
  --trusted-contract-sha256 DIGEST_RECEBIDO_DA_REFERENCIA_CONFIAVEL \
  --reference referencia-revisada=runs/documento-001/coordenador/reference.pdf
```

É um exemplo com placeholders, não uma aprovação executada. Para múltiplos
perfis, repetir `--reference`; não são permitidos perfis duplicados ou ausentes.
O contrato é congelado antes de criar o diretório do candidato. O mesmo processo
vale para `full`, depois do piloto aprovado e revalidado.

`launch`, `mark-translated`, `gate`, `correct` e `deliver` continuam com o fluxo
existente. `gate` inclui a prova calculada em seu resultado e no manifesto.
`verify-artifacts` permite consultar a conformidade atual sem mudar o estado:

```sh
python3 -B harness/harness.py verify-artifacts --run-id documento-001 --batch pilot
```

Saída 0 significa conformidade dos controles implementados; 1, bloqueio; 2,
erro da interface/controle. `passed=true` não prova equivalência semântica.

## Pilotos reais e vigência

[Verificação efetiva](translation-verification-production-integration.json):
os dois pilotos antigos foram consultados, e tentativas reais dos controles de
avanço/launcher/entrega foram bloqueadas. Hashes de todos os arquivos dos runs
e originais permaneceram iguais. `sample01` conserva `PILOT_ACCEPTED` como estado
histórico, mas **não tem aprovação vigente sob o novo gate**. `sample02` conserva
`PILOT_FAILED` e duas correções. Nenhum PDF foi retraduzido ou certificado.

Ambas as fontes recortadas retornam zero caracteres textuais no Poppler: são
scans. O gate não pode verificar seus blocos OCR como texto existente no PDF
original. Também não há referência bilíngue independente congelada nesses runs.
Os arquivos históricos não são migrados para inventar evidência.

Para este livro, o trabalho seguinte é um contrato de OCR revisado e vinculado
ao original e uma referência bilíngue competente, preservando ambiguidades.
Só então uma nova execução pode ser validada. O controle atual bloqueia enquanto
essas precondições não existirem; esta entrega não implantou uma prova de OCR.

## Validação e limites

Testes de integração exercitam aprovação/entrega bem-sucedida em PDFs sintéticos,
legado, contratos incompletos, cobertura, referência adulterada, JSON divergente,
oclusão/invisibilidade/pintura, mistura de perfis, replay, tipos JSON, mudança
do engine/revisão e timeout. Incluem a regressão do relatório trocado durante
o cálculo, reproduzida e conferida por auditor independente. A suíte completa
é executada por `make check`, incluindo Docker, lint/tipos/formato e governança.
Resultado final: **195 testes passaram, zero falhas e zero testes pulados**, com
Docker executado; lint, mypy (16 arquivos), formato e governança passaram.
Score estrutural L4 98/105 (93%), sem certificação da tradução. Auditor independente
verificou 36 cenários de integração. A primeira suíte teve três falhas na montagem
da fixture de perfis; corrigida a chave do gerador, sem alterar critérios, os
três casos passaram e toda a suíte foi repetida. Resultados no
[registro de validação](translation-verification-production-integration.json).

O host é a autoridade confiável: strings de revisor/digest não autenticam uma
pessoa, competência ou independência por si só. Revisão independente real é
uma precondição externa, não algo fabricado pelo checker. Igualdade com uma
referência errada reproduz o erro dela. O mecanismo não resolve ambiguidades.
Cobrir todos os blocos do inventário não prova que o inventário incluiu todo o
original; a revisão competente da cobertura contra o PDF continua necessária.

A identidade é estática Poppler a 144 dpi, com whitespace textual normalizado;
não prova diferenças significativas de espaços em código, renderização em
todo visualizador, ações/anexos ou segurança completa do PDF. Os dois binários
são pinados; bibliotecas/fontes também precisam de ambiente confiável. Esses
limites continuam registrados no relatório e não viram prova semântica.

Os 100% de estresse experimental anteriores continuam com seu escopo original.
A integração não os transforma em “98% de maturidade” da tradução real.
