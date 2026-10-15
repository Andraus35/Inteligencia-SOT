# Spec — congelamento das entradas dos diagnósticos públicos

ID RUN-PREFLIGHT-001, versão 1.0.0, 2026-10-14. Correção operacional autorizada
pelo avanço do benchmark e auditoria permanente. IG-01..IG-10 permanecem 1.0.0.

Missão: impedir recibos de entrada válidos com atribuições divergentes do painel
fonte, contexto parcial, contagens fornecidas manualmente ou vínculos obsoletos.
Escopo: ferramenta stdlib do host para regressão pública exposta e stress
sintético; não é o launcher nem um novo gate de aprovação da tradução.

Capacidade/efeito: criar exclusivamente um manifesto novo ou recibo novo de
integridade de entradas, em diretório já existente. Pré-condições: SHA confiáveis
do programa, plano e, em verify, manifesto; arquivos comuns dentro da raiz
declarada, nenhum link/symlink/FIFO, esquemas fechados e limites de recursos.
Falha: exit 2, sem recibo de sucesso nem sobrescrita de saída preexistente.
Executor: host confiável, Python isolado; não importa código candidato, chama
modelo, autentica cronologia/identidade ou executa o texto dos prompts.

| BASpec | QUANDO / ENTÃO / PORQUE | Referência | Verificado por |
|---|---|---|---|
| PREF-01 | SHA/schema/locale/ID diverge: recusar recibo, para vincular os bytes efetivos | IG-04/06 | JSON duplicado, NaN, tipos trocados, stale hash |
| PREF-02 | Autor recebe subconjunto: comparar seleção ordenada dos objetos e registrar SHA próprio do filho | IG-04/07 | Ordem/omissão/extra/texto trocado recusados; indentação alternativa válida |
| PREF-03 | Contexto difere do documento fonte completo: recusar, para preservar condições e vizinhança | IG-04/05 | Documento trocado, contexto parcial, referência escondida |
| PREF-04 | Controles alegam IDs públicos: recusar; derivar selecionados e preservados da base | IG-02/04 | Bool como ID, duplicatas e contagem manual recusados |
| PREF-05 | Versão não conhecida: manter null e all_model_versions_declared=false | IG-02/04 | null permitido; alias unknown/latest e autoautenticação recusados |
| PREF-06 | Freeze encontra uma saída futura já existente: recusar; apenas ausência nos locais declarados é demonstrada | IG-02/08 | Arquivo/symlink existente e ancestral inválido recusados |
| PREF-07 | Verify observa plano/arquivos diferentes: recusar; hashes externos não são herdados de outro run | IG-04/08 | Replay, drift, recibo rehashado incorreto e mudança de run ID |
| PREF-08 | Tipos JSON diferem: recusar mesmo que Python considere valores iguais | IG-04/05 | true/1/1.0 no contexto e manifesto |
| PREF-09 | Caminho escapa, arquivo é especial, orçamento excede ou saída existe: bloquear o efeito | IG-03/06 | openat/no-follow, hardlink/FIFO, orçamento, sobrescrita |
| PREF-10 | Entradas conferem: afirmar apenas INPUT_BINDINGS_VERIFIED, sem examinar/aprovar os alvos | IG-02/09 | Verify com alvo não revisado mantém flags de prova/aprovação false |

Plan técnico: `scripts/translation_run_preflight.py`, independente de imports dos
motores, leitura por descritores e SHA do mesmo conteúdo lido; comparação JSON
canônica distingue tipos sem exigir indentação igual. O plano vincula pai/filhos,
IDs, contexto, dois prompts e metadados por papel. Contagens são derivadas da
base fonte e baseline, nunca aceitas de um campo livre. `freeze` exige ausência
das saídas declaradas; `verify` recompõe todo o manifesto com SHA esperado externo.
`make translation-preflight-check` e suíte geral descobrem os testes dedicados.

Tasks: implementar → stress adversarial → revisão independente → preparar nova
regressão exposta com fontes públicas já existentes → validar suíte → registrar
hashes/limites. Resultado e evidências em
[relatório](../../../docs/PREFLIGHT-TRADUCAO-2026-10-14.md).

Limites: SHA fornecido pelo operador é uma âncora externa, não autenticação.
Ausência de arquivos em locais declarados não prova que o caso jamais foi visto,
que não há alvos em outro lugar, ou que a execução antecedeu a geração. Texto de
prompt/parametrização pode conter informação semanticamente indevida; schema/hash
não demonstram cegamento. Versão declarada não comprova identidade nem pesos.
Não há holdout por string, estimativa de maturidade, visual/PDF ou MQM humano.
O launcher e gates de produção permanecem separados e inalterados; integrar este
helper ao procedimento do benchmark não declara enforcement nos jobs de produção.
