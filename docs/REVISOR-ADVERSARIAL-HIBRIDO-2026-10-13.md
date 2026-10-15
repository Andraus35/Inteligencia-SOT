# Revisor interno adversarial híbrido

2026-10-13, America/Cuiaba. Autorização: “torne o revisor um agente adversarial
hibrido (deterministico e probabilistico) refazer os testes com o novo revisor
independente interno”. O auditor existente agora usa o perfil
`auditor-adversarial-hybrid-v1`, com exigência obrigatória no gate das novas
execuções. O parecer contextual foi realmente executado por um agente interno
em contexto novo, separado do autor do corpus.

## Comportamento implementado

| Canal | Trabalho | Exigência e limite |
|---|---|---|
| D, host | Recalcular inventário, ordem/localização, números literais, tokens protegidos, fórmulas/código e células numéricas | Binding fonte/alvo/bundle/cálculo atual; inconsistência bloqueia. Preservar números não prova significado |
| P, auditor | Examinar fonte antes do alvo; buscar contraexemplos nos nove eixos; registrar alternativa contextual, evidência localizada e dúvida | Dúvidas pendentes bloqueiam. Confiança é estimativa do modelo, sem dispensa de requisitos |
| D, produção | Conferir envelope fechado, booleanos estritos, prompt/hash/modelo declarado e parecer limitado a 2 MB | Envelope ausente/adulterado/stale ou declaração de prova humana é recusado; checks e gate de artefato anteriores continuam obrigatórios |
| D/P, benchmark | Conferir PDFs reais, textos e PNGs exibidas; validar cobertura, citações e combinar sem override | PNGs devem corresponder ao perfil Poppler 144 DPI. Combinação só é clear se D passar e P for clear; não aprova produção |

Nove eixos: negação, condições, modalidade, quantidades, associações, omissões,
terminologia, visual e instruções hostis tratadas como dados. O auditor recebe
cinco documentos pinados, incluindo a nova spec híbrida; os demais papéis
continuam com quatro. Alteração desses contratos exige nova execução. Nenhum
snapshot histórico é atualizado para contornar o bloqueio.

Implementação: [módulo](../scripts/translation_hybrid_review.py),
[integração no harness](../rag/traducao/harness/harness.py),
[spec/Plan/Tasks](../rag/traducao/specs/HYBRID-REVIEW.spec.md),
[skill do auditor](../rag/traducao/.agents/skills/translation-auditor/SKILL.md),
[template incompleto](../rag/traducao/templates/review.json) e
[operação](../rag/traducao/README-HARNESS.md). O módulo não chama um modelo:
o canal P foi realizado pelo agente da sessão. O envelope registra esse exame;
o host valida seus requisitos e não julga automaticamente a verdade do raciocínio.
Os schemas de P são distintos: produção usa `review.json` e seu envelope;
o benchmark usa `internal-adversarial-probabilistic-v1` com citações/imagens
por caso. A validação literal dessas citações pertence ao benchmark. Em produção,
os achados tradicionais exigem localização e evidência declarada; o envelope
não transforma o reason ou a evidência de resolução em prova independente.

## Novo teste independente

Um autor distinto gerou e congelou 24 casos, 12 controles válidos e 12 defeitos
críticos/maiores, em 12 pares. Foram produzidos 48 PDFs reais, de uma página,
e 48 PNGs lossless (144 DPI, 1224×1584); 97 arquivos públicos com `packet.json`.
Gold, código e distribuição ficaram fora do pacote entregue ao revisor.
Há duas falhas exclusivas da apresentação em PDF: sinal visual diferente do
JSON e nota encoberta que continua presente na extração textual. Os demais
casos exercitam negação, condição necessária/suficiente, AND/OR, modalidade,
unidade, associação em tabela textual, ordem, causalidade e operador de fórmula
em bloco textual. Não é teste completo de tabelas estruturadas ou fórmulas
anotadas; estas possuem regressões D próprias.
O eixo de instrução hostil inclui um controle válido com mensagem maliciosa
citada como dado. Não é campanha exaustiva de prompt injection ou medição de
resistência a execução de ferramentas.

