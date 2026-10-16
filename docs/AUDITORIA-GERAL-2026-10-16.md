# Auditoria geral do Inteligência SOT — 16/10/2026

Fuso de apresentação: America/Cuiaba. Auditoria técnica de código, mecanismos,
configuração, continuidade, usuários e evidências. Não é auditoria bilíngue do
livro, pentest exaustivo, nova aprovação documental ou liberação de corpus.

## Resultado e base de comparação

O checkout desta sessão estava desatualizado: `ca5e4b5` com alterações locais,
enquanto o `main` remoto observado é `673e33475049bf1dfc53c135e1ed3d395c6e01d5`,
11 commits à frente. Foram preservadas ambas as linhas: leitura/testes da árvore
local e cópia isolada do commit remoto, sem reset, merge, commit ou push.

O destino remoto é público, confirmado pelo conector e por GET anônimo HTTP200.
A versão remota registra escolha do usuário de manter código/documentação técnica
públicos em15/10. Isso não é, por si só, um incidente de privacidade. A afirmação
privado do checkout antigo está defasada; nenhuma visibilidade foi alterada.
No tip remoto atual não foram encontrados PDFs/chaves/.env por nome de arquivo,
além de placeholders `.gitkeep`. Isso não é auditoria integral de conteúdo,
histórico remoto, forks, caches ou armazenamento privado. No histórico local
alcançável também não apareceram caminhos terminados em PDF/PEM/KEY. A cópia
remota completa teve898 objetos alcançáveis e355 blobs examinados: nenhum
começou com a assinatura PDF e nenhum caminho tinha extensão PDF/PEM/KEY. Isso
não recupera objetos remotos inacessíveis nem substitui auditoria de segredos.

A suíte local antiga passou, mas não valida a implementação remota mais nova.
O CI remoto está vermelho: dez últimas runs falharam; a última falhou em testes,
com Score/Eval A pulados. Os logs obtidos pelo conector confirmam dependências documentais ausentes: `/usr/bin/pdftotext` e a verificação de Pandoc. A correção é provisionar o runtime documental no workflow, não reduzir os checks.

## Achados e prioridades

### AG-01 — P1: A sessão usa base antiga, com alterações locais e duas linhas de evolução diferentes

**Tipo/escopo:** divergência operacional

**Evidência:** HEAD local ca5e4b5; main remoto 673e33475049bf1dfc53c135e1ed3d395c6e01d5, 11 commits à frente, nenhum atrás. 108 arquivos rastreados locais versus 271 blobs no tip remoto. T4 local permanece não commitada; novos helpers remotos não existem neste checkout.

**Efeito:** Continuar por este handoff pode duplicar trabalho, relatar limitações já corrigidas ou usar gates antigos. A T4 local não valida os novos controles remotos.

**Ação recomendada:** Reconciliar linearmente as alterações técnicas com o main atualizado, preservando PDFs, runs e evidências privadas. Não fazer pull/reset/overwrite automático sobre a árvore suja. Escolher uma base operacional e criar novas runs quando os vínculos mudarem.

**Estado:** aberto; integração não executada nesta auditoria

### AG-02 — P1: Dez últimas execuções do CI falharam

**Tipo/escopo:** falha remota observada

**Evidência:** API retornou 12 runs: dez falhas recentes e duas anteriores bem-sucedidas. Run 38922314322, HEAD 673e334: etapa Tests including Docker sandbox falhou; Score e Eval A foram pulados. Anotação informa exit code 2. Logs via conector: **106 falhas,707 aprovados e185 erros**, em50,51s; `FileNotFoundError` em `/usr/bin/pdftotext` e `Absolute Pandoc executable required`. O workflow não provisiona ferramentas documentais de sistema.

**Efeito:** Passes locais e L4 não comprovam que o CI remoto está verde.

**Ação recomendada:** Provisionar e verificar Poppler/Pandoc e as dependências Tesseract/eng/fontes usadas pelo OCR; fixar ambiente/versões adequados e exigir nova run completa bem-sucedida. Não dispensar os checks por falta de binário.

**Estado:** causa principal da última run confirmada pelo conector GitHub, após rotas gh não retornarem logs úteis. As demais falhas remotas não foram diagnosticadas individualmente

