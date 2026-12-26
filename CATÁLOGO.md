# Catálogo e timeline — Inteligência SOT

Atualização: 2026-10-16, America/Cuiaba. Este é o handoff de sessão; ler junto ao
[ROADMAP.md](ROADMAP.md), à política vigente e à matriz. Não concede aprovação,
não substitui evidência nem traz cópias de PDFs/dados privados.

## Onde estamos

**26/12 — passagem de sessão por contexto.** Hook consultivo aos 55% em
`.claude/settings.json`, com [limites e regra de alteração segura](docs/CONTEXTO-OPERACAO.md).
Mudanças dependentes passam por `scripts/safe_change.py`, que
reverte os dois casos que travaram sessões. Verificado com transcript sintético; o disparo real na janela cheia não foi
observado. Próxima ação: [pendências do handoff](docs/HANDOFF-ATUAL.md).

Índice de retomada no mesmo repositório: [docs/retomada/](docs/retomada/README.md).
Reenvio de15/10: partes1/3/5/6 verificadas, idênticas às fontes existentes;
partes2/4 excedem32MiB e não foram transferidas. Esta pasta publica só metadados;
PDFs, evidências e modelos continuam no ambiente, sem divulgação pública autorizada.

Continuidade entre ambientes: [documento ativo](rag/traducao/documento-ativo.json),
**inglês → português do Brasil**, e [diagnóstico/procedimento](docs/CONTINUIDADE-NUVEM-2026-10-15.md).
PDF ausente em clone é pendência de restauração; não reiniciar a coleta dos idiomas.

**Retomada atual: T3, preparação do novo piloto ainda bloqueada.** Ler primeiro a
[preparação OCR atual](docs/retomada/OCR-PROJECTION-2026-10-16.md), seguida da
[atualização de Markdown/controles](docs/retomada/MARKDOWN-E-JULGAMENTOS-2026-10-15.md);
o [handoff histórico](docs/HANDOFF-PROXIMA-SESSAO-2026-10-15.md) conserva
pendências P1–P6, critérios de fechamento, arquivos e cuidados de preservação.
A redação sobre volatilidade já foi escolhida e aplicada à nova referência;
proteção de sinais já corrigida no gate de produção; faltam contrato OCR revisado e
referência/glossário competentes aprovados. Nenhum piloto novo aprovado.

**Histórico dos pilotos preservado:**

**Etapa 1: piloto01 com aceite histórico; piloto02 bloqueado; avaliação adversarial executada.**
Governança e harness implantados; motor Marian offline preparado. Parte1 tem
OCR de100páginas, sem tradução integral. Piloto01: PDF31–35/34blocos pós-editados;
piloto02: PDF36–38/19blocos, ambiguidade material da fonte marcada e aberta.
Conferência especializada e desafio inicial de40cenários testados; auditor
apresentou um falso positivo visual. Matriz ampliada:48casos novos,36avaliados
e12reservados; auditor final18/18erros,zero falsos positivos na amostra, com
exposição parcial anterior declarada. Tradução completa, validação humana e corpus pendentes.

Atualização operacional: o [auditor adversarial híbrido](docs/REVISOR-ADVERSARIAL-HIBRIDO-2026-10-13.md)
agora é obrigatório em novas runs. Novo contexto independente detectou12/12
defeitos com0FP em24 casos sintéticos de outro autor, com P selado antes de
D/gold. Uma inicialização exposta à distribuição foi interrompida e excluída.
As 64 regressões novas e a suíte completa de395 testes passaram com Docker;
fechamento e hashes no ledger do relatório.
Os dois pilotos históricos permanecem intactos e não avançam com contratos
antigos. O resultado não certifica fidelidade integral nem aprovação humana.

[Auditoria atual de maturidade](docs/AUDITORIA-MATURIDADE-2026-10-14.md):
**NOT_QUALIFIED** para o perfil local de 98%. Avaliador autônomo permanente,
snapshot fora do candidato e skill especializada implementados; 51 testes novos
e revisão independente final passaram. Suíte geral:446 testes aprovados com
Docker; L4 estrutural98/105 (93%), sem certificação linguística. Os 24 casos
sintéticos têm TP12/TN12/FP0/FN0, mas amostra, gold e proveniência não sustentam
98%. WMT24++ en-pt_BR recebeu depois diagnóstico público do baseline Marian;
a cadeia LLM completa, MQM humano, holdout e resolução do piloto02 seguem pendentes.

## Timeline e entregas

Auditoria de15/10, America/Cuiaba: [leitura e continuidade](docs/AUDITORIA-LEITURA-CONTINUIDADE-2026-10-15.md).
Trinta testes existentes e21 sondagens controladas: hashes gerais/specs bloqueiam
alterações, mas roadmap/handoff/atomic-spec não estão vinculados à run e quatro
instruções locais podem mudar na mesma execução. Sem gate transversal de leitura
ou atualização por diff. Corrigidos os próximos passos antigos abaixo; launcher,
política, AGENTS e handoff histórico preservados. Fechar os gaps exige mecanismo
no executor; o relatório não declara essa implementação concluída.

Atualização de16/10UTC: projeção fonte137 IDs→79 regiões/58 incorporados,
11 painéis com raster idêntico aos originais e medições revisadas por auditor
interno independente.51 caixas ajustadas; quatro cabeçalhos antes vazios.
Continuações ambíguas agora recusadas no novo helper, com três ataques
independentes repetidos. Pacote real reconstruído e contrato draft recusado pelo
gate vigente.50 OCRs coincidem após espaços;29 divergem. Revisão competente,
gold, referência/glossário e novo piloto continuam pendentes; detalhes no relatório.
Os79 grupos/137 IDs receberam diagnóstico textual interno, sem discrepância
material candidata observada; raw OCR tem20 defeitos observados.52 testes novos
e888 na rodada final completa passaram com Docker; Eval A zeroBROKEN, L4 98/105.

Atualização de15/10: [Markdown e controles de julgamento](docs/retomada/MARKDOWN-E-JULGAMENTOS-2026-10-15.md).
Exportador/skill local de rascunho,137 IDs/132 textos/5 figuras, escopo de fontes
pinado independentemente e AST Pandoc. Sinais corrigidos no harness/híbrido;
14 mutações do material de desenvolvimento recusadas sem suplemento de tokens.
262 testes dedicados; auditor LLM textual novo TP11/TN9/FP0/FN0 em20 sintéticos,
sem gold MQM humano ou qualificação. Docling isolado converteu quatro páginas,
mas apresentou omissões; duas substituições controladas bloqueadas. Resultado
da suíte completa consta no ledger da entrega. Nova produção ainda exige OCR,
referência/glossário e plano competentes. Histórico abaixo conserva seus limites.