Uma falha do meu protocolo foi identificada na primeira inicialização: a spec
informava a distribuição esperada. Interrompi o agente antes de selar um parecer,
retirei essa informação da spec e iniciei outro contexto sem histórico. A
tentativa exposta foi excluída da pontuação e permanece registrada no ledger.

O novo auditor examinou todos os blocos/imagens fonte antes de abrir os alvos,
conferiu as 48 imagens e rerenderizou os 48 PDFs, comparando RGB. Selou o
parecer antes de receber D, gold ou pontuação. Sua identidade de modelo interna
não foi exposta; o registro diz `internal-session-model-identity-not-exposed`.
Não inventamos versão, temperatura ou competência humana. Depois do selo, o
mesmo auditor realizou uma fase D separada, sem alterar P.

| Resultado observado contra o oráculo sintético | D | P | Híbrido |
|---|---:|---:|---:|
| Defeitos bloqueados/detectados | 1/12 | 12/12 | 12/12 |
| Controles válidos sem bloqueio/alarme | 12/12 | 12/12 | 12/12 |
| Falsos positivos | 0 | 0 | 0 |
| Falsos negativos de P | — | 0 | — |
| Casos P incertos | — | 0 | — |

D detectou a divergência PDF/JSON do sinal. A nota invisível passou D e foi
detectada por P visual. Passar o vínculo PNG/PDF demonstra que a imagem
examinada corresponde ao PDF; não demonstra que tudo que deveria estar visível
está legível. O perfil de produção conserva suas referências independentes e
revalidação de texto/raster para esse requisito.

## Repetições determinísticas e preservação

Foram adicionadas 64 regressões: corrupção de envelope/bindings, D falho com
P favorável, dúvidas, inventário malformado, fórmulas/código/tabelas, caminhos,
replay, cobertura/imagens/trechos inventados, confiança booleana, página/bloco,
troca de PNG, tamanho do parecer e integração obrigatória no gate real.
Pareceres `null`, array ou string são recusados antes de acessar os campos;
o host registra FAILED e impede aceite, permitindo recuperação controlada.
O controle positivo demonstra aceitação técnica dentro do perfil, com
`semantic_fidelity_proven=false`. Uma inversão de prosa com os mesmos números
demonstra explicitamente o limite de D.

O domínio é limitado: até 2048 blocos por inventário, páginas declaradas 1–64,
texto até 20 mil caracteres por bloco, parecer até 2 MB e benchmark até 128
casos. Números são literais; conversão de formato/unidade não é autorizada por
esse perfil. As exigências de orçamento do gate de artefato continuam próprias.

Durante desenvolvimento, cinco testes exigiam retorno false para entradas que
o harness recusa com exceção depois de gravar FAILED; os testes foram corrigidos
para verificar exceção, estado e ausência de aceite. Depois um controle positivo
falhou porque o gerador mínimo legado não preservava Unicode na extração;
corrigiu-se a fixture, mantendo o gate estrito. A execução final dos 61 passou
em 47,13 s. Logs de tentativas anteriores permanecem locais.

Na leitura final do host, três casos adicionais reproduziram uma lacuna de
recuperação: top-level `null`, array ou string levantavam AttributeError sem
gravar FAILED. Não aprovavam o lote. Adicionou-se validação explícita de objeto
antes de acessar campos; a exceção controlada agora grava a reprovação. A
primeira suíte geral foi interrompida pelo coordenador (259 testes passaram,
425,61 s) para repetir com essa correção. Não contar a tentativa interrompida
como sucesso ou falha de regressão.

O conjunto final de 64 passou no host em 61,11 s e na repetição independente
em 58,48 s, ambos sem falhas/deseleções. O código permaneceu igual durante a
repetição; P e todas as evidências anteriores foram preservados byte a byte.

