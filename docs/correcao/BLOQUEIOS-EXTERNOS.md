# Pendências externas reais — 16/10/2026

| Item | Evidência atual | Ação para liberar | O que não resolve |
|---|---|---|---|
| AG-07 | Usuário confirmou pacotes prontos em outro workspace; ZIP `t3-review-ready-20261016-v2.zip` ~8,5MB; ausentes aqui | Transferir ZIP/snapshot por canal privado, conferir hashes conhecidos e verificador OCR; registrar hashes ainda desconhecidos a partir da origem | Recriar OCR ou publicar o livro no Git |
| REV-FONTE / AG-03 | Sem revisor humano designado; referência/gold/piloto não aprovados | Designar revisão competente e decidir por artefato/escopo/hash; depois preparar backend e nova run | Mais testes sintéticos, Score, parecer de agente ou JSON accepted=true |
| AUDITOR-ESP | Especialização de auditor bilíngue técnico independente informada como pendente/pausada | Restaurar materiais e retomar spec/configuração/revisão por evidência | Atribuir competência ou aprovação humana automaticamente |
| AG-08 | API observada protected=false; detalhes403; somente Andraus35 admin observado | Administrador conferir Rulesets/Branches de main, definir checks obrigatórios (`quality` conforme nome efetivo), revisão e bypass conforme decisão; testar e registrar consulta | Pre-commit, script local ou CODEOWNERS sem regra administrativa |

Repositório privado `Andraus35/Inteligencia-SOT-dados` foi apenas proposto, com
criação recusada e consulta404; não há upload confirmado. Caminhos idênticos em
sessões distintas não compartilham necessariamente o mesmo filesystem. O mapa
canônico técnico é `../progresso/transferencia.json`. Não pedir idioma novamente:
Evidence-Based Technical Analysis, en→pt-BR já confirmado.

A consulta administrativa não autoriza mudar regras/visibilidade por inferência.
Registros de revisor são declarações; autenticação de identidade humana permanece
fora dos JSONs e hashes locais. Estes itens ficam bloqueados na fila até evidência
real ou decisão explícita aplicável, sem impedir trabalho independente autorizado.