| Data | Marco observado | Entrega / evidência | Limitação |
|---|---|---|---|
| 2026-10-14 | Pré-registro dos diagnósticos automatizado | [Preflight e stress](docs/PREFLIGHT-TRADUCAO-2026-10-14.md); 91 testes dedicados e 32 cenários adicionais independentes; preparação real 6+2/960 | Integridade de entradas; versão LLM desconhecida, MQM humano e qualificação pendentes |
| 2026-10-14 | Seis falhas públicas retraduzidas por LLM | [Pós-edição e evidências](docs/WMT24PP-POS-EDICAO-2026-10-14.md); P8clear/D8pass,954 alvos preservados | Modelo específico desconhecido, amostra exposta; MQM humano/98% pendentes |
| 2026-10-14 | WMT24++ público e contenção testados | [Diagnóstico](docs/WMT24PP-DIAGNOSTICO-2026-10-14.md); 960segmentos/170docs, baseline bruto | 6caps; contenção omite identificadores e D recusa; MQM pendente |
| 2026-10-14 | Avaliador permanente e auditoria de maturidade | [Parecer e evidências](docs/AUDITORIA-MATURIDADE-2026-10-14.md); 446 testes, revisão independente, WMT24++ pinado | NOT_QUALIFIED; benchmark real e MQM humano pendentes; nenhuma aprovação documental |
| 2026-10-09 | Governança adaptada | [Política](docs/governanca/POLITICA.md), [decisões](docs/governanca/DECISOES.md), matriz/registro | Política não implementa serviços RAG |
| 2026-10-09 | Controles e qualidade L4 | [Resultado L4](docs/HARNESS-L4-RESULTADO.md), ferramentas/CI/hooks locais; 64 testes na rodada anterior | L4 de Paladini é infraestrutura; CI remoto não confirmado |
| 2026-10-09 | Eval A+B+C anterior | [Relatório](docs/HARNESS-EVAL-RESULTADO.md), duas duplas de juízes/calibração | Fonte histórica; novas specs não receberam B/C nessa rodada |
| 2026-10-09 | Publicação da base | Commit remoto `d64ea64aa7a3c6efc3b3f645b4581b93dddd9e82`, branch main | Arquivos técnicos; nenhum corpus/PDF publicado |
| 2026-10-09 | Método e agentes especificados | [atomic-spec.md](atomic-spec.md), [metodologia](docs/ESPECIFICACAO-TRADUCAO.md), [specs/skills](rag/traducao/specs/README.md), Plan/Tasks | Piloto bilíngue/visual ainda pendente |
| 2026-10-09 | Frameworks adicionados ao benchmark | [Benchmark](rag/traducao/BENCHMARK-E-SELECAO.md): Python explícito, LangGraph, LangChain | Candidatos; nenhum framework escolhido ou experimento executado |
| 2026-10-09 | Integração/revisão das specs e skills | 69 testes passaram com Docker, lint/tipos/formato/integridade; L4 98/105; Eval A final zero BROKEN; duas revisões independentes | Controles demonstrados; cenários semânticos/modelos/frameworks pendentes |

Resultado da integração/revisão desta rodada: [ESPECIFICACAO-RESULTADO.md](docs/ESPECIFICACAO-RESULTADO.md).
O histórico Git conserva versões; marcos anteriores não certificam fontes novas.

## Onde vamos e próxima ação

Gate de artefato integrado ao fluxo real, com bloqueio de execuções históricas
sem evidência atual. Próximo: contrato de OCR revisado contra as páginas
escaneadas e referência/glossário competentes; a redação da ambiguidade já foi
escolhida para a nova preparação. Preservar o bloqueio histórico do piloto02 e
validar a nova referência/plano antes de revalidar/ampliar tradução. Comparação completa de
motores/frameworks e seleção T6 pendentes.
Manter evidências em [TASKS.md](rag/traducao/specs/TASKS.md).

Etapa 2: RAG somente após entrega/revisão da tradução, com especificação própria,
corpus aprovado por documento/lote e citações/conflitos rastreáveis.

## Início e encerramento de sessão

No início: conferir checkout/Git e alterações locais, ler este catálogo e roadmap,
identificar tarefa/etapa/papel, verificar documentos atuais e pendências. Se o
catálogo divergir de código/decisões/evidência, registrar e corrigir o fato após
checagem; não inferir autorização. Jobs usam contexto readonly da execução.

Ao encerrar entrega relevante: acrescentar marco com data/artefatos/verificação,
atualizar posição e próxima ação, registrar limites/decisões pendentes. Novas
aprovações devem entrar no livro de decisões, não surgir de atualização do catálogo.

## Rodada T2 — 2026-10-09

Desenho em [BENCH-TR-002](rag/traducao/specs/BENCHMARK-T2.md): configurações
candidatas, 12 cenários determinísticos, oráculos, repetições, limites locais,
piloto probabilístico condicionado a T3 e regra de seleção. Não houve instalação
de frameworks/motores, execução de benchmark ou seleção de vencedor. Versões
e locks dos futuros protótipos permanecem requisitos de execução. Usuário pediu
aguardar e informou que compartilhará o PDF; idiomas/glossário ainda pendentes.

Verificação desta rodada: revisão técnica independente do protocolo, com ajustes
de escopo dos stubs, métricas de extração, subcasos e teto total incorporados;
`make feedback` passou (lint, integridade e diff); 21 referências locais dos
artefatos alterados verificadas sem destinos ausentes. Não foi rodada nova
de Harness Eval nem benchmark experimental.

## Entrada de T3 — 2026-10-09

Usuário forneceu o anexo `95134536-Evidence-Based-Technical-Analysis-0470008741.pdf`
e confirmou inglês → português do Brasil. Transferência bloqueada pelo limite
de 32 MiB da ferramenta; nenhum PDF disponível no filesystem após a tentativa.
Registro de entrada local em `rag/traducao/work/t3-source-intake/intake.json`
(ignorado pelo Git), sem conteúdo documental. Hash, páginas, inventário, glossário
e piloto não verificados/executados. Próxima ação: receber arquivo transferível
ou partes de até 32 MiB; preservar identificação e ordem das partes.

## T3 — recepção parcial em seis partes

Partes 1, 3, 5 e 6 transferidas e identificadas por SHA-256: 344 páginas
acessíveis. Partes 2 e 4 ainda excedem 32 MiB. PDFs em input/ e evidências
locais em work/t3-source-intake/, ignorados pelo Git. Extração direta sem texto;
OCR local de seis páginas amostrais executado, com falhas em rótulos de gráfico.
Registro de páginas, amostra candidata e glossário proposto preparados; não
equivalem a inventário revisado/plano congelado. Nenhuma tradução executada.
Próximo: receber subpartes de 2/4 e verificar continuidade antes do piloto.

## Piloto da parte 1 iniciado — 2026-10-09

Usuário autorizou iniciar parte 1 como piloto. Run local
`evidence-based-ta-part1-pilot` criada em CREATED, inglês → pt-BR, fonte/hash
fixados. OCR das 100 páginas concluído, 94 com texto reconhecido. Plano
candidato, seleção inicial e glossário para revisão na área do coordenador;
evidências PNG/TXT/TSV locais em work/part1-pilot-ocr/. Página local 34
inspecionada visualmente: rótulos/nota sobrescrita ausentes ou incorretos no OCR.
Sem inventário congelado, tradução, auditoria ou aceite. Bloqueios: aprovação
explícita do glossário, revisão da extração, motor/modelo/prompt e imagem local
validados. As partes faltantes 2/4 não bloqueiam este escopo independente.