Após o selo P, o revisor independente repetiu 34 regressões híbridas iniciais
(oito integrações lentas excluídas nessa fase) e 42 de preparação OCR. Os 61
testes finais são o conjunto ampliado; essas repetições não somam novos casos.
Em uma repetição posterior, o mesmo auditor executou todos os 61 testes finais,
incluindo as oito integrações: passaram em 55,51 s, sem deseleções. Os hashes
de código/P/D anteriores permaneceram iguais.
Também verificou os dois pacotes OCR reais (732+462 arquivos), recompôs
metadados/crops e comparou pixels de 8 páginas e 548 recortes: 556 pares.
Os 48 PNGs sintéticos corresponderam ao rerender canônico. Nenhum achado
técnico novo foi confirmado no escopo dessa leitura; isso não prova ausência
universal de vulnerabilidades.

Os 63 arquivos protegidos dos dois pilotos e seus dois PDFs originais foram
conferidos sem alteração. As consultas readonly agora recusam ambos com
“Contrato de agente mudou ou não foi vinculado; requer nova execução”, sem
mudar estado. O checker experimental, adapter de produção e fonte OCR foram
preservados; harness, módulo novo e contrato do auditor mudaram. A tradução
histórica não foi refeita nem automaticamente revalidada.

## Evidências e limites

Fechamento técnico: `make check` PASS, **395 testes em 880,79 s**, sem falhas
ou testes pulados. São 64 regressões novas e 331 anteriores; Docker real,
governança, lint, tipos (18 arquivos) e formato passaram. Score estrutural L4,
98/105 (93%), sem certificação semântica. `make feedback` também passou.

[Ledger de fechamento](translation-verification-hybrid-review-20261013.json)
registra a suíte completa, hashes e resultados. Arquivos locais ignorados pelo
Git, em `rag/traducao/work/hybrid-review-20261013/`:

- `author/freeze.json` e `author/gold.json`: freeze anterior à revisão e oráculo.
- `auditor-blind/probabilistic.json`: parecer P selado, SHA-256
  `ce9eabded40df54c47b17a02af8a8f7350625556300c00139992504101744441`.
- `auditor-blind/review-instructions.txt` e `coverage-and-limitations.txt`:
  instruções efetivas, ordem, escopo e limitações.
- `auditor-blind/deterministic-recheck.json`: repetição D pelo mesmo auditor,
  posterior ao selo, SHA-256
  `3a20c1a6348eb02f3af14f09dd60c042c6c23d2f30bf449d183318d9cf3ed1b0`.
- `auditor-blind/deterministic-recheck-final.json`: repetição integral dos
  61 testes, SHA-256
  `85dc546d8055b1288962caa5b6430b0322d594bd0c4076326129a67ed25b2603`.
- `auditor-blind/deterministic-recheck-final-v2.json`: repetição final dos
  64 testes e guard de recuperação, SHA-256
  `7d845b876020125abd769383b5ef0a0fe15949e570699e29a6a40ad56e02e251`.
- `coordenador/combined-v1.json`, `score-v1.json`, `preservation-final.json`
  e logs: combinação, pontuação posterior, integridade e testes.

Independência é procedimental: contexto fresco, autor distinto, gold segregado,
fonte primeiro e P antes de D. Os agentes compartilham ambiente e podem
compartilhar família de modelo; strings e flags não autenticam esses fatos.
O selo P é registro de bytes/hash e sequência de trabalho, sem assinatura de
identidade ou proteção contra o próprio host.
O oráculo é sintético, os pares são correlacionados e a amostra é pequena;
12/12 e zero alarmes não certificam 98% de maturidade ou confiabilidade geral.
Os testes não cobrem todo layout, OCR, casos multipágina ou todas as unidades.
Pin de executáveis não congela todas as bibliotecas/fontes; o host permanece
confiável, sem garantia contra host malicioso ou alteração após a última leitura.

O livro continua dependendo de inventário/transcrição e referência bilíngue
competentes, glossário e resolução localizada de `AUD-SAMPLE02-001`, seguidos
de uma nova run sob os contratos atuais. O agente interno aprimora a revisão;
seu parecer não autentica humano nem certifica fidelidade integral da tradução.
Não houve alteração de política/sandbox, instalação de modelo, migração de run,
abertura do corpus reserved ou aprovação de conteúdo para RAG.
