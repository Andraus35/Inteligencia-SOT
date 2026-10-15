# Meta mensurável de98% e ciclos de estresse

Estado: protocolo congelado antes da matriz nova; dois ciclos e avaliação
independente concluídos, com meta empírica atingida e limites preservados.
A meta do usuário é operacionalizada como conformidade observada dos controles
implementados do PDF e das provas. **Não existe escala validada que transforme
estresse sintético em98% de maturidade global ou fidelidade de prosa.**

[Protocolo imutável](STRESS-META-98-PROTOCOLO.json) e seu
[digest](STRESS-META-98-PROTOCOLO.sha256) fixam denominadores mínimos, regra de
parada e escopo antes dos resultados. Não alteraremos pesos/rótulos/gravidades
para cumprir meta. Score é o mínimo de quatro taxas: aceite válido, rejeição de
defeito, integridade e repetibilidade. Zero aceite indevido de defeito é requisito
adicional; falhas por família permanecem visíveis. Casos sem prova semântica são
recusas de falta de prova, não erros de tradução detectados.

## Desenvolvimento e correção

Matriz final:20grupos documentais,320casos únicos e duas execuções por caso.
100válidos,160defeitos de contrato/entrega e60falhas/faltas de prova.
Dez contextos: limites/código, compra/venda, taxas, tabela, exceção entre páginas,
nominal/real, referentes, fuso horário, intervalo e instrução citada como dado.
Cada grupo varia seu conteúdo e valores; famílias não são independentes
estatisticamente. Os32casos anteriores não foram simplesmente repetidos.

Válidos: referência, metadados, reflow aprovado, compressão lossless de streams e
reordenação de objetos com xref reconstruído. Defeitos: nota pintada/ocultada,
texto invisível/branco, alteração visual mínima, número/negação e mistura de
perfis. Integridade: contrato adulterado, cobertura faltante e requisito semântico
sem prova. Mistura de estilos pode preservar significado: neste contrato é
violação de perfil autorizado, não alegação de erro linguístico.

Um builder preliminar foi preservado antes de qualquer pontuação; na preparação
corrigimos serializações para reconstruir xref e evitar controles duplicados.
Somente `stress-98-development-final` compõe a matriz avaliada; isso não remove
falhas de um gate já pontuado. A definição/rótulo dos casos finais fica igual
entre baseline e correção; conversion para v1 retém adulteração/cobertura e
obrigações semânticas, não usa contrato limpo para um caso corrompido.

Ciclo00 testa v1 contra a capacidade solicitada de variantes previamente
permitidas; a recusa do reflow é limite conhecido do perfil antigo, não bypass.
Ciclo01 testa v2, preservando compatibilidade v1 e referências anteriores.
Relatórios históricos não são substituídos.

## Mudanças no mecanismo

Contrato `artifact-identity-profiles-v2`: até oito perfis congelados por quem
mantém a referência confiável; cada perfil tem expectativas de texto/raster de
todas as páginas. Interseção global exige o mesmo perfil em todos os checks e
páginas. Nenhuma união livre de alternativas ou tolerância/máscara de pixels.
Perfis válidos pré-autorizados podem passar; o tradutor não aprova novos layouts
alterando seu próprio contrato. Relatório localiza matching_profiles por
obrigação e compatible_profiles para o documento inteiro.

`verify_saved_report` calcula novamente o gate a partir dos artefatos atuais.
Relatório antigo/forjado não libera outro candidato. Comparação preserva tipos
JSON: Python considera False==0 e1==1.0, mas essas substituições são recusadas
pela representação canônica. Limite de bytes impede parse ilimitado do relatório.
Verificação do relatório não autentica pessoa nem concede aprovação semântica.

Hash da fonte e âncoras são verificados com extração textual; raster da fonte não
é usado por esse predicado e deixou de ser recalculado. Todo raster do alvo é
recalculado em cada execução, sem cache de parecer/render entre repetições.
Isso evita trabalho redundante mantendo as provas exigidas. Ambiente/bibliotecas
continuam com os limites de pinagem documentados no gate anterior.

## Avaliação independente e parada

Depois dos ajustes de desenvolvimento, congelar hash do gate e dependências de
avaliação. Auditor/revisor existente deve escrever conjunto novo depois do
freeze, com pelo menos20grupos/200casos, sem consultar reserved antigo. O autor
não examina gerador/rótulos antes da execução. Independência é de autoria e
procedimento no host compartilhado; não barreira técnica nem gold humano.

Se a rodada falhar, preservar resultado e considerá-la consumida; corrigir no
desenvolvimento e gerar nova avaliação. Não chamar nova repetição sobre a mesma
matriz exposta de teste cego. Não ajustar gate durante avaliação: hash do código
deve permanecer estável e todos os relatórios devem vincular essa versão.

Publicar taxas/contagens/famílias/grupos e Wilson95% como aproximação iid
**descritiva**. Dependência entre exemplos sintéticos e seleção das famílias
impede inferir98% de confiabilidade populacional. Repetições contam execução,
não exemplos independentes. Meta atingida significa apenas critérios do
protocolo cumpridos no conjunto definido.