## Aprovação do glossário do piloto — 2026-10-09

Usuário respondeu “aprovo” ao glossário inicial de nove termos. Aprovação
registrada localmente em coordenador/glossary-approval.json e vinculada aos
termos exatos; plan-draft.json atualizado. Não aprova termos adicionais,
tradução, corpus ou mudança de runtime. Revisão do inventário/OCR e validação
de motor/modelo local continuam pendentes antes do freeze e execução.

## Continuação do piloto — revisão e acesso ao modelo

Revisão visual das páginas locais 31/33/35 identificou ordem de leitura
incorreta, símbolos e rótulos omitidos. Correções localizadas registradas na
área do coordenador; inventário completo ainda não congelado. Modelo local
candidato documentado (Marian/OPUS en-pt, inferência CPU/int8 a validar).
Acesso HTTPS ao Hugging Face negado pelo proxy (403). Domínio huggingface.co
adicionado ao rascunho do ambiente; acesso não aplicado/validado. Próximo:
salvar configuração de rede, conferir licença/revisão e testar modelo offline.
Nenhum texto documental enviado, motor instalado ou tradução executada.

## Runtime local preparado parcialmente — 2026-10-09

Bibliotecas de preparação instaladas e versões congeladas localmente; runtime
CTranslate2 4.6.0/SentencePiece 0.2.1 testado com sucesso pelo launcher existente,
sem rede e sem mudança de política/imagem. Symlinks do venv/cache do host foram
removidos da árvore montada por realocação para .cache/translation-engine-host.
Modelo Marian/OPUS en-pt: licença CC-BY-4.0 e revisão fixadas; três metadados
verificados. Download dos pesos continua negado pelo proxy em us.aws.cdn.hf.co.
Domínio exato salvo no rascunho de rede; acesso não aplicado. Fonte documental
não enviada. Evidência: coordenador/engine-readiness.json. Tradução pendente
da aplicação do acesso, download verificado e teste de inferência/qualidade.

## Download e inferência local verificados — 2026-10-10

Nova tentativa solicitada pelo usuário: todos os nove arquivos do modelo
baixados e verificados contra SHA-256 LFS ou Git blob da revisão fixa.
Conversão int8 concluída; hashes dos derivados registrados. Modelo executado
pelo launcher no papel coordenador em teste sintético de três frases, offline,
1 GiB/2 CPUs: 0,784 s e pico RSS 311868 KiB. Tag >>pob<< para pt-BR;
condição e sinais +1/-1 preservados no exemplo sintético. Não equivale a
tradução do livro, cobertura documental ou auditoria linguística. Bloqueio de
download resolvido nesta máquina; próximo: concluir inventário revisado do
piloto, congelar plano real e executar tradução no papel tradutor.

## Primeira amostra traduzida e reauditoria — 2026-10-10

Run evidence-based-ta-sample01: fonte derivada de páginas PDF31–35 da parte1
(impressas15–19),5páginas/34blocos. Plano congelado e tradução inicial pelo
launcher/Marian pt-BR,50,3s e RSS359424KiB. Auditoria independente reprovou
21achados (9críticos/10maiores/2menores), incluindo corrupção de sinais e
omissões. Gate reprovou; snapshot preservado e uma correção aberta.

Pós-edição assistida corrigiu34blocos e recorte da figura1.3, com registros
antes/depois e IDs dos achados. PDF reconstruído8páginas e Markdown alinhado
produzidos, mantendo PDF como fonte e JSON para validação. Reauditoria
independente revisou34blocos/8páginas:21achados resolvidos, nenhum novo;
gate PASS sem erros, estado PILOT_ACCEPTED. Hash do bundle:
b30187456d22ce0d964dc41182b3a6dfbc56d43c0f4ecb37ff604a7397680031.

Resultado técnico restrito à amostra, sem certificação humana, corpus ou
tradução das100páginas. Marian bruto não demonstrou qualidade suficiente para
uso sem pós-edição; não declarado vencedor do benchmark nem imagem/política
alteradas. Próximo: avaliar o processo de pós-edição e inventariar restante
da parte1 antes de ampliar; modelos/frameworks comparativos permanecem sem
experimento. Pedidos de Markdown atendidos como derivados com IDs e locators.

## Pesquisa de conferência especializada — 2026-10-10

[Pesquisa e protocolo](docs/AUDITORIA-AUTOMATICA-TRADUCAO.md) confrontam WMT25,
xCOMET, GEMBA V2, MetricX24 e OmniDocBench. Nova skill do host
[translation-verification](.agents/skills/translation-verification/SKILL.md)
organiza checks objetivos, MQM contextual e exame visual com os papéis vigentes.
Não modifica contratos de runs históricos. Detector semântico/visual automático
não implementado/calibrado; benchmark local de 30 casos × 3 repetições proposto,
sem resultado experimental. Próximo: fixtures rotuladas e calibração de candidato
local no runtime, preservando gates, revisão crítica e privacidade.

## Conferência implementada e smoke benchmark — 2026-10-10

