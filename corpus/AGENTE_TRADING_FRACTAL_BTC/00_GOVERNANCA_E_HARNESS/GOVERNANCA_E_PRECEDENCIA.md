# Governança do corpus — AGENTE_TRADING_FRACTAL_BTC

**Versão:** 1.0  
**Estado:** diretriz de publicação deste corpus, subordinada às decisões mais recentes do usuário.

## Autoridade

O projeto AGENTE_TRADING_FRACTAL_BTC define seus próprios objetivos, requisitos, sequência de pesquisa e critérios de aceitação. O Harness Inteligencia-SOT fornece infraestrutura reutilizável; não redefine o projeto nem veta suas prioridades. Quando necessário, a infraestrutura pode ser adaptada com mudanças delimitadas, sem duplicar funções existentes.

O usuário é a autoridade para decisões de escopo e homologações. Aprovação documental não equivale a validação empírica, edge, autorização de execução ou autorização de implementação.

## Limites de repositório

- Escrita autorizada neste corpus do repositório público `Andraus35/Inteligencia-SOT`, sob `corpus/AGENTE_TRADING_FRACTAL_BTC/`.
- Os repositórios `Andraus35/Sistema-Operacional-de-Trading--SOT` e `Andraus35/bot-finance-trade` permanecem somente leitura.
- A migração não altera arquivos globais ou outros projetos do repositório Inteligencia-SOT.
- A Biblioteca CloudGPT é mantida como origem intacta durante a migração; não será apagada nem atualizada como efeito da transferência.

## Política de publicação

O destino é público. Publicar apenas material técnico revisado e apropriado à divulgação. Excluir registros de sessão, dados pessoais, alinhamentos privados, credenciais, informações privadas de outros repositórios, snapshots não inspecionados e documentos obsoletos de governança. Quando um documento técnico estiver em revisão, publicar seu estado real e não apresentá-lo como homologado.

Todo arquivo deve preservar seu conteúdo de origem, a menos que a transformação esteja registrada. Quarentena não significa aprovação: materiais nela mantidos são não canônicos e não podem ser usados como dependência.

## Integridade e mudança

Cada gravação ocorre em branch delimitada e dentro do prefixo do corpus. Antes da escrita: confirmar caminho e ausência ou SHA atual. Depois: registrar commit SHA e blob SHA, reler o arquivo completo e comparar o texto retornado. Não repetir uma gravação de resultado ambíguo antes de reconciliar o estado remoto.

A branch de migração deve permanecer separada de `main` até revisão. Merge não é automático e exige homologação específica. O corpus foi promovido à `main` com essa autorização em 2026-12-25 (DEC-AT-005); novas alterações seguem em branch delimitada e só entram com autorização. Um commit não prova por si só a integridade: readback e comparação são obrigatórios.

## Regras metodológicas permanentes

1. Wyckoff, SMC, ICT e PO3/AMD são trilhas centrais distintas; Elliott é complementar.
2. Não colapsar conceitos diferentes em sinônimos; classificar equivalência, semelhança, complementaridade, confluência contextual, divergência e hipótese não validada.
3. Separar observação, definição atribuída à fonte, inferência, operacionalização, hipótese e resultado testado.
4. Evitar look-ahead, repaint, double-counting e seleção retrospectiva de parâmetros.
5. Ausência de entrada e estado indeterminado são resultados válidos.
6. Não inferir intenção institucional sem evidência independente.
7. Não alegar edge sem teste empírico com dados, custos e desenho de validação adequados.
8. Não criar agentes, motores, scores, filas, checkpoints ou autoridades paralelas para responsabilidades já existentes.

## Universo de instrumentos

Somente futuros listados: CME BTC/MBT, CME NQ/MNQ, COMEX GC/MGC, CME ES/MES, ICE Brent B e COMEX SI/SIL. Spot, ações/ETFs à vista, CFDs e OTC estão fora do universo operacional. Perpétuos de cripto são subclasse separada, com venue e regras próprias, sem equivalência automática a futuros datados.

## RAG e Harness

A presença de documentação no corpus não significa que exista indexação vetorial ou RAG implantado. A implementação futura deve reutilizar o Harness e a governança já disponíveis quando adequados, definir proveniência e versionamento e evitar um mecanismo paralelo de recuperação/progresso. Nenhum modelo, banco vetorial ou threshold fica aprovado por este documento.
