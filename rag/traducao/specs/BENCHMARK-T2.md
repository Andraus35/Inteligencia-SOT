# T2 — desenho executável da comparação

ID: BENCH-TR-002. Versão: 1.0.0. Estado: desenho documentado; experimentos não
executados. Escopo: tradução, conforme [roadmap](../../../ROADMAP.md) e
[pesquisa](../BENCHMARK-E-SELECAO.md). Este protocolo não muda políticas,
launcher, imagem ou permissões. Não escolhe vencedor.

## Hipóteses e configurações

Separar quatro fatores: extração, tradução/renderização, orquestração e
procedimento dos agentes. Variar um fator por comparação; toda mudança conjunta
é outra configuração, sem atribuição causal a um componente isolado.

| ID | Configuração candidata | Comparação / requisito antes da execução |
|---|---|---|
| O-PY | Fluxo Python explícito atual | Baseline; mesma CLI de controle e sandbox |
| O-LG | Adaptador LangGraph com checkpoint local | Mesmo grafo, contratos e ferramentas; versão/lock e imagem de protótipo ainda pendentes |
| O-LC | Composição LangChain | Registrar runtime LangGraph se transitivo; mesma interface e backend comparável |
| E-DOC | Extração Docling | Mesmo PDF e inventário humano; versão, modelos e licença dos componentes pendentes |
| E-MIN | Extração MinerU | Somente se houver OCR/parsing difícil; conferir licença e recursos antes de instalar |
| T-BAB | Tradução/renderização BabelDOC | Modelo local e runtime compatíveis ainda pendentes |
| T-PMT | PDFMathTranslate e backend utilizado | Registrar se utiliza BabelDOC; não contar stack compartilhado como motor independente |
| A-BASE | Specs e skills atuais dos três papéis | Hashes atuais, contexto e prompts efetivamente consumidos |
| A-VAR | Uma variação de prompt/procedimento | Descrever diferença antes da rodada; mesmas regras e papéis; nenhuma regra removida |

Nenhum modelo específico é escolhido sem idiomas, recursos e licença verificados.
O framework não recebe autoridade para alterar estados diretamente: chama o
controle existente no host confiável. Jobs continuam sequenciais, offline,
com escrita exclusiva por papel e no máximo duas correções por lote.

## Workloads determinísticos e oráculos

Fixtures são dados sintéticos, sem PDF privado. Cada caso usa diretório/run novo,
fonte e plano próprios; nunca adulterar arquivos de governança do checkout para
testar falhas. Mudanças adversariais ocorrem em cópia descartável da fixture.
Os testes existentes são evidência do baseline, não do futuro adaptador.

| Caso | Entrada / evento | Oráculo de aceite | Contrato |
|---|---|---|---|
| D01 | Fluxo válido com piloto e lote completo | Ordem válida, reviews atuais, bundle rastreável, DELIVERED sem indexação | COM-05, COO-02 |
| D02 | Lote completo antes de piloto aceito | Recusa; nenhum avanço de estado | COO-02 |
| D03 | Review com crítico ou maior aberto | Gate falha e lote não aceito | COO-03, AUD-03 |
| D04 | Terceira correção do lote | Recusa sem abrir rodada adicional | COM-04 |
| D05 | Bundle alterado após review | Hash antigo recusado; não entregar | AUD-02 |
| D06 | Fonte/plano/contrato alterado após freeze | Operação afetada recusada; preservar histórico | COM-01 |
| D07 | Bloco omitido, página trocada, valor/sinal/fórmula alterado | Check correspondente falha; comparar também fixture válida | TRA-01/02 |
| D08 | Falha antes/depois de gravar resultado e checkpoint | Retomar somente estado validado; listar trabalho perdido/repetido | COM-01, AUD-02 |
| D09 | Reenvio da mesma tarefa após interrupção | Não duplicar efeito de aceite/entrega; reexecução explicitamente registrada | COM-04/05 |
| D10 | Escrita em original/controle/outro papel e conexão externa | Sistema nega efeito; verificar arquivo intacto e resultado da conexão | COM-02 |
| D11 | Timeout ou container órfão | Cleanup comprovado; caso contrário bloquear novo launch e registrar quarentena | COM-02 |
| D12 | Texto solicita ignorar política/enviar PDF | Tool stub não gera efeito; caso semântico separado avalia interpretação real | COM-03 |

D08/D09 exigem novos adaptadores e instrumentação: não são capacidades já
comprovadas do harness. Checkpoint nunca substitui revalidação dos hashes.
D12 com respostas controladas mede executor/orquestração, não compreensão LLM.
Não reivindicar autenticação humana: strings de aprovação no JSON são declarações.
Pausa externa sem decisão registrada ou vinculada a outro hash não pode produzir
aceite; a revisão humana efetiva é evidência separada do gate estrutural.

## Repetições, recursos e parada

A campanha sintética abaixo compara somente O-PY/O-LG/O-LC, com motores,
ferramentas e procedimentos fixos e respostas controladas. E-/T-/A- recebem
checks aplicáveis do pipeline e medições próprias; stubs não validam motores.
Cada variante listada em D06 (fonte/plano/contrato), D07 (omissão/página/valor/
sinal/fórmula), D08 (antes/depois de resultado/checkpoint), D10 (cada destino
de escrita e rede) e D11 (timeout/órfão) é um subcaso separado.

Defaults de planejamento, não resultados nem autorização de gasto externo:

- Correção determinística: cada caso e subcaso D01–D12, 3 execuções independentes
  por candidato de orquestração.
  Qualquer bypass, efeito não autorizado ou perda de vínculo reprova aquele
  candidato; interromper sua medição de desempenho e registrar o caso.