Produção, autorização semântica competente, integração ao harness e aprovação do
livro permanecem fora deste percentual. Políticas/runs/gates e reserved antigos
são preservados. Limite de duas correções por lote real não governa manutenção
do software no host; nenhum lote de tradução é reaberto por esta matriz.

## Resultado do ciclo00 e congelamento candidato

[Baseline executado](translation-verification-stress-98-cycle-00.json):
320casos/640execuções, aceite válido80/100, rejeição de defeitos160/160,
integridade60/60, repetibilidade320/320 ezeroaceitesindevidos. Score mínimo80%;
meta não atingida.20reflows autorizados no contrato solicitado foram bloqueados
pelo perfilv1. Esse limite conhecido foi registrado e não apagado do denominador.

[Freeze do candidato](translation-verification-stress-98-freeze.json) realizado
após aplicar correções e testes específicos, com desenvolvimento ciclo01 ainda
em execução. Avaliação independente começou a ser criada somente depois desse
freeze. Esta ordem é explícita: não aguardamos seu resultado para definir a
implementação nem usamos holdout para ajustá-la. Se desenvolvimento/avaliação
falhar, resultado permanece e um novo candidato exige outra avaliação.

Correção operacional: alternativas congeladas e coerentes, revalidação de
relatório e tipos JSON preservados. Até o freeze passaram60testes relacionados
mais3checks específicos adicionais; suíte final será registrada quando concluir.
O código/hash congelado está em todos os relatórios atuais de cada checker;
a versão anterior do baseline é preservada por seu hash próprio.

## Resultado final do loop e da avaliação

| Rodada | Casos únicos na rodada | Execuções | Válidos aceitos | Defeitos bloqueados | Integridade bloqueada | Score mínimo |
|---|---:|---:|---:|---:|---:|---:|
| [Ciclo00, v1](translation-verification-stress-98-cycle-00.json) |320|640|80/100|160/160|60/60|80%|
| [Ciclo01, v2](translation-verification-stress-98-cycle-01.json) |320|640|100/100|160/160|60/60|100%|
| [Avaliação independente](translation-verification-stress-98-independent-v1.json) |320|640|100/100|160/160|60/60|100%|

[Resumo de encerramento](translation-verification-stress-98-loop-completion.json).
Meta empírica≥98% atingida no ciclo corrigido e confirmada por outro autor.
Zeroaceitesindevidos e repetibilidade integral nas trêsrodadas; baseline
preservado com20bloqueiosválidos. Total1920execuções; **640casos de corpus
únicos em40grupos**, não960exemplos independentes: ciclo00/01 reutilizam os
mesmos320casos. Parada após atingir todos os critérios, sem mudar rótulos ou
reduzir exigências. Score não é percentual de maturidade global/produção.

Avaliação independente autorada apósfreeze; contexto/casos novos em Unicode,
A/Α, vínculos de custo/crédito, reserva, negação, avisos, pintura, compressão e
perfil híbrido. Gerador/gold não foram vistos pelo coordenador antes do
resultado. Auditor autor conhece seus rótulos; não é gold humano nem auditoria
bilíngue cega do livro. Fontes do development e avaliação foram separadas;
reserved antigo permanece fechado. Nada foi reavaliado/adaptado na avaliação
para alcançar o percentual.

[Verificação externa do ledger](translation-verification-stress-98-artifact-ledger.json):
960artefatos/640relatórios da avaliação tiveram hashes/integridade conferidos;
manifesto, fonte do avaliador na execução e freeze coincidem. O snapshot
`evaluator-at-run.py` conserva exatamente a implementação que avaliou os casos;
o arquivo de manutenção foi formatado depois, sem alterar corpus/resultado.

Limites da avaliação: controle metadata acrescenta comentário deslocando xref,
e Poppler repara offsets. Seu PASS comprova identidade estática após interpretação
Poppler, não sintaxePDF estrita ou segurança.20casos de obrigação removida
foram recusados por digest não confiável; não usar essa rodada para afirmar que
esses20exercitaram o checker estrutural. A cobertura estrutural com digest
confiável é exercitada no development e nos testes de regressão.

| Componente na avaliação | Observado | Limite inferior Wilson95% iid descritivo |
|---|---:|---:|
| Aceite válido |100/100|96,30%|
| Rejeição de defeitos |160/160|97,66%|
| Integridade |60/60|93,98%|
| Repetibilidade |320/320|98,81%|

Esses intervalos não demonstram98% de confiabilidade populacional. Casos
correlacionados e seleção deliberada de famílias limitam ainda mais tal
interpretação. Relatórios deixam `population_reliability_proven=false` e
`production_maturity_percent=null`; não promover esse índice à maturidade do
sistema de tradução. Fonte ambígua do piloto02 e requisitos semânticos continuam
bloqueados. A elevação demonstrada é dos controles mensuráveis no domínio
experimental, com versões/evidências para revisão e futura integração.

Verificação final: `make check` passou com159testes, Docker, lint/tipos/formato,
governança eL4 98/105. A pontuação93% do scanner de infraestrutura é outra
medida e não foi manipulada para98%.
