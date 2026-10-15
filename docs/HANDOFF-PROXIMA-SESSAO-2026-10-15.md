# Handoff para a próxima sessão — 15/10/2026

Fuso de referência: America/Cuiaba. Repositório local:
`/workspace/Inteligencia-SOT`; branch observada `work`.

**Retomar em T3: fechar os requisitos do documento e os controles para uma nova
execução. O piloto formal novo não foi iniciado nem aprovado.** A redação da
ambiguidade já foi escolhida pelo usuário; não pedir novamente essa decisão.
Maturidade permanece `NOT_QUALIFIED`, sem comprovação de98% ou fidelidade100%.

## Primeira ação da próxima sessão

1. Ler `AGENTS.md`, `CATÁLOGO.md`, `ROADMAP.md`, política/matriz/decisões gerais e
   este handoff. Antes de trabalhar na tradução, cumprir a leitura local de
   `rag/traducao/AGENTS.md`, masters, procedimentos, specs e skills aplicáveis.
2. Conferir [recibo deste handoff](handoff-next-session-20261015.json),
   [fechamento anterior](book-block-validation-20261015.json) e os arquivos
   apontados. Se faltar conteúdo local ou houver divergência, diagnosticar antes
   de executar; não regenerar hashes apenas para fazer o gate passar.
3. Começar pelo **P1 abaixo: integração da proteção literal de sinais na produção**.
   A preparação do contrato OCR também pode avançar sem solicitar aprovação de
   rotina. Não presumir aprovação humana, do glossário ou do piloto.

O pedido atual foi somente entregar o handoff. Nesta entrega não houve correção
no motor, nova inferência/tradução, execução de piloto ou publicação.

## Estado que já está pronto

- Fonte em inglês; destino português do Brasil. Escopo desta conferência:
  PDF31–38, notas1–9 do capítulo1 nas impressas479–480 e primeiro parágrafo de
  PDF39 para completar a continuação. Outros textos visíveis nos suplementos
  estão fora do escopo. Não é tradução integral da parte1.
- Onze imagens fonte examinadas por agentes internos; inventário com126
  elementos principais+11 segmentos suplementares:137 entradas,132 textuais
  e5 pais de figuras. Notas, legendas, rótulos e relações foram considerados.
- Fonte lida/selada antes dos candidatos. OCR histórico comparado depois:
  21 grupos localizados de divergências; não é CER exaustivo ou taxa de erro.
- Referência atual `tradutor/bilingual-reference-revision1.json` revisada
  internamente. Somente dois alvos mudaram: `pdf032-b04`, *by default* →
  “por padrão”; `pdf036-b05`, redação escolhida sobre afastamento das bandas.
  Os outros135 alvos e todos os vínculos fonte das137 entradas são iguais àV1.
- Reauditoria dos dois blocos selada antes de D/justificativas/PDF; depois
  conferida a nota editorial. `BIL-ADD-001` resolvido apenas no novo candidato.
- PDF de conferência40 páginas,132 alvos coincidentes com o JSON,11 imagens
  com RGB idêntico às fontes. Auditor viu quatro folhas de contato e13 páginas
  em resolução plena; não alegar inspeção plena de40 páginas em alta resolução.
- D numérico básico passou nos132 textos, com exclusão explícita dos5 pais
  visuais. Isso não prova semântica nem aprovação de inventário/diagramação.

## Decisão do usuário já recebida

Para `pdf036-b05`, relacionado ao histórico `AUD-SAMPLE02-001`, foi escolhida:

> o afastamento das bandas pode variar com base na volatilidade recente

Sem acrescentar “dos preços”, fórmula ou janela de cálculo. A nota editorial
preserva a expressão inglesa irregular e declara o escopo da decisão.
Evidência: `coordenador/ambiguity-user-decision.json` no diretório de trabalho.
A alternativa do Google enviada antes foi registrada separadamente.

A escolha resolve a **redação da nova preparação**. Não aprova o piloto inteiro,
não transforma o rascunho em gold e não altera o registro histórico.
Os dois ciclos de correção esgotados do piloto02 permanecem esgotados.

## Pendências prioritárias e critérios de fechamento