[Implementação](scripts/translation_verify.py) e
[skill](.agents/skills/translation-verification/SKILL.md): preflight offline,
triagem lexical/contextual limitada, geometria textual do PDF, packets sem
rótulos e validação/composição de review LLM por hash/cobertura/evidência.
[Resultado](docs/AUDITORIA-AUTOMATICA-TRADUCAO.md#execução-e-resultado--2026-10-10):
30 casos, 90 execuções determinísticas; regras detectaram 14/18 erros e 0/12
falsos alarmes, critério reprovado. Auditor LLM existente examinou 30 casos uma
vez; composição detectou 18/18 e 0/12 falsos alarmes. Não foi teste cego:
exposição anterior aos rótulos, sem gold humano nem validade de produção.
CLI recompõe review existente; não inicia modelo nem prova competência.

Amostra corrigida: 34 blocos e geometria textual de oito páginas sem alertas,
sem nova aprovação semântica/visual. Histórico e bundle aceito preservados.
`make check` passou: 81 testes com Docker, lint/tipos/formato/governança e L4
98/105; após acrescentar regressão de glossário/tokens protegidos, os 13 testes
específicos e `make feedback` passaram. Revisão técnica independente resultou
em ajustes de snapshot/hashes, destinos e associação ação/condição/negação.
Próximo: teste cego com referência bilíngue validada, modelo local autônomo
viável e avaliação visual completa; regras isoladas não aprovam tradução.

## Desafio controlado e amostra02 — 2026-10-10

[Relatório](docs/TESTE-CONTROLADO-TRADUCAO.md): 40cenários inéditos,24erros e16
controles válidos; oito famílias. Dois PDFs20páginas,40imagens inspecionadas.
Reprodução byte-idêntica dos PDFs/packet; gerador e scorer implementados.
Regras detectaram11/24 com3falsos alarmes; auditor cego procedimental24/24 com
1falso positivo visual. Critério experimental REPROVADO; rechecagem retirou o
alarme preservando primeiro parecer/score. Geometria rígida detectou corte e
sobreposição; rótulo ausente exigiu visão. Fonte limpa passou20páginas.

Amostra02 real:19blocos/3páginas fonte,5derivadas; Marian+assistência pré-auditoria.
Ambiguidade material em p01-b03 permanece OPEN apesar de sinalizada. Bundle
77e7116f0ebb653d43f7cac99e967ade55f5b06d996edc6b8485f87d8335776a; gate
reprovado, estado PILOT_FAILED, sem accepted. Duas correções usadas (segunda acertou referência de ID);
sem novas rodadas nessa run. Piloto01 e originais preservados. `make check` final passou: 86 testes, Docker,
lint/tipos/formato/governança e L4 98/105. Preflight rígido final da amostra02
passou sem alertas objetivos; não resolve a ambiguidade semântica. Sem alegação de todos os erros possíveis,
comparação executada de todos os motores, certificação humana ou publicação Git.

## Correção dos falsos alarmes — 2026-10-10

[Detalhes](docs/TESTE-CONTROLADO-TRADUCAO.md#correção-operacional--2026-10-10):
código/fórmula literalmente preservado dispensa somente probes de tradução
lexical; código alterado e prosa não recebem dispensa. No conjunto exposto,
falsos positivos das regras caíram de 3 para 2, mantendo 11/24 erros detectados.
Parecer inicial do auditor e PDFs preservados; 1 falso positivo visual permanece
na primeira pontuação. Skill exige rechecagem localizada; scorer estrito exige
hashes/regiões/observações e recusou o parecer histórico sem tais evidências.
Não comprova precisão do novo procedimento; próximo: conjunto inédito com gold
independente. Ambiguidade da amostra02 segue bloqueada.

Verificação da correção: `make check` passou com 88 testes, Docker, lint,
tipos, formato e governança; L4 98/105. Não equivale a aprovação semântica.

## Estresse ampliado — 2026-10-10 (America/Cuiaba)

[Relatório](docs/STRESS-CONTROLADO-TRADUCAO.md):48casos novos em12famílias,
24defeituosos/24válidos. Partição definitiva mantém pares mínimos juntos e fontes
sem interseção:development36,reserved12. Primeira partição inadequada preservada
como intermediária; exposição parcial do auditor declarada. Reserved sem avaliação.
Dois PDFs development18páginas,dois reserved6páginas; bytes reproduzíveis;
referências passaram geometria rígida. Alvo tem nota minúscula e legenda trocada.

Regras:6/18erros detectados,1/18falso positivo; auditor existente comparou36blocos
+36PNG,detectou18/18 com0/18falso positivo. Critério passou no development,
sem gold humano/validação de produção. Scorer estrito exige cobertura visual de
páginas sem achados.15checagens de carga até2048blocos e6corrupções do review
passaram; hash do parecer preservado. `make check`:93testes,Docker,lint/tipos/
formato/governança,L4 98/105. Sem alteração dos gates/runs documentais.

Próximo: melhorar comparação de relações,unidades e associações nas regras,
congelar ajustes antes da avaliação reserved; gold bilíngue independente ainda
necessário. Piloto02 continua bloqueado pela ambiguidade da fonte.

## Pesquisa de prevenção determinística — 2026-10-10 (America/Cuiaba)

[Pesquisa e arquitetura candidata](docs/PREVENCAO-DETERMINISTICA-TRADUCAO.md)
cobrem todas as classes dos desafios e limites associados: lógica/alcance,
modalidade, unidades/vínculos, fórmulas/código/Unicode, cobertura/tabelas/notas,
figuras/render, ambiguidade, proveniência, avaliação e carga. Fontes primárias
consultadas por HTTPS;27respostas HTTP200,2falhas registradas, sem conteúdo do
livro transmitido. WMT25, XGrammar, UCUM/QUDT, SMT-LIB/Z3, XLIFF/ITS, Unicode,
MathML, veraPDF/qpdf, OmniDocBench, GroupKFold, in-toto e OWASP referenciados.

Conclusão: prova D depende de representação fiel da fonte; prosa sem gramática
inequívoca/referência confiável permanece bloqueada, sem adivinhação. Núcleo D
proposto: parser total/AST tipada, igualdade ou enumeração finita/procedimento
com ordem e orçamento determinísticos, templates e cena/PDF verificáveis.
SMT com timeout/seed não é decisão determinística; permanece referência de
métodos, não motor homologado. Revisão adversarial incorporou alcançabilidade
dos antecedentes e rejeição de prova vacuamente verdadeira.

Entregues matriz,11contratos BASpec candidatos,plano D0–D6 e testes planejados.
Nenhum mecanismo novo instalado/integrado, nenhum gate/política/run alterado;
reserved não examinado. Próximo: TRUST-01/PARSE-01 e protótipo D delimitado,
antes de ampliar cobertura ou alegar correção geral do livro.

## Diretriz LLM + gate determinístico — 2026-10-10 (America/Cuiaba)

Usuário esclareceu que o LLM deve usar inteligência para interpretação,
tradução e correção, com exigências de qualidade determinísticas no gate.
[Arquitetura candidata](docs/GATE-QUALIDADE-DETERMINISTICO.md) especializa a
pesquisa: contrato de qualidade congelado,checks independentes,feedback por
requisito e vínculo à saída real. Templates opcionais para regiões críticas,
não tradução inteira por regras. LLM não define requisitos, não concede sua
própria aprovação, não resolve fonte ambígua por inferência.

Fundamento de aceite congelado por requisito: prova D ou decisão externa
competente/autorizada. No segundo, gate valida autoridade/escopo/hashes,sem
alegar prova semântica. Isso não excepciona requisitos objetivos vigentes.
Revisão incorporou esse fundamento para evitar override implícito ou bloqueio
contraditório. Nenhum gate novo implementado; política/runs/reserved preservados.
Verificação documental: `make feedback` passou; referências locais/29registros
HTTP validados. Próximo: TRUST-01 e gate candidato por requisito,antes de
ampliar o fragmento semântico formal.

## Novo estresse documental variado — 2026-10-10 (America/Cuiaba)

[Relatório](docs/STRESS-DOCUMENTAL-VARIADO.md):24novoscasos,12erros/12válidos,
12famílias; dois PDFs28páginas,36blocos alinhados e56PNG examinadas. Casos de
anáfora,exceção/tabela entre páginas,limite inclusivo,fuso,A/Α,antes/depois de
taxas,nominal/real,intervalo de confiança,render diferente doJSON,nota encoberta
e instrução citada como dado. Regras2/12erros,0FP; auditor12/12erros,0FP na amostra.
Geometria passou alvo com dois defeitos: não prova conteúdo/visibilidade.

Scorer ampliado para páginas físicas por bloco; páginas/layout/canais inválidos
recusados; regressão legada preservada. Nove corrupções recusadas corretamente.
Justificativa falsa com citações/hashes legítimos foi aceita estruturalmente:
lacuna de verificação de significado do argumento,sem aprovação de produção.
Fonte/target PDFs epacket reproduzíveis;parecer selado preservado. `make check`:
97testes,Docker,lint/tipos/formato,governança,L4 98/105. Reserved antigo não aberto,
piloto02/run/gates preservados. Próximo: vínculo requisito→artefato real,
visibilidade PDF e relações entre blocos/páginas,conforme gate candidato.

## Gate experimental ligado ao artefato — 2026-10-10 (America/Cuiaba)

[Implementação, pesquisa e limites](docs/GATE-ARTEFATO-IMPLEMENTADO.md).
Usuário autorizou elevar maturidade com pesquisa/melhorias. Fontes consultadas:
MQM contextual, OmniDocBench, in-toto, Poppler e avaliação unificada WMT25;
8respostas HTTP200,3falhas registradas; link de metricsWMT23 identificado como
histórico. Conteúdo do livro não foi transmitido.

Implementado no host: contrato fechado com digest confiável separado e fonte
porhash; checks obrigatórios de texto/raster de todas as páginas do alvo;
snapshots privados dos bytes efetivos; prova ausente UNPROVEN/BLOCKED;
limites de leitura/saída/recursos, recusa deFIFO/symlink, publicação atômica
exclusiva. Parecer/reason LLM não é prova desse gate. Não altera produção,
runs/política, aprovação do corpus ou gate de revisão existente.

Matriz32cenários/64execuções estáveis:28defeitos bloqueados,2controles válidos
aceitos,1reflow legítimo fora do perfil bloqueado,1semântica sem prova bloqueada.
Resultados reproduzíveis na configuração final. Rodada intermediária preservada
com1diferença no hash porque atravessou edição do código. Corpus sintético de
desenvolvimento, sem gold humano/validação cega. Reserved anterior não aberto.

Revisão técnica independente corrigiu limites tardios, FIFO, códigos CLI e
publicação parcial. `make check`:144testes passaram, Docker, lint/tipos/formato,
governança eL4 98/105. Maturidade: protótipo avançado com controle experimental
de identidade PDF executável; sem prova geral de tradução, cena/reflow, imagem
integralmente pinada ou integração de aprovação. Piloto02 continua bloqueado.
Próximo: referência bilíngue confiável para regiões críticas, freeze completo
das dependências do render, fragmento lógico e representação de cena antes de
validação reservada e integração ao ponto de aprovação.

## Loop de estresse com meta observada98% — 2026-10-10 (America/Cuiaba)

[Protocolo, resultados e limites](docs/STRESS-META-98.md). Usuário pediu evolução
em loop até98%; congelados escopo/denominadores antes de casos/medição. Índice
mínimo de aceite válido, rejeição de defeitos, integridade e repetibilidade;
zeroaceiteindevido. Não define porcentagem de maturidade global/produção/livro.

Baseline320casos/640execuções:80/100válidos,160/160defeitos,60/60integridade,
repetibilidade320/320;80% de score. Correção: profiles-v2 com alternativas
preautorizadas e interseção global, schema/diagnóstico por perfil; revalidação de
relatórios sobre bytesatuais e tipos JSON preservados (False!=0,1!=1.0 no
comparador canônico). Fonte porhash/âncoras, alvo renderizado emcada repetição,
sem cache de resultados. V1 preservado, gate de produção/runs/política intocados.

Ciclo01 mesma matriz/rótulos:100% nos quatrocomponentes, metacumprida. Depois
freeze outroautor elaborou20fontes e320casos novos:100/100válidos,160/160defeitos,
60/60integridade,320/320reprodutíveis, zeroaceiteindevido. Unicode/homoglyph,
vínculos, negação, avisos/pintura, compressão e híbridos.640casos de corpus em
40grupos;1920execuções totais incluem reuso do desenvolvimento, não960exemplos.

Verificação externa dos960artefatos/640relatórios da avaliação ehashes do
manifesto/fonte do avaliador/freeze passou. Snapshot original do avaliador
preservado; código de manutenção formatado depois sem alterar score/corpus.
Controle metadata depende de reparoPoppler; obrigação removida na avaliação
rejeitada porhash, não checker de cobertura; cobertura estrutural testada no
development/regressão. Corpus sintético correlacionado; gold não humano.
Wilson95descritivo inferior:96,30% válidos,97,66%defeitos,93,98%integridade,
98,81%repetição. Não comprova98% de confiabilidade populacional.

`make check`:159testes,Docker,lint/tipos/formato,governança,L4 98/105. Meta
empírica≥98atingida, sem afirmar maturidade98deprodução/tradução. Reserved
antigo não aberto; piloto02continua bloqueado. Próximo: integrar no ponto de
aprovação somente após contratos/referências bilíngues confiáveis e revisão
apropriada; imagem render completa e fragmento lógico/cena continuam pendentes.

## Gate integrado ao fluxo real — 2026-10-11

Autorização: “integrar e garantir”. [Implementação, operação e limites](docs/INTEGRACAO-GATE-TRADUCAO.md).
Harness vincula engine/adapter/checker, congela contrato/referências revisadas
no host antes do candidato e exige PDF real + JSON no mesmo perfil global.
Recalcula evidências em gate, avanço full/launcher e entrega; legado não avança.
Contrato não troca durante correções; provas são aditivas e tipo/replay são
conferidos. Política, montagem/isolamento e duas correções preservados.

Auditor independente reproduziu troca de relatório durante o cálculo que
permitia aceite indevido; captura/conferência do hash corrigiu o bypass e a
regressão bloqueou com PILOT_FAILED. 36 testes de integração passaram nas
rodadas independentes. Primeira suíte completa coletou fixture de perfil com
chave incorreta (`clean` onde helper exige `base`); corrigido apenas o gerador
do teste, mantendo baseline/reflow válidos e híbrido inválido. Três testes
corrigidos passaram no host e no auditor; suíte final concluída conforme abaixo.

[Verificação dos pilotos reais](docs/translation-verification-production-integration.json):
ambos bloqueados sob o gate novo; seis tentativas de avanço/launcher/entrega
recusadas. 63 arquivos dos runs e dois originais conferidos sem alteração.
Sample01 mantém aceite histórico, sem aprovação atual pelo mecanismo novo;
sample02 permanece reprovado. Ambos são scans com zero texto Poppler: inventário
OCR não prova fonte textual, e não existe referência independente congelada.
Nenhum PDF retraduzido/certificado e nenhum dado enviado a terceiros.

Próximo: contrato de OCR revisado com vínculo ao original e referência bilíngue
competente, para nova execução. A garantia atual é impedir avanço sem controles
e evidências; não há garantia universal de fidelidade, segurança PDF ou porcentagem
de maturidade da tradução real.

Validação final: `make check` PASS, **195 testes passaram**, zero falhas/pulados,
Docker real, lint/tipos (16 arquivos)/formato/governança e Score L4 98/105 (93%).
`make feedback` passou. Ledger de validação registra a primeira falha de fixture
e a reexecução final, com hashes do engine e dos arquivos preservados. O resultado
garante os controles testados sob host confiável, sem aprovar o conteúdo do livro.

## Pesquisa de repositórios e benchmark OCR — 2026-10-11

Pedido: avançar melhorias com estado da arte e benchmarks em repositórios.
[Pesquisa comparativa](docs/PESQUISA-REPOS-OCR-TRADUCAO-2026-10-11.md),
[fontes fixadas](docs/PESQUISA-REPOS-OCR-TRADUCAO-FONTES.json) e
[complemento T2](rag/traducao/specs/BENCHMARK-OCR-PROVENIENCIA.md).
41 endereços consultados, 40 commits resolvidos, 196 snapshots com SHA256
conferidos sem divergência. Benchmarks/parsers/modelos/licenças e compatibilidade
separados; scores upstream não certificam OCR ou tradução deste documento.

[Smoke local](docs/BENCHMARK-OCR-SMOKE-2026-10-11.json) com Tesseract 5.5.0:
16 imagens sintéticas, 3 PSM e 2 repetições por campanha; duas campanhas
preservadas, 192 tentativas sem timeout/falha de infraestrutura. Texto/TSV,
imagens e métricas iguais após somente formatação do runner. Confusões de
glifos, mistura de colunas e perda de associação são diagnósticos; repetição
não prova qualidade. Fonte ocluída fica separada do ranking; gold é sintético.
Nenhum outro motor/benchmark público executado nem dado documental transmitido.

Shortlist: baseline Tesseract, comparação CPU RapidOCR/PP-OCR e estrutura
Docling/PP-Structure; PaddleOCR-VL-1.6/GLM-OCR condicionados a runtime/weights.
MinerU Basic ONNX declara 2GB RAM, acima do job atual de 1GiB. Próximo:
spec/adapter de fonte scan com cadeia PDF/raster/região/OCR/review e referência
bilíngue competente. Contrato OCR apenas especificado, não integrado. Pilotos,
gate de produção, governança e corpus reservado preservados; livro bloqueado.
Revisão independente recomputou métricas/checks e hashes das 192 tentativas,
confirmando as fontes. `make feedback`, Ruff e format-check do runner passaram;
links locais conferidos. Sem reexecução da suíte completa de produção nesta
rodada de pesquisa; o resultado de 195 testes pertence à integração anterior.

## Contrato OCR integrado — 2026-10-11

Autorização: “prosseguir”. [Operação, domínio e limites](docs/CONTRATO-OCR-IMPLEMENTADO.md),
[spec/Plan/Tasks](rag/traducao/specs/OCR-SOURCE.spec.md) e
[ledger de validação](docs/translation-verification-ocr-source.json).
Novo módulo verifica original/plano/runtime, todas as páginas físicas,
regiões/crops, células/relações e vínculo à observação bruta. Freeze anterior ao
candidato preserva bytes exatos; contrato de destino v2 vincula o digest OCR.
Gate, avanço, correção, launcher, consulta e entrega revalidam os insumos.
Texto nativo v1 e checker experimental preservados; sem modelo/dependência nova,
alteração de política, montagens ou transmissão documental.

Revisão independente encontrou serialização que alterava o digest bruto e
troca pós-cálculo antes de efeitos aceitos. Ambas corrigidas com regressões;
18 testes executados pelo revisor passaram (repetições da suíte, não 18 exemplos
independentes adicionais). A suíte nova possui 94 testes de OCR/scan, incluindo
PDF ocultado, divergência JSON/PDF, híbrido de perfis e semântica UNPROVEN.

63 arquivos históricos e dois PDFs originais conferidos sem alteração. Consultas
readonly dos dois pilotos continuam bloqueadas e não mudam estado. Sample01
mantém apenas o aceite histórico; sample02 mantém reprovação e ambiguidade aberta.
Identidade e cobertura do inventário declarado não provam transcrição verdadeira,
autenticidade do reviewer/execução OCR ou fidelidade semântica. Próximo: obter
referência OCR/bilíngue competente, resolver a ambiguidade e preparar nova run.
Não homologa T3/T5/T6, tradução integral ou inclusão no corpus.

Validação final desta implementação: `make check` PASS, **289 testes passaram**
em 647,19s, zero falhas/pulados; Docker real, lint/tipos (17 arquivos),
formato/governança e L4 98/105 (93%). Tentativa preliminar falhou no helper da
fixture após 56 passes, corrigida no teste e registrada no ledger. O score L4
continua estrutural, sem homologar transcrição, semântica ou segurança PDF geral.

## Preparação OCR dos pilotos reais — 2026-10-13 (America/Cuiaba)

Autorização: “avançar”. [Operação/pacotes/limites](docs/PREPARACAO-OCR-PILOTOS-2026-10-13.md),
[spec](rag/traducao/specs/OCR-PREPARATION.spec.md),
[skill especializada](.agents/skills/ocr-reference-preparation/SKILL.md) e
[ledger](docs/translation-verification-ocr-preparation-20261013.json).
Helper local gera evidências do original sem executar tradução ou congelar
aprovação: raster/crop RGB144DPI, PNG lossless, Tesseract eng PSM3/6,
TXT/TSV/logs, linhas sugeridas e HTML/Markdown. Pin dos binários/traineddata/
helpers/config, caminhos/budgets/flags e recomposição verificáveis.

Dois pacotes reais: 8 páginas distintas, 16 execuções OCR da mesma família,
548 sugestões de linha; 732+462 arquivos conferidos. HTMLs autocontidos
dispensam visualizador PDF e imagens externas; ZIPs guardam dados brutos.
42 novos testes passaram, incluindo conteúdo hostil, JSON de revisão falso,
trocas/re-hash e interrupção. Revisão encontrou e orientou correções de pin,
budget/booleanos/página TSV/logs; fechamento e suíte final ficam no ledger.

Estado é DRAFT_REVIEW_REQUIRED/PENDING, não referência revisada. Não houve
mudança dos runs, código do gate, política, sandbox, modelos ou transmissão.
Inspeção LLM de página1 do piloto2 confirma redação problemática no scan,
sem revisão humana ou resolução da ambiguidade. Próximo: revisão competente
do inventário/OCR/ref. bilíngue/glossário e decisão localizada; nova run depois
de satisfeitos os gates. T3/T5/T6 e fidelidade do livro continuam sem homologação.

Fechamento: `make check` PASS, **331 testes passaram em856,84s**, sem
falhas/pulados, Docker real e lint/tipos/formato/governança; L4 98/105 (93%).
Helper passou também Ruff/mypy/formato explícitos. Revisor independente repetiu
42 testes e conferiu1194 arquivos/548crops/HTMLs/ZIPs, sem achado material técnico
remanescente. Adicionadas views somente fonte para transcrição antes de observar
candidatos. 63 históricos, dois originais e código dos gates conferidos sem
alteração; consultas atuais dos pilotos continuam bloqueadas e readonly.

## Auditor adversarial híbrido — 2026-10-13 (America/Cuiaba)

Autorização explícita de novo revisor interno independente.
[Implementação, operação e limites](docs/REVISOR-ADVERSARIAL-HIBRIDO-2026-10-13.md),
[spec/Plan/Tasks](rag/traducao/specs/HYBRID-REVIEW.spec.md) e
[ledger](docs/translation-verification-hybrid-review-20261013.json).
O auditor existente passa a perfil adversarial híbrido. Novas runs exigem
`hybrid` fechado, com D recalculado pelo host e vínculos fonte/alvo/bundle;
P declara nove eixos, alternativas e dúvidas bloqueantes. Auditor transporta
cinco documentos pinados. Parecer malformado registra FAILED sem aceite.

Outro autor congelou24 casos/48PDFs/48PNGs. Revisor em contexto novo examinou
fontes antes dos alvos e selou P antes de D/gold:12/12defeitos localizados,
12/12controles sem alarme,0FP/0FN na amostra. D sozinho bloqueou1/12defeitos;
P visual detectou inclusive nota encoberta presente na extração. A primeira
inicialização exposta à distribuição foi interrompida/excluída; substituto
fresco, evidências e limitações registrados. Independência é procedimental,
sem autenticação humana ou garantia de diversidade de modelo.

Fechamento: `make check` PASS, **395 testes em880,79s**, sem falhas/pulados,
64 regressões novas, Docker real, lint/tipos/formato/governança e L4 98/105(93%).
Mesmo revisor repetiu todos64 testes finais, PASS em58,48s, código e P anteriores
inalterados; repetiu42 OCR e verificou1194arquivos/556pares RGB. Fonte/PNGs
sintéticos foram recompostos e preservados. Tentativa geral interrompida após
259PASS para corrigir null/list/string foi preservada e não conta como fechamento.

63 arquivos históricos/dois PDFs originais intactos; consultas readonly agora
bloqueiam por contrato de agente alterado. Checker experimental, adapter de
produção e fonte OCR preservados; harness, módulo híbrido e auditor mudaram.
Nenhuma tradução nova, reauditoria semântica do livro, migração ou aprovação do
corpus. Próximo: referência/inventário/glossário competentes e decisão localizada
sobre AUD-SAMPLE02-001, depois nova run. Resultado sintético não certifica
98% de maturidade global, revisão humana ou fidelidade integral.

## Benchmark público e contenção — 2026-10-14

[WMT24++ executado](docs/WMT24PP-DIAGNOSTICO-2026-10-14.md):960 segmentos/170
documentos elegíveis, baseline Marian local sem pós-edição; BLEU33,70/chrF2 57,65,
sem porcentagem de fidelidade. Seis saídas atingiram o limite512 com repetição.
Contenção no-repeat3 testada em6falhas+2controles: eliminou6caps, mas omitiu
ocorrências legítimas nos dois controles; D existente recusou ambos. Configuração
não adotada. Helper de painéis/pontuação endurecido após achado independente;
37 testes finais,88 com maturidade, passaram; replays confirmaram a correção.
Suíte473 da versão anterior passou com Docker; não inclui dez casos posteriores.
MQM público preparado com960 amostras/1132assets, todos null/PENDING. Livro63
arquivos/dois originais preservados. Próximo: revisão/correção fiel das6falhas,
identidade/avaliação da cadeia LLM real, MQM competente e holdout privado.

## Pós-edição source-only e nova revisão — 2026-10-14

[Seis correções públicas](docs/WMT24PP-POS-EDICAO-2026-10-14.md): tradutor LLM
interno reescreveu145/177/211/608/698/719 desde a fonte; auditor distinto selou
leitura fonte-first e P antes deD/métricas. P8clear (seis+dois controles), D8pass;
mutação de ano foi recusada. Candidato novo960 conserva954 alvos byte-idênticos;
BLEU33,7239/chrF2 57,9588. Raw/decoder/modelo original intactos. Versão LLM
específica desconhecida; corpus exposto, sem qualificação98% ou MQM humano.
Novo pacoteMQM960/1132assets null/PENDING, anterior preservado. Esclarecimentos
aditivos preservam plano/alerta: hashes originais8 vsarquivos atribuídos6 eram
escopos diferentes; texto952 foi erro aritmético (correto954), sem alterar dados.
Próximo: cadeia LLM versionada em dados novos, MQM competente/holdout e T3 do livro.

## Pré-registro dos diagnósticos públicos — 2026-10-14

[Implementação e limites](docs/PREFLIGHT-TRADUCAO-2026-10-14.md),
[spec](rag/traducao/specs/RUN-PREFLIGHT.spec.md) e
[ledger](docs/preflight-hardening-20261014.json). Helper stdlib separado com
freeze/verify, hashes explícitos dos arquivos atribuídos e seleção ordenada do
pai, contexto público completo, esquemas fechados e contagens calculadas.
Recusa replay, drift, confusão bool/int/float, links/arquivos especiais e
sobrescrita; nenhum código candidato é importado para conferir os dados.

91 testes dedicados e 32 cenários adicionais independentes passaram. Nova
preparação real de regressão exposta foi congelada por snapshot externo: seis
fontes públicas e dois controles, base 960, preservados esperados 954; nenhum
alvo novo gerado. A skill permanente exige preflight no procedimento do host.
É integridade das entradas, sem integração no launcher/gates de produção nem
autenticação de cronologia, cegamento ou versão do modelo. Modelos internos
continuam null, NOT_QUALIFIED; MQM humano, holdout, cadeia LLM completa e T3
do livro/AUD-SAMPLE02-001 continuam pendentes. Suíte geral/preservação final
constam do ledger; o histórico e suas erratas permanecem intactos.

Fechamento desta rodada: `make check` PASS, **574 testes em 794.20 s**,
sem falhas/pulados, Docker, governança/lint/tipos/formato e gate L4.
Conferidos 149 vínculos históricos, incluindo 63 arquivos dos pilotos,
dois originais e motores; 2264 assets MQM preservados. Nova preparação
foi revalidada independentemente com resultado idêntico. Sem tradução
nova, inferência de tradução, modelo instalado ou aprovação documental.

## Conferência em blocos do livro — 2026-10-15

[Relatório e pacote de revisão](docs/VALIDACAO-BLOCOS-LIVRO-2026-10-15.md):
11 imagens fonte,126 elementos principais+11 suplementos;137 entradas,132
textuais e5 figuras. Notas1–9 e continuação de parágrafo incluídas, demais
textos dos suplementos fora do escopo. Inventários source-only selados antes
dos candidatos; OCR histórico comparado, sem alterações retroativas. Usuário
escolheu a redação conservadora para volatilidade com nota; revisão1 muda
só dois alvos, preserva135 e todos vínculos fonte. Parecer aditivo independente.

Glossário:9 pares antigos preservados;60 propostas+8 nomes ainda sem aprovação.
Versões internas LLM null; contexto separado não autentica modelo/humano.
D132pass; controles recusam+1→-1. Stress revelou que o regex básico ignora
sinal U+2013: proteção literal explícita em13 blocos passa no candidato e
recusa mutação–1→1; é diagnóstico local, ainda sem integração de produção.
PDF de conferência40páginas/HTML disponível; fonte e tradução final diagramada
têm escopos distintos.149 vínculos históricos/2264 assetsMQM preservados.
Próximo: contrato OCR compatível, referência/glossário competentes aprovados e
nova run/piloto. Pilotos antigos/limites intactos; sem aprovação de produção,
corpus ou98% global. Sem alteração dos motores nesta rodada.

## PDF traduzido em Markdown — pesquisa de 15/10/2026

[Capacidades, fontes e protocolo](docs/retomada/PDF-MARKDOWN-TRADUCAO-2026-10-15.md):
19 repositórios consultados, incluindo skills upstream Docling/MinerU/PaddleOCR.
Há skills locais de OCR/tradução/auditoria e Markdown bilíngue de revisão;
falta integração de export Markdown para produção. Oito páginas dos scans
retornaram zero caracteres nativos. Pandoc3.1.11.1 foi observado em três perfis
sintéticos; CommonMark puro não produziu nós tipados de notas/tabelas/matemática.
Isso não é benchmark de OCR/tradução. Nenhum novo conversor instalado ou
benchmark público de parsing executado. Recomendação de protótipo: Docling+OCR
local+JSON revisável+tradutor/auditor existentes+export determinístico; comparar
PP-DocTranslation/PP-StructureV3 e demais candidatos por evidência. Saída Markdown
pt-BR registrada no manifesto, integração pendente. P1 sinais, contrato OCR,
referência/glossário competentes e novo piloto continuam requisitos de produção.

## Atualização CTX-01 — contexto e simetria

Implementação operacional: snapshots e cache por conteúdo, recibos de entrega,
rehash integral, gateway com precondição, projeção de fatos/relações e impacto
ligado ao índice/commits. Bootstrap obrigatório vincula as novas execuções.
Validação concluída:996 testes e revisão independente85/85, com cinco famílias
corrigidas; L4,98/105. Ver [relatório](docs/CONTEXTO-VALIDACAO-2026-10-16.md).
Tradução permanece NOT_QUALIFIED; consultar o [handoff ativo](docs/HANDOFF-ATUAL.md) e o
[procedimento](docs/CONTEXTO-OPERACAO.md). A auditoria anterior permanece histórica;
estes controles não provam leitura cognitiva nem validação linguística.


## Correção operacional de16/10 — sessão atual

A árvore principal foi reconciliada linearmente com673e334. A linha local T4
está preservada por hash em `rag/traducao/benchmarks/legacy-t4-20261015/`, sem
reivindicar compatibilidade com os controles novos. A auditoria geral apontou
a falta de Poppler/Pandoc no CI; workflow agora provisiona ferramentas e
executa preflight explícito. [Plano de correção/progressão](docs/correcao/PLANO.md)
em implantação; próximos passos são fila canônica, memória técnica e retomada.
Nenhum dado privado ou manifestos históricos foram migrados.

## Corpus isolado no gate de impacto — 25/12/2026

CTX-08 permite que commits exclusivamente sob `corpus/AGENTE_TRADING_FRACTAL_BTC/`
passem sem recibo de impacto, corrigindo o CI vermelho de `main` (d907b25).
Commits mistos, outro corpus, prefixo parecido, rename vindo do host e prefixos
inseguros continuam recusados. Mesclado em `main` pelo PR #2 (ea6f967); o corpus
entrou em `main` pelo PR #5 (c8e0b10), com autorização do usuário. Nenhuma evidência
linguística ou de tradução é alterada.

## Exceção de recibo do commit 87112d4 — 26/12/2026

CTX-09 restaura o gate em `main` após o squash do PR #6 juntar um commit não selado.
A divergência é tolerada só nesse commit e só em caminhos do corpus; testes cobrem
divergência externa, commit não listado e lista insegura.

## Reparo do contexto desatualizado — 26/12/2026

CTX-10 isenta do bloqueio o comando exato `project_progress.py sync`, sem afrouxar
os demais. Testes cobrem argumentos extras, encadeamento, `make` e link simbólico.

## Aviso do corpus na entrada dos agentes — 26/12/2026

A entrada raiz aponta para as instruções do corpus de pesquisa e para a regra de
pesquisa prévia, sem alterar IG-01..10 nem a etapa de tradução.

## Roteiro e memória verificáveis — 16/10/2026

PROG-01 acrescenta fila canônica dos dez achados, dependências, dono, critérios,
bloqueio/retomada e fechamento com evidências por hash; ROADMAP e memória são
projeções conferidas. Contexto recusa drift da fila/inventário antes da emissão.
`make resume SESSION=ID` confere remoto e emite memória/contexto; checkpoint
preserva cadeia de sessões. Codex usa comandos explícitos, sem hook automático
demonstrado. Inventário distingue helpers ativos, históricos, candidatos e bloqueados.

Publicador técnico substitui script privado histórico: confere objetos por commit,
destino efetivo e tip fixo, sem force-push ou dados privados. Revisão independente
apontou quatro falhas corrigidas (pushurl, tip concorrente, checkpoint concorrente
e limite de ID de sessão),
com regressões sintéticas. CI do provisionamento passou em5e69c53, run38961957195.
Validação integrada:1036 testes com Docker passaram, mais regressões de
endurecimento final; lint/tipos/formato, governança, CTX e L4 98/105. Evidências
e limites em `docs/correcao/validacao-progresso.json`; CI do SHA publicado deve
ser consultado no GitHub. Sete achados técnicos fechados; AG-03/07/08 bloqueados
por transferência/revisão/administração reais, sem fechamento fictício.

Usuário confirmou pacotes prontos em outra sessão. A ação externa é transferência
privada e conferência, não recriação; destino privado sem upload confirmado, sem
humano designado, auditor bilíngue técnico pendente/pausado. Fonte/gold/piloto/corpus
não aprovados. Guia: `docs/PROGRESSAO-SPEC.md`, plano: `docs/correcao/PLANO.md`,
mapa técnico: `docs/progresso/transferencia.json`.

<!-- context-facts:start -->
```json
{
  "fact_sources": {
    "max_agents": {
      "keys": [
        "max_agents"
      ],
      "path": "rag/traducao/harness/policy.json"
    },
    "max_correction_rounds": {
      "keys": [
        "max_correction_rounds"
      ],
      "path": "rag/traducao/harness/policy.json"
    },
    "policy_version": {
      "keys": [
        "project_governance_version"
      ],
      "path": "rag/traducao/harness/policy.json"
    },
    "roles": {
      "keys": [
        "roles"
      ],
      "path": "rag/traducao/harness/policy.json"
    }
  },
  "facts": {
    "max_agents": 3,
    "max_correction_rounds": 2,
    "policy_version": "1.0.0",
    "roles": [
      "coordenador",
      "tradutor",
      "auditor"
    ]
  },
  "relations": [
    {
      "kind": "dependsOn",
      "source": "CATÁLOGO.md",
      "target": "docs/HANDOFF-ATUAL.md"
    }
  ]
}
```
<!-- context-facts:end -->