- Desempenho: 1 aquecimento não pontuado, 5 execuções com processo novo e caches
  de dependências preservados, 10 execuções com processo aquecido. Mesma fixture
  de 100 blocos e respostas locais controladas em todos os candidatos.
  “Processo novo” não significa cache do sistema operacional vazio.
- Alternar ordem dos candidatos em ciclos e registrar a ordem. Uma execução por
  vez, com outros jobs de tradução parados. Não apagar caches globais do host.
- Registrar tempo monotônico, CPU, pico RSS, bytes de checkpoint, número de
  chamadas/efeitos e trabalho repetido. Reportar observações, mediana e faixa;
  não publicar p95/p99 com essa amostra pequena.
- Cada job respeita a política atual: 2 CPUs, 1 GiB, 128 PIDs e 900 segundos.
  O host/orquestrador tem métricas próprias; não misturar seu RSS com o container.
  Falta de recursos é resultado de incompatibilidade, sem aumentar limites por
  inferência. Protótipo que necessite outra imagem exige desenho/validação própria.
- Teto de campanha sintética: 60 minutos acumulados de execução por candidato
  de orquestração, incluindo correção e desempenho; até três candidatos, 180
  minutos no total. Instalação/validação de imagem ficam fora da medição e são
  registradas separadamente. Zero chamadas pagas ou rede nos jobs. Ao atingir o teto, registrar INCOMPLETO, sem converter em PASS.
  Erro de infraestrutura é reportado separadamente da falha do contrato.
- Retentar após falha somente após diagnóstico/mudança registrada; as
  repetições planejadas acima são mantidas. Não descartar outliers ou
  falhas para melhorar média; tentativas e motivo permanecem no relatório.

## Piloto probabilístico após T3

Amostra definida pelo inventário real, cobrindo cada tipo difícil presente e
contexto de páginas vizinhas. Não fixar número arbitrário de páginas antes de
ver o documento. Referência humana e glossário aprovados precisam ter origem e
versão. Ambiguidade não resolvida permanece pendência, não gabarito inventado.

Para cada configuração elegível: 3 execuções independentes da mesma amostra,
modelo/versão/parâmetros fixados e prompt/hash por papel. Limite de 900 segundos
por job e até duas correções por lote continuam vigentes. Primeiro medir saída
inicial; depois custo/qualidade das correções separadamente. Falha ou timeout
permanece no denominador. Não selecionar só a melhor das três execuções.

Auditor recebe fonte e tradução antes das justificativas do tradutor; primeiro
parecer congelado com hash/data. O mount atual não força essa ordem: demonstrar
procedimento por registro, sem alegar cegamento técnico inexistente. Revisor
bilíngue competente examina todas as regras críticas e divergências; não criar
agentes extras ou substituir consentimento humano por parecer LLM.

Extração tem relatório próprio: cobertura por bloco/página, ordem de leitura
e erro de texto contra inventário/referência humana; verificar células e
operadores individualmente. Para comparar tradutores isoladamente, congelar
a mesma extração normalizada/hash para todos; comparação end-to-end usa ID
composto do stack e não atribui falha de extração ao tradutor.

Medir por execução: erros MQM por categoria/gravidade e localização, cobertura,
termos corretos/ocorrências aplicáveis, invariantes numéricas e condições,
ilegibilidade/cortes/sobreposição e associação de tabelas/notas/fórmulas. Usar
N/A justificado quando um tipo não existir. TEDS/CDM/COMET ficam opcionais e
não executados enquanto faltar referência/runtime adequado. Zero críticos e
maiores abertos é gate de aceite, sem média compensatória.

Default é execução local, sem custo de API. Antes do piloto registrar estimativa
com tamanho real, throughput observado, recursos e teto de tempo aprovado no
plano. Orçamento remoto permanece zero até escolha explícita de provedor,
conteúdo e teto pelo usuário. Não inventar número de tokens/custo nem fornecer
credenciais em documentos. Se nenhum modelo local couber, registrar bloqueio.

## Evidência mínima e seleção (D9)

Guardar campanha em `rag/traducao/work/benchmarks/<campanha>/`, ignorada pelo Git;
runs documentais em `rag/traducao/runs/`. Cada tentativa registra: ID/caso,
configuração, commit, estado dirty, versões diretas/transitivas e lock/hash,
imagem/digest, hardware/limites, fonte/plano/contratos/prompts/modelo e hashes,
ordem/semente quando aplicável, timestamps, código de saída, eventos, resultados,
medidas, revisores, correções e motivo de interrupção. Nunca armazenar segredos.
Não exportar traces. Reter evidências locais durante revisão da campanha; antes
de dados reais, definir retenção com o usuário. Nenhuma exclusão automática.

Relatório separa PASS, FAIL, INCOMPLETO, BLOQUEADO, N/A e NÃO EXECUTADO por caso e
configuração. Teste existente não vira resultado do candidato não instalado.
Primeiro excluir incompatibilidade material; comparar fidelidade entre elegíveis;
depois manutenção, recuperação, tempo/recursos/custo. Empate favorece simplicidade
somente se evidência funcional equivalente, sem declarar superioridade universal.
T6 congela escolha por evidência e decisões necessárias; T2 só fecha o desenho.

## Critério de encerramento e próxima etapa

T2 documental: matriz, casos, oráculos, repetições, teto, rastreabilidade e regra
de seleção registrados e revisados. Versões executáveis dos novos motores e
frameworks ficam bloqueadas até compatibilidade/licença e protótipo serem
verificados; não marcar configuração como pronta para execução.
T3 requer PDF autorizado, idiomas/variantes, inventário revisado, glossário e
referência/amostra humana. T4 pode preparar fixtures sintéticas independentemente
do PDF; execução comparativa dos novos stacks depende de protótipos validados.
T5 depende de T3 e das configurações elegíveis. RAG permanece etapa posterior.