| Prioridade | Pendência real | Próxima ação | Evidência para fechar |
|---|---|---|---|
| P1 — técnica, pode avançar | `D-SIGN-001`: sinal U+2013 não coberto pelo regex numérico básico | Vincular proteção literal aos blocos/insumos congelados da produção e verificar o caminho real do host/gate. Avaliar se basta configurar `protected_tokens` existentes ou se é necessário corrigir código. Não substituir caracteres silenciosamente. | Candidato real aceito nos predicados aplicáveis; remoção/troca material do sinal bloqueada no fluxo real, com hashes e testes de regressão. Parecer e integração registrados. |
| P2 — preparação, pode avançar | Inventário visual ainda sem contrato OCR de produção homologado | Projetar inventário em regiões compatíveis; medir/conferir caixas, ordem, aninhamentos e relações contra os rasters originais. Manter transcrição, figura-pai e rótulos distinguíveis. | Contrato/observação OCR compatíveis, revisão identificada e validação pelos controles existentes; sem converter estimativa em gold automaticamente. |
| P3 — revisão competente/decisão faltante | Glossário novo e referência sem aprovação competente | Apresentar o pacote pronto para revisão do inventário/referência e das60 propostas técnicas+8 nomes/códigos. Preservar os9 pares já aprovados no seu escopo. | Evidência de revisão competente e aprovação real, identificada e vinculada aos hashes/escopo; regras críticas requerem revisão humana competente. |
| P4 — configuração | Versões específicas dos LLMs internos indisponíveis | Registrar honestamente `null` onde não há identificação; fixar componentes disponíveis, prompts, parâmetros e contexto. Para reivindicar reprodutibilidade integral, obter identificação verificável. | Plano/configuração atuais vinculados por hash; nenhuma versão/temperatura inferida. Declarar o limite se permanecer indisponível. |
| P5 — após P1–P4 e demais contratos | Piloto formal novo ainda inexistente | Criar **nova run** com contratos atuais, congelar plano/inventário/glossário/referências válidos e executar tradutor→auditor pelo launcher. | Artefatos finais textuais/visuais revisados, zero críticos/maiores abertos, menores com decisão registrada, até duas correções por lote e aprovação real do piloto. |
| P6 — posterior | Tradução completa e entrega/RAG | Avançar ao lote completo somente após piloto aceito. | Gates de lote/entrega; liberação ao corpus continua sendo decisão separada. |

### Detalhe crítico de P1 — não perder esta descoberta

Em `pdf032-b10`, trocar `–1` por `1` em uma cópia passou no D básico, pois o
regex não inclui U+2013. Os insumos do diagnóstico passaram a usar a capacidade
existente `protected_tokens` para literais em13 blocos. O positivo passou e a
mutação foi recusada. Auditor independente conferiu os132 textos, os13 bindings
e reproduziu a recusa de14 casos locais por bloco/literal.

**Essa mitigação existe apenas no diagnóstico local. O checker/launcher de
produção não foi alterado nesta rodada.** Contagens de tokens também não provam
que valor/sinal ficou associado à condição, figura ou unidade correta. Não
apresentar o PASS básico como cobertura integral dos sinais.

Consultar no diretório de trabalho:

- `coordenador/deterministic-dash-coverage.json`;
- `coordenador/deterministic-inputs-literal-protected.json`;
- `coordenador/chain-configuration-literal-protection-addendum.json`;
- `auditor/deterministic-dash-review.json` e a reprodução nele vinculada.

P2: as caixas atuais são estimadas, com54 pares sobrepostos, principalmente
pais/filhos, marcadores e rótulos. Ordinais1–11 de painéis no diagnóstico são
um adapter declarado; não substituir as páginas originais por esses ordinais
num contrato de produção. Texto projetado como `kind=text` no diagnóstico não
homologa tabelas, fórmulas, geometria ou relações visuais.

P3: a conferência terminológica3B teve exposição às justificativas aninhadas do
autor; isso está declarado e não atingiu o selo textual3A anterior. Contextos
LLM distintos não autenticam modelos distintos, competência humana ou gold.

## Arquivos e hashes para retomar

Base local dos caminhos abreviados a seguir:
`rag/traducao/work/book-block-validation-20261014/`.

| Artefato | Caminho | SHA-256 de referência |
|---|---|---|
| Referência atual | `tradutor/bilingual-reference-revision1.json` | `7b143369fc6e27e7fa5f837dc490e77bec470d6675384d4b9a82a6f7d3bb4e74` |
| PDF de conferência | `coordenador/block-review-revision1.pdf` | `8651ba14b725b4b5e7a8d68260a0c17de3382ca6b1df9c45efca4988d021c210` |
| HTML de conferência | `coordenador/block-review-revision1.html` | `2c1fbf3a84c211b085005688c1c3d16888e7f23c8a861103f1a2c640a31ed6fe` |
| Glossário para revisão | `coordenador/glossary-review.html` | Consultar o fechamento anterior |
| Prontidão/bloqueios | `coordenador/production-readiness.json` | Consultar o fechamento anterior |
| Configuração da cadeia | `coordenador/chain-configuration-frozen.json` | `1ea80413eefd4e4d95975ca7342058d09a133d6bba1de48f54cd6995be7f6b3f` |
| Fechamento anterior, na raiz | `docs/book-block-validation-20261015.json` | `7919daacab23962e324253637f1eab4571237c7b1ae6017ca0d2f79d8310e8b2` |