[Execução remota](https://github.com/Andraus35/Inteligencia-SOT/actions/runs/38922314322).

### AG-03 — P1: Há controles implementados, mas a cadeia final de tradução continua bloqueada

**Tipo/escopo:** precondição de produção pendente

**Evidência:** Manifesto remoto declara pilot_approved=false, gold_reference_approved=false e corpus_approved=false. Handoff atual registra referência OCR candidata, revisão competente pendente e NOT_QUALIFIED. Imagem real continua Python offline sem backend tradutor instalado.

**Efeito:** Instalação de um framework, mais testes sintéticos ou pontuação estrutural não concluem a tradução.

**Ação recomendada:** Fechar revisão competente da fonte/OCR, referência e glossário por escopo/hash; definir backend local verificável e configuração; executar novo piloto com auditoria. Integrar saída Markdown ao fluxo final somente com contrato próprio.

**Estado:** bloqueio intencional dos controles; não é bypass nem aprovação documental

### AG-04 — P2: Hooks configurados para Claude não estão automaticamente ativos no Codex

**Tipo/escopo:** limite de ativação

**Evidência:** settings.json remoto registra eventos e CONTEXTO-OPERACAO.md declara dependência do cliente. Hooks pre-commit existem no checkout principal, mas são da base antiga.

**Efeito:** Ferramentas diretas no host não passam obrigatoriamente pelo gateway de contexto/guard; hash não prova leitura cognitiva ou aprovação humana.

**Ação recomendada:** Registrar o executor realmente mediado e usar os comandos explícitos no Codex; conferir reinstalação do pre-commit após reconciliação. Não apresentar configuração como ativação universal.

**Estado:** limite documentado; ativação automática deste cliente não demonstrada

### AG-05 — P2: publicar.sh exige destino privado e não atende ao destino público atual

**Tipo/escopo:** mecanismo histórico ocioso

**Evidência:** Linhas 15–16 do script exigem isPrivate=true; README remoto explica que esse publicador é histórico. O mesmo README ainda contém uma frase residual sobre este repositório privado. DEC-ENVIO-003 no ledger remoto conserva destino privado; a declaração de escolha pública está no README/manifesto, sem entrada aditiva específica nesse livro de decisões.

**Efeito:** Invocar o script atual no repo público falha; referências genéricas a publicação podem levar ao procedimento errado. .gitignore sozinho não fiscaliza conteúdo já rastreado/forçado.

**Ação recomendada:** Marcar o script como histórico no índice operacional e especificar um publicador técnico atual com revisão/allowlist do conteúdo e validação dos commits. Corrigir a frase residual. Não alterar visibilidade por inferência. Consolidar a mudança em decisão aditiva com a evidência real, preservando o histórico e sem inventar nova autorização.

**Estado:** não executado; nenhum push realizado

### AG-06 — P2: make setup não reconstrói todo o ambiente de pesquisa/tradução

**Tipo/escopo:** dependências e portabilidade

**Evidência:** uv.lock/pyproject fixam ferramentas dev; helper translation_stress_independent importa ReportLab dinamicamente. ReportLab, torch, transformers e CTranslate2 não estão no venv dev consultado. Dados/modelos privados e ferramentas de sistema têm ciclo separado.

**Efeito:** Código e testes centrais disponíveis não tornam todo helper histórico ou backend reproduzível em um clone novo.

**Ação recomendada:** Documentar ambientes separados e criar locks/manifestos/provisionamento para extras necessários. Tratar versões declaradas historicamente como histórico, não disponibilidade atual.

**Estado:** limitação confirmada de provisionamento; não instaladas novas dependências

### AG-07 — P2: Git público não restaura pacotes fonte/revisão/modelos

**Tipo/escopo:** continuidade de dados

**Evidência:** Quatro partes principais estão disponíveis aqui. O manifesto remoto referencia também dois recortes e um pacote OCR de 79 regiões que não vieram no clone técnico. O campo de repositório privado continua com bloqueio histórico de criação.

**Efeito:** Recriar OCR parcial nesta base não restaura os pareceres e vínculos da preparação remota.

**Ação recomendada:** Restaurar somente os pacotes privados autorizados com hashes; inventariar presenças/ausências. Não publicar dados para contornar a lacuna, nem reutilizar aprovação de outro escopo.

**Estado:** pendência de dados; estado atual de um repositório privado alternativo não foi consultado

### AG-08 — P2: API da branch informa protected=false; identidade do aprovador não é autenticada pelos JSONs

**Tipo/escopo:** limite administrativo

**Evidência:** GET anônimo da branch main retorna protected=false. Consulta detalhada de branch protection retornou 403. Lista de colaboradores retornou apenas Andraus35, admin. Strings reviewer/accepted_by continuam declarações.

**Efeito:** Os checks do repositório não demonstram uma barreira administrativa obrigatória de revisão/CI ou autenticação humana.

**Ação recomendada:** Se desejado pelo proprietário, definir checks obrigatórios e política de revisão no GitHub, com configuração administrativa própria. Conservar distinção entre papéis e contas.

**Estado:** regras adicionais/escopo administrativo não auditados integralmente; nenhuma configuração alterada

### AG-09 — P3: Execuções de stress e imagens antigas devem ter classificação de histórico, não remoção automática

**Tipo/escopo:** manutenção de experimentos

**Evidência:** translation_stress_independent e translation_review_faults não aparecem como testes diretos no inventário textual; há finalidades históricas e dependências/IDs fixos. Captura inicial: zero containers, 25 imagens, 307.7 MB de uso compartilhado; cache local cerca de 1.1 GB.

**Efeito:** Ocioso não equivale a defeituoso. Remoção indiscriminada pode destruir reprodutibilidade; instalar tudo no runtime real ampliaria manutenção sem concluir T3.

**Ação recomendada:** Catalogar dono, entrada, saída e política de retenção por experimento; manter só os componentes necessários no caminho de produção. Não executar prune/remoção nesta auditoria.

**Estado:** inventariado; retenção não alterada

### AG-10 — P3: Persistem pequenas ambiguidades e avisos de plataforma

**Tipo/escopo:** higiene documental e de dependências

**Evidência:** README remoto mistura destino público confirmado com uma frase privada residual. Não há LICENSE geral/CODEOWNERS na árvore auditada; licenças dos vendors estão preservadas. Anotações do CI alertam actions com Node20 depreciado e migração de ubuntu-latest.

**Efeito:** Leitores podem inferir licença/permissão ou compatibilidade de ambiente indevidas; atualizações do runner podem mudar reprodução.

**Ação recomendada:** Corrigir terminologia, registrar escolha explícita de licença geral se houver intenção de reutilização e atualizar actions/imagem do runner após validação. CODEOWNERS é opção de governança, não autenticação por si só.

**Estado:** recomendação; sem alteração de licença ou políticas

## Mecanismos antigos: reprodução e correções já presentes no remoto

As contraprovas desta auditoria usaram somente fixtures sintéticas descartáveis,
sem alterar runs reais ou o livro. Na versão local antiga:

- Alterar AGENTS da tradução, os dois masters ou o manual não invalida `load_run`;
  o contexto novo contém os bytes alterados, sem mudar os vínculos da run.
  O controle positivo de mutação de COMUM.md foi corretamente recusado.
- Com parecer sintético positivo, o gate aceita inversão de condição, troca da
  associação de números, fórmula exibida diferente do campo preservado, PDF stub,
  identidade de modelo/aprovação fictícia e página positiva sem prova física.
  Parte desses comportamentos é limite declarado do gate antigo, não prova de
  uma aprovação humana real ou ataque executado contra produção.

**Não atribuir essas reproduções automaticamente ao main atual.** O remoto
adicionou `continuity_sha256`, vínculos do engine e testes de drift desses
mesmos documentos; o gate de produção confere fonte física, texto/raster e JSON
contra o mesmo perfil aprovado. A suíte remota verifica esses controles.
Referência incorreta, julgamento semântico errado ou identidade humana falsa
continuam limites de confiança, explicitados pelo código e pelos relatórios.
Os probes locais ficam em `mechanism-probes.json`, com escopo separado.

## Tabela de características, finalidade, usuários e estado

Estados: implementado não significa apto à produção; histórico significa evidência
de uma versão/cenário anterior; candidato significa pesquisado sem adoção;
bloqueado significa precondição não satisfeita. Nenhum componente foi removido
ou instalado por estar ocioso.

| Componente | Características | Finalidade | Usuários / funções | Estado auditado | Escopo |
|---|---|---|---|---|---|
| Harness Python + Docker | Máquina de estados, locks, hashes, sandbox offline e papéis com escrita separada. | Controlar o fluxo documental e impedir avanços inválidos. | Host confiável; coordenador, tradutor e auditor | Implementado; suíte local passou; versão remota possui controles adicionais. | Ambos; código diferente |
| CTX-01 / context_guard | Snapshot, rehash, recibo por sessão, escrita mediada e bootstrap com nonce. | Vincular instruções à execução e recusar contexto divergente. | Host e processos lançados | Implementado no remoto; ausente no checkout principal antigo. Não prova compreensão do LLM. | Remoto |
| context_impact / simetria | Fatos selecionados, dependências, obrigações do índice e cadeia Git. | Conferir continuidade documental de alterações. | Mantenedor; pre-commit; CI | Implementado no remoto; não verifica toda a prosa livre. | Remoto |
| PyMuPDF / pypdf | APIs PDF 1.26.6 / 6.10.0 no Python de sistema observado. | Inventariar páginas/imagens, extrair e compor referências. | Preparação documental / tradutor | Disponíveis no host; não são tradutores nem equivalem a PyMuPDF 2.x. | Host atual |
| Poppler | pdftotext e pdftoppm; texto e raster por página. | Conferir identidade visual/textual e produzir evidências. | Preparação; gate de artefato; auditor | Disponível no host; binários/configuração devem corresponder ao contrato. | Host e remoto |
| Tesseract | OCR local eng, com observações TXT/TSV e hashes. | Preparar texto candidato a partir de scans. | Preparação / tradutor; revisão do auditor | Disponível; OCR do livro continua candidato, com defeitos conhecidos. | Host e remoto |
| translation_ocr_projection | Geometria, agrupamentos, linhagem, recortes e observações brutas. | Preparar referência OCR rastreável antes da produção. | Preparação documental; auditor de fonte | Implementado no remoto; pacote privado de 79 regiões/137 IDs não foi restaurado neste checkout. | Remoto |
| translation_ocr_source | Contrato OCR independente, páginas/regiões e vínculos ao original. | Aceitar fonte OCR somente com referência e revisão exigidas. | Host confiável; auditor de fonte | Implementado no remoto; rascunho não aprovado é recusado. | Remoto |
| translation_artifact_gate + production_gate | Perfis de texto/raster congelados; JSON vinculado ao mesmo perfil. | Impedir PDF divergente da referência revisada na aprovação. | Host / gate; auditor prepara evidências | Integrado no remoto; no código antigo há apenas assinatura PDF + hashes. Referência errada continua sendo risco. | Remoto; diferença local material |
| translation_verify + hybrid_review | Regras determinísticas, evidências contextuais e validação de parecer P. | Compor verificações textuais e revisão bilíngue/visual. | Auditor; coordenação do host | Implementado no remoto; validar JSON não executa novo LLM nem autentica revisão humana. | Remoto |
| translation_run_preflight | Freeze/verify de entradas, projeções, prompts e contagens. | Prevenir arquivo trocado, subconjunto errado ou contexto parcial. | Coordenador e avaliações de maturidade | Implementado no host remoto; procedimento não equivale a qualidade da saída ou pré-registro externo autenticado. | Remoto |
| translation_maturity | Avaliador separado, contrato/hash confiáveis, métricas e critérios de qualificação. | Qualificar evidência experimental dentro de escopo declarado. | Avaliador técnico; responsável pela revisão | Implementado; resultado documentado NOT_QUALIFIED. Não concede 98% de fidelidade ao livro. | Remoto |
| translation_markdown + Pandoc | Exportação rastreável, reconstrução e round trip de rascunho. | Gerar Markdown a partir de referência bilíngue candidata. | Tradutor/preparação; usuário leitor | Pandoc disponível; helper remoto implementado como draft. Entrega Markdown pelo launcher permanece pendente. | Host e remoto |
| Marian / CTranslate2 | Baseline Helsinki-NLP/opus-mt-tc-big-en-pt, int8/CPU, configuração histórica. | Comparar tradução local e diagnosticar decoder. | Tradutor experimental; avaliador | Histórico documentado; ambiente/pesos privados não demonstrados neste runtime. Não é cadeia final qualificada. | Histórico remoto |
| LLMs internos de tradução e auditoria | Papéis separados e prompts/contextos; versões exatas não expostas em registros remotos. | Traduzir e revisar contextual/visualmente. | Tradutor e auditor; revisão competente permanece externa | Usados historicamente; identidade/reprodutibilidade completa pendentes, sem backend autônomo validado no job atual. | Histórico e preparação |
| Python explícito / cursor + SQLite | Fluxo e recibos duráveis compartilhados na campanha sintética. | Baseline de orquestração e retomada. | Desenvolvimento / benchmark | T4 local executada sobre a versão antiga; código/resultados ainda não integrados ao main remoto. | Somente trabalho local não commitado |
| LangGraph | StateGraph + SqliteSaver com durabilidade síncrona no protótipo. | Comparar estado/checkpoint/retomada. | Desenvolvimento / benchmark | Executado em imagem experimental local; no main remoto continua candidato. Sem adoção para tradução real. | Local experimental; remoto planejado |
| LangChain / LCEL | RunnableLambda/pipe e cursor externo no protótipo. | Comparar composição de etapas sob os mesmos callbacks. | Desenvolvimento / benchmark | Executado em imagem experimental local; não é tradutor nem seleção de produção. | Local experimental; remoto planejado |
| Docling | Parser estruturado/OCR, Markdown e JSON; opção de protótipo. | Comparar extração e estrutura documental. | Preparação / desenvolvimento | Pesquisado; não instalado no Python do host consultado; não homologado. | Candidato remoto |
| MinerU / Marker / olmOCR / PaddleOCR | Famílias alternativas de parsing/OCR/VLM, com requisitos distintos. | Comparar estrutura, fórmulas, tabelas e Markdown. | Preparação / desenvolvimento | Pesquisados; não confundir sugestão arquitetural com execução validada. | Candidatos remotos |
| BabelDOC / PDFMathTranslate | Tradução e reconstrução de PDF; stacks compartilhados. | Avaliar saída diagramada e fidelidade visual. | Tradutor / desenvolvimento | Candidatos não homologados; não são dois backends independentes por definição. | Candidatos |
| WMT24++ / challenges / stress | Painéis públicos, mutações e relatórios por cenário. | Diagnosticar detectores e configurações; manter regressões. | Desenvolvimento; auditor técnico | Helpers históricos/manuais; não são produção nem prova populacional de qualidade. | Remoto |
| translation_stress_independent / review_faults | Execuções históricas com IDs/saídas imutáveis e entradas prévias. | Reproduzir famílias específicas de falhas e recusa. | Desenvolvimento / revisor técnico | Sem integração automática geral; independent depende de ReportLab fora do lock dev observado; não apagar como código morto sem inventário. | Remoto histórico |
| Ruff / mypy / pytest / pre-commit | Ferramentas dev fixadas no uv.lock e hooks locais. | Conferir código, tipos, formato e regressões. | Mantenedor / desenvolvedor | Funcionam no checkout principal; os hooks instalados aqui são da versão antiga. | Ambos; configurações diferentes |
| GitHub Actions | Workflow de checks em PR e push main; contents:read. | Executar qualidade remota continuamente. | Contribuidores; mantenedor; GitHub Actions | Ativo, com dez últimas runs falhando na leitura desta auditoria; latest falha em testes e pula Score/Eval. | GitHub remoto |
| Harness Score Paladini | Scanner estrutural 1.8.1, L4 98/105 na medição local. | Medir controles e estrutura do repositório. | Desenvolvimento / manutenção | Executável; score não prova execução do CI, ativação dos hooks ou tradução correta. | Ambos |
| Harness Eval A/B/C | A determinístico; B/C requerem juízes e escolhas reais. | Avaliar instruções/referências, redundância e utilidade. | Mantenedor; revisores técnicos | Instrumentação existe; nova rodada não executada nesta auditoria. Histórico não certifica fontes novas. | Ambos |
| Hooks Claude Code | SessionStart/PreToolUse/PostToolUse no remoto; guard e feedback. | Mediar ferramentas em clientes que ativem a configuração. | Agentes em Claude Code | Configuração não ativa hooks no Codex. A ativação automática deste cliente não foi demonstrada. | Cliente específico |
| publicar.sh | Confere main, árvore limpa, origem e destino privado antes de push. | Publicador histórico do destino privado. | Mantenedor / host confiável | Histórico e incompatível com o destino público atual; README remoto declara esse limite. Nenhum push foi executado. | Ambos; aposentado para destino atual |
| Dados privados e continuidade | input/runs/work ignorados; hashes/caminhos em manifesto técnico. | Reter fontes e evidências sem publicá-las no Git público. | Proprietário; coordenação autorizada | Quatro partes principais disponíveis; pacotes privados e dois recortes referidos no main não estão comprovados neste clone. | Dados locais e dependências privadas |
| RAG / embeddings / índice vetorial | Contratos de desenho e aprovação separada do corpus. | Recuperação futura com fontes rastreáveis. | Futuros usuários de consulta; mantenedor | Planejado para depois da tradução. Ausência intencional, sem serviço implementado. | Futuro |

## Usuários, contas e responsabilidades

| Usuário / função | Finalidade / identificação | Permissão observada | Limite da evidência |
|---|---|---|---|
| Andraus35 | Conta proprietária e única retornada pela listagem paginável de colaboradores consultada. | admin; maintain/push/pull/triage true | API GitHub atual; não inferido de autor Git. |
| Andraus Dev | Nome autoral em dois commits locais; Andraus35 aparece em 64. | Permissão GitHub não inferível desse nome. | Metadado local; pode ser identidade autoral/alias, sem provar uma segunda pessoa. |
| Público externo | Pode ler/clonar o repositório público. | Leitura pública; não concede escrita. | GET anônimo HTTP 200; private=false. |
| GitHub Actions | Identidade de serviço do workflow. | contents: read configurado. | Não é revisor humano nem aprovador de tradução. |
| Coordenador / tradutor / auditor | Três funções operacionais do processo. | Separação de escrita no launcher; controles no host confiável. | Não são três contas GitHub nem ACLs de usuários humanos. |
| Revisor humano competente / usuário aprovador | Aceite de regras críticas, glossário e liberação separada do corpus. | Autoridade por decisão real, não por string JSON. | Pessoa/revisão não autenticada automaticamente pelos scripts. |

## Ordem recomendada

1. Fixar a base operacional atual e reconciliar o trabalho local com os11 commits
   remotos, preservando evidências e dados. Os experimentos T4 locais ainda não
   integrados não se tornam comparação dos controles novos por herança.
2. Resolver a falha remota do CI e confirmar uma run completa verde; não usar L4
   local para dispensar esse diagnóstico.
3. Restaurar os pacotes privados necessários e concluir revisão competente da
   fonte/referência. Registrar backend/configuração real, com lacunas declaradas.
4. Executar novo piloto e integrar a entrega Markdown com auditoria e gates.
5. Retomar seleção de frameworks/conversores quando houver entradas e critérios
   que permitam comparação útil; manter RAG posterior e aprovação separada.

## Verificações desta auditoria

- Checkout principal `ca5e4b5 + alterações locais`: `make check` passou;
  **76 testes com Docker**, governança, lint, mypy e formato; L4 **98/105**.
- Cópia isolada do remoto `673e334`: governança, simetria, Ruff, mypy, formato,
  suíte com `TRANSLATION_TEST_DOCKER=1` e Score passaram. **996 testes aprovados,
  zero falhas e zero pulados, em744,74s**; L4 **98/105**. Usaram as versões dev
  já fixadas no lock e instaladas no venv local, sem nova instalação.
- `scripts/context_impact.py ci` passou na cópia remota, verificando o commit
  `673e334` e40 alterações com suas obrigações documentais. Coerência semântica
  não foi certificada.
-11 contraprovas locais em fixtures: cinco mutações de documento (quatro aceitas
  indevidamente pelo código antigo e uma corretamente recusada) e seis limites
  do gate antigo. Não foram injetadas em fontes ou runs reais.
- Metadados GitHub, colaboradores, visibilidade, branch,12 runs e logs da última
  run consultados. CI remoto:106 falhas,707 aprovados e185 erros; falta de
  `/usr/bin/pdftotext` e falha na verificação do executável Pandoc confirmadas.
  Esse resultado remoto permanece diferente da repetição local bem-sucedida.
- Histórico remoto alcançável:898 objetos/355 blobs, sem assinatura PDF ou
  caminhos PDF/PEM/KEY. Quatro PDFs principais locais mantêm seus hashes esperados.
  A verificação não pretende detectar todo segredo ou cópia externa de conteúdo.
- Árvore técnica da cópia remota permaneceu limpa; HEAD principal não mudou.
  Nenhum código operacional existente mudou durante a auditoria. Foram criados
  relatório/CSV e evidências locais e atualizados catálogo/roadmap. Dados privados,
  modelos, governança registrada e manifestos reais foram preservados.
- `git diff --check` sem erros;31 componentes, seis classes de usuários/funções
  e dez achados conferidos. Nenhum merge, commit, push ou mudança de visibilidade.
- Eval A/B/C novo, nova inferência, nova tradução, revisão humana e liberação de
  corpus **não executados**. Os testes de software não são casos de
  calibração linguística.


Dados brutos e contraprovas estão em
`rag/traducao/work/auditoria-geral-20261016/`, ignorados pelo Git. Contêm snapshots
públicos, logs de checks e metadados técnicos; não houve upload de PDFs ou chamada
a provedor de tradução. A cópia isolada remota não substitui o checkout principal.
Os resultados não cobrem todo backend/modelo, semântica do livro, todos os
visualizadores PDF, identidade humana ou autorização administrativa completa.
