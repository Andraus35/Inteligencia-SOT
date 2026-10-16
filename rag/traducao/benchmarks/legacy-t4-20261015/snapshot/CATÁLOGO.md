# Catálogo e timeline — Inteligência SOT

Atualização: 2026-10-16 (America/Cuiaba). Este é o handoff de sessão; ler junto ao
[ROADMAP.md](ROADMAP.md), à política vigente e à matriz. Não concede aprovação,
não substitui evidência nem traz cópias de PDFs/dados privados.

**Auditoria de 16/10: o estado abaixo descreve este checkout local antigo.**
HEAD local `ca5e4b5`, com alterações não commitadas; `main` remoto observado
`673e334`, 11 commits à frente, contém novos controles CTX-01/PDF/OCR/Markdown
e outro handoff T3. O destino remoto é público, com escolha registrada na versão
remota; a descrição privada antiga deste checkout está defasada. Não confundir
reproduções no código local com falhas ainda presentes no remoto. Ver
[auditoria geral](docs/AUDITORIA-GERAL-2026-10-16.md) e
[tabela completa](docs/AUDITORIA-GERAL-2026-10-16-componentes.csv).
Próxima ação prioritária: reconciliar as linhas preservando dados/evidências e
diagnosticar o CI remoto com falhas antes de retomar um novo piloto documental.

## Onde estamos

**Etapa 1: T4 sintética concluída; T3 iniciada com quatro PDFs digitalizados e destino pt-BR confirmado. Piloto T5 e seleção T6 pendentes.** Governança
geral 1.0.0 e harness de controle já implantados; novas specs e seleção de
frameworks não equivalem a tradução executada. O usuário confirmou tradução
primeiro e RAG efetivo depois. Há 344 páginas disponíveis (partes 1, 3, 5 e 6), sem texto nativo; inglês
observado e pt-BR escolhido pelo usuário. Partes 2/4 não localizadas. Glossário
v0.1.0 aprovado; OCR/inventário ainda não aceitos. Recorte candidato com 12 páginas
de referência; motor/modelo e piloto pendentes.

## Timeline e entregas

| Data | Marco observado | Entrega / evidência | Limitação |
|---|---|---|---|
| 2026-10-09 | Governança adaptada | [Política](docs/governanca/POLITICA.md), [decisões](docs/governanca/DECISOES.md), matriz/registro | Política não implementa serviços RAG |
| 2026-10-09 | Controles e qualidade L4 | [Resultado L4](docs/HARNESS-L4-RESULTADO.md), ferramentas/CI/hooks locais; 64 testes na rodada anterior | L4 de Paladini é infraestrutura; CI remoto não confirmado |
| 2026-10-09 | Eval A+B+C anterior | [Relatório](docs/HARNESS-EVAL-RESULTADO.md), duas duplas de juízes/calibração | Fonte histórica; novas specs não receberam B/C nessa rodada |
| 2026-10-09 | Publicação da base | Commit remoto `d64ea64aa7a3c6efc3b3f645b4581b93dddd9e82`, branch main | Arquivos técnicos; nenhum corpus/PDF publicado |
| 2026-10-09 | Método e agentes especificados | [atomic-spec.md](atomic-spec.md), [metodologia](docs/ESPECIFICACAO-TRADUCAO.md), [specs/skills](rag/traducao/specs/README.md), Plan/Tasks | Piloto bilíngue/visual ainda pendente |
| 2026-10-09 | Frameworks adicionados ao benchmark | [Benchmark](rag/traducao/BENCHMARK-E-SELECAO.md): Python explícito, LangGraph, LangChain | Candidatos; nenhum framework escolhido ou experimento executado |
| 2026-10-09 | Integração/revisão das specs e skills | 69 testes passaram com Docker, lint/tipos/formato/integridade; L4 98/105; Eval A final zero BROKEN; duas revisões independentes | Controles demonstrados; cenários semânticos/modelos/frameworks pendentes |
| 2026-10-15 | Desenho operacional T2 | [Protocolo](rag/traducao/specs/AVALIACAO-T2.md): cenários, oráculos, repetições, orçamento sintético e registro | Selfcheck PASS; Score oficial L4 98/105; 37 referências locais resolvidas; revisão independente com ajuste de D14. Nenhum experimento ou vencedor; piloto depende de T3 |
| 2026-10-15 | Preparação parcial de protótipos | [Interface/plano e locks](rag/traducao/benchmarks/README.md), gerador sintético 8 blocos e cinco mutações | 72 testes passaram com Docker; lint/tipos/formato/integridade; L4 98/105. Revisão independente sem achados bloqueantes; resolução de 42 pacotes sem instalação. Adaptadores, imagens e campanha T4 pendentes |
| 2026-10-15 | Adaptadores e smoke sintético isolado | [Resultado e evidências](rag/traducao/benchmarks/RESULTADO-SMOKE.md): Python/LangGraph/LCEL, fixtures 8/80, 54 invocações com resultados esperados; 74 testes com Docker; L4 98/105 | Campanha completa, recuperação automática e piloto real pendentes; nenhum vencedor ou aprovação documental |
| 2026-10-15 | Campanha sintética T4 concluída | [Resultado](rag/traducao/benchmarks/RESULTADO-T4.md): 465 verificações, 150 medições + 6 warmups; 66 containers; 76 testes com Docker; L4 98/105; revisão independente e 141 hashes conferidos | Todos atenderam aos cenários definidos; bloqueio de efeito incerto não é recuperação automática. Sem piloto real, vencedor T6 ou aprovação documental |