[Relatório detalhado](VALIDACAO-BLOCOS-LIVRO-2026-10-15.md) com links para abrir
PDF/HTML/glossário. [Recibo do handoff](handoff-next-session-20261015.json)
registra validação e atualização intencional dos índices de navegação.

## Agentes, motores e maturidade: limites a preservar

Três papéis permanentes: coordenador, tradutor e auditor adversarial híbrido.
Avaliação de maturidade no host não acrescenta papel ao launcher. Respeitar o
máximo de três agentes ativos da tradução, contando coordenação, sem subagentes
aninhados, e as instruções vigentes de delegação. Os contextos autor/auditor desta
rodada concluíram o trabalho; não presumir que estarão disponíveis em nova sessão.

A preparação usou LLMs internos em contextos separados, com identificação e
amostragem específicas indisponíveis (`null`), sem demonstração de sandbox Docker
para suas ferramentas. Não declarar que esses agentes rodaram pelo launcher.

Baseline opcional Marian: Helsinki-NLP/opus-mt-tc-big-en-pt, revisão
`9f2863d807ecf91a374bdbecb8d01e402e90622e`; CTranslate2 4.6.0, int8/CPU,
SentencePiece0.2.1, beam4, limite512, tag `>>pob<<`, no_repeat0. Não houve nova
inferência Marian nesta conferência. As seis saídas públicas anteriormente
pós-editadas por LLM não corrigiram o decoder. no_repeat3 foi rejeitado porque
omitiu identificadores legítimos nos controles.

Pendências de maturidade mais amplas, posteriores ao foco imediato:

- Avaliação da cadeia LLM efetiva com versões identificáveis e dados novos.
- MQM humano competente; os dois pacotes públicos960/170 documentos continuam
  com revisão humana pendente. Não confundir métricas com porcentagem de fidelidade.
- Holdout privado/não exposto e calibração de cobertura/erros do revisor.
- Comparação completa de configurações/motores/frameworks e fechamento deT6.
- O helper `scripts/translation_run_preflight.py` vale para regressão pública
  exposta, sem integração no launcher nem aplicação automática ao perfil do livro.

## Preservação, testes e cuidado com a troca de sessão

- Checkout contém muitas alterações anteriores e arquivos não rastreados;
  observados124 itens em `git status` antes deste handoff. Não descartar/resetar,
  limpar ou publicar por inferência. Nenhum commit/push foi feito neste handoff.
- `input/`, `runs/` e `work/` são ignorados pelo Git. **Um clone novo não recupera
  os PDFs, candidatos, modelos e evidências locais.** Retomar neste workspace;
  em outro ambiente, primeiro verificar disponibilidade/recuperação autorizada.
  Preservar o workspace não equivale a backup externo confirmado.
- Não reexecutar builders sobre saídas seladas. Helpers de preparação podem
  recusar diretórios/arquivos existentes; novas versões exigem destinos novos.
- Pilotos históricos01/02, fontes, V1, revisões e selos devem permanecer intactos.
  Os contratos atuais impedem avançar aquelas runs antigas; não migrar/resetar
  contadores ou usar nova decisão de redação para desbloqueá-las retroativamente.
- O fechamento anterior verificou149 vínculos históricos e2264 assets MQM.
  A validação deste handoff consta do recibo, com contagens efetivamente conferidas.
- `selfcheck` e `git diff --check` passaram na rodada do livro. A suíte geral574
  PASS/794,20s é histórica, da rodada de preflight; não foi repetida para a nova
  referência. Handoff documental não exige repetir toda a suíte. Ao alterar gates,
  executar testes proporcionais e integração real do caminho afetado.
- `PDF-PRES-001` é recomendação menor de navegação nas quebras EN/PT7→8 e27→28.
  Foi mantida como aviso apenas para este PDF de conferência; há HTML com pares
  completos. Melhorar IDs/continuações na diagramação de produção.
- Não editar o ledger anterior para acomodar novas versões do catálogo/roadmap.
  Seu hash e vínculos antigos ficam preservados. O recibo deste handoff registra
  a mudança intencional apenas desses dois índices e os hashes atuais.

Nenhuma aprovação de piloto/corpus, transmissão externa do livro, mudança de
política ou ampliação da sandbox decorre deste handoff.
