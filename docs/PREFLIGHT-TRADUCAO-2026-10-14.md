# Pré-registro determinístico das entradas — 2026-10-14

**Implementado e testado um preflight para novas regressões públicas e stress.**
Ele congela cada arquivo efetivamente atribuído, verifica sua projeção do pai,
confronta o contexto com o documento fonte completo e calcula as contagens.
As duas falhas de planejamento da rodada anterior passam a ter verificação
automática no procedimento da skill, sem reescrever o plano histórico.

O helper não torna conhecida a versão do LLM interno: continua null, com
`all_model_versions_declared=false`. Também não autentica cronologia, modelo,
revisão humana ou fidelidade. **Maturidade continua NOT_QUALIFIED.**

## Implementação e integração

- [Helper stdlib](../scripts/translation_run_preflight.py), sem imports dos motores,
  plugins, chamadas LLM, rede ou novas dependências.
- [Spec comportamental, Plan e Tasks](../rag/traducao/specs/RUN-PREFLIGHT.spec.md).
- [Skill permanente](../.agents/skills/translation-maturity/SKILL.md): executar
  freeze antes de disparar os agentes pelo procedimento do host e verify antes
  de reutilizar as entradas. O resultado é pré-condição desse procedimento;
  o launcher e os gates de produção não foram alterados.
- [Testes adversariais](../tests/test_translation_run_preflight.py), descobertos
  na suíte geral e por `make translation-preflight-check`.

`freeze` exige SHA confiáveis do programa/plano, esquemas fechados e arquivos
UTF-8 comuns dentro da raiz declarada. Vincula fonte/contexto completo,
subconjuntos, IDs, prompts e metadados por papel. Exige que as saídas futuras
declaradas ainda não existam e cria um manifesto exclusivo. `verify` exige
também o SHA confiável desse manifesto, recompõe os vínculos e cria outro recibo
exclusivo. Não permite sobrescrita, replay de outro plano/run ou caminhos
escapando da raiz, symlink, hardlink, FIFO e orçamento excedido.

SHA de arquivo filho é o dos bytes realmente entregues. Objetos do filho devem
ser a seleção ordenada exata do pai; indentação JSON pode diferir legitimamente.
Contexto público deve ser o documento completo do painel fonte vinculado,
incluindo vizinhos. Não basta ter IDs corretos em um contexto parcial ou trocado.
Campos extras de target/referência nos objetos fonte são recusados.

## Stress e correções

**91 testes dedicados passaram**, incluindo casos positivos, rejeições e limites.
O revisor independente repetiu os 91 e adicionou **32 cenários** com resultados
esperados. Estes são testes de integridade, sem gold linguístico ou evidência
adicional de maturidade do tradutor.

[Parecer independente](../rag/traducao/work/preflight-hardening-20261014/auditor/technical-review.md)
e [recibo com hashes](../rag/traducao/work/preflight-hardening-20261014/auditor/review-ledger.json).

Na revisão foi identificada uma comparação Python inadequada: dentro de
estruturas, `True == 1 == 1.0`. Ela poderia tratar contextos ou manifestos de
tipos diferentes como projeções exatas. A versão final compara serialização
canônica, distinguindo os tipos; replays independentes confirmaram a recusa.
Não se alega execução da aceitação vulnerável antes da correção: o achado foi
por inspeção e os replays executados ocorreram depois.

Uma expectativa nova de teste também estava errada: substituir a contagem
inteira 1 pela mesma contagem 1 não é adulteração. O teste foi corrigido para
trocar por true; o histórico intermediário 90 PASS/1 FAIL foi preservado pelo
revisor. Lint e tipos apontaram dois ajustes locais de código durante o
desenvolvimento, corrigidos antes da suíte final.

## Preparação executada nos arquivos reais

Foi criada **nova preparação de regressão exposta**, com cópias conferidas dos
arquivos públicos existentes. Ela não altera a rodada anterior nem a transforma
retroativamente em pré-registro.

[Plano novo](../rag/traducao/work/preflight-hardening-20261014/regression-preparation/coordenador/plan.json),
[manifesto freeze](../rag/traducao/work/preflight-hardening-20261014/regression-preparation/coordenador/input-freeze.json),
[verify](../rag/traducao/work/preflight-hardening-20261014/regression-preparation/coordenador/verified.json)
e [comandos/exit codes](../rag/traducao/work/preflight-hardening-20261014/coordenador/real-preparation-receipts.json).

| Campo derivado | Resultado |
|---|---:|
| Blocos no pacote de revisão | 8 |
| Trechos públicos selecionados para futura tradução | 6 |
| Controles externos carregados sem retradução | 2 |
| Linhas da base pública | 960 |
| Alvos públicos que deverão permanecer idênticos | 954 |
| Versões dos dois LLMs declaradas | false |
| Novos alvos/revisões gerados nesta preparação | 0 |

Snapshot confiável externo:
`/workspace/translation-preflight-evaluator/8040b3264b74/translation_run_preflight.py`.
SHA `8040b3264b745118e3106f0d9a004d9e98f4708cf2d33246c611692c12af7945`.
Freeze SHA `23e825ae66cb0bb2109921d3b213fd9912ba8df5c89c56264a13a3a545c9fdd5`.
Ambos comandos executaram Python -I -B, exit 0. Não houve instalação de modelos
nem nova inferência de tradução. A revisão técnica usou um agente LLM interno;
não houve nova pontuação WMT ou revisão MQM humana.

## Validação final e preservação

`make check` concluiu com **574 testes aprovados em 794.20 s**, sem falhas
ou pulados, incluindo Docker real. Governança, lint, tipos e formato passaram;
o gate estrutural oficial L4 passou. O resultado não certifica conteúdo.
[Ledger desta entrega](preflight-hardening-20261014.json),
[log completo](../rag/traducao/work/preflight-hardening-20261014/coordenador/full-check.log)
e hashes finais registram o fechamento. Os 91 testes novos já estão incluídos
nos 574; a repetição pelo auditor não aumenta casos distintos de calibração.

As fontes/PDFs, traduções históricas, plano anterior e seus esclarecimentos,
parecer P, candidatos WMT e seus pacotes MQM devem permanecer com os hashes
registrados anteriormente. O avaliador de maturidade, scorer público, motores,
launcher, políticas e gates de produção não foram modificados.

## Limites demonstrados e próximo gap

O revisor confirmou dois controles de limite: alvo em um caminho não declarado
fica invisível ao freeze; verify aceita um alvo deliberadamente errado quando
as entradas continuam íntegras. Os recibos mantêm as flags de autoridade false.
Esses comportamentos não são aprovação de saída: a qualidade continua sob D/P,
gate de artefato e revisão competente. A ferramenta não afirma que viu arquivos
fora do plano ou que verificou texto que nunca examinou.

Hashes e ausência local não provam pré-registro externo, cegamento ou que os
casos nunca foram vistos. Prompts e parâmetros são dados congelados, não prova
de ausência de vazamento semântico. Identidade/revisão declarada não autentica
pesos nem reproduz inferência; temperatura zero tampouco garante equivalência.

Próximo avanço da qualificação: disponibilizar um motor LLM local com identidade,
revisão, pesos/prompt e configuração verificáveis; avaliar a cadeia completa em
dados novos com contexto, juiz calibrado, holdout de domínio e MQM humano
competente. A versão interna indisponível continua sendo um gap real. T3 do
livro, OCR/referência e AUD-SAMPLE02-001 permanecem pendentes. Nada nesta rodada
homologa o livro, produção, corpus ou 98% de maturidade.