| 2026-10-16 | Entrada real e preparação T3 | [Preparação](rag/traducao/specs/T3-PREPARACAO.md): quatro PDFs/344 páginas, hashes conferidos, en→pt-BR, OCR de 22 páginas, quatro runs CREATED e glossário de 20 termos proposto | Fonte digitalizada exige correção/revisão; OCR-001 aberto. Partes 2/4 ausentes; glossário sem aprovação; sem tradução executada |
| 2026-10-16 | Glossário aprovado e recorte refinado | [Continuação T3](rag/traducao/specs/T3-PREPARACAO.md): decisão local T3-GLOSS-20261016-001; 28 páginas com OCR, quatro correções candidatas, nove registros visuais e caderno de fonte de 12 páginas com nota vinculada | Revisão independente das correções e inventário integral pendentes; ambiguidade original SRC-006 aberta; quatro runs CREATED, sem tradução |
| 2026-10-16 | Auditoria geral de componentes e usuários | [Relatório](docs/AUDITORIA-GERAL-2026-10-16.md): 31 componentes, seis classes de usuários/funções, comparação local/remoto, checks e contraprovas sintéticas | Checkout 11 commits atrás do main; checks locais de 76 e 996 testes aprovados. Dez últimas runs remotas falharam; último log confirma Poppler/Pandoc indisponíveis no CI. Sem integração, publicação ou aprovação documental nesta auditoria |

Resultado da integração/revisão da rodada T1: [ESPECIFICACAO-RESULTADO.md](docs/ESPECIFICACAO-RESULTADO.md).
O histórico Git conserva versões; marcos anteriores não certificam fontes novas.

## Onde vamos e próxima ação

Próximo: revisar independentemente as correções de OCR e os elementos críticos,
tratar a ambiguidade original SRC-006, fechar inventário/IDs e referência/revisor,
motor/runtime e orçamento do piloto T5. Glossário v0.1.0 já aprovado.
Para obra integral, obter partes 2/4. [Entrada T3](rag/traducao/specs/T3-PREPARACAO.md). A comparação sintética de
orquestração está em [RESULTADO-T4.md](rag/traducao/benchmarks/RESULTADO-T4.md).
Depois comparar extração/fidelidade bilíngue/visual antes de selecionar em T6. Manter
estados e evidências reais em [TASKS.md](rag/traducao/specs/TASKS.md).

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
