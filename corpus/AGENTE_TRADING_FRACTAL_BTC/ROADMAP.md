# ROADMAP MESTRE — AGENTE_TRADING_FRACTAL_BTC

**Versão:** 4.1 — baseline de migração e continuidade  
**Data:** 2026-12-25  
**Estado:** PH-01 APPROVED_BY_USER; PH-02/Wyckoff APPROVED_BY_USER; PH-03 SMC com subfases entregues (achados abertos no DOC-SMC-08); DOC-SMC-00 v1.1 APPROVED_BY_USER; PH-03.2 (DOC-SMC-01 v2.0) APPROVED_BY_USER; PH-03.3 (DOC-SMC-02) APPROVED_BY_USER; PH-03.4 (DOC-SMC-03) APPROVED_BY_USER; PH-03.5 (DOC-SMC-04) APPROVED_BY_USER; PH-03.6 (DOC-SMC-05) APPROVED_BY_USER; PH-03.7 (DOC-SMC-06) APPROVED_BY_USER; PH-03.8 (DOC-SMC-07) APPROVED_BY_LOOP; PH-03.9 (DOC-SMC-08) APPROVED_BY_LOOP.  
**Destino documental:** `corpus/AGENTE_TRADING_FRACTAL_BTC/` em `Andraus35/Inteligencia-SOT`.  
**Natureza:** roadmap do projeto de pesquisa; não modifica nem substitui o roadmap do SOT.

## 1. Autoridade e precedência

1. As decisões e instruções expressas mais recentes do usuário definem escopo, prioridades, homologações e limites.
2. **AGENTE_TRADING_FRACTAL_BTC é o projeto principal** desta pesquisa. Suas exigências, sequência metodológica, critérios de qualidade e entregáveis prevalecem sobre a conveniência ou o desenho atual do Harness Inteligencia-SOT.
3. O Harness do repositório Inteligencia-SOT é infraestrutura subordinada: reaproveitar e adaptar seus controles quando aumentarem qualidade, integridade, governança e continuidade; não deixar que imponha prioridades ou distorça o método de pesquisa.
4. Este Roadmap governa fases, dependências, entregáveis e gates. O catálogo e o manifesto deste corpus registram caminhos, proveniência e estados. O status da fonte preserva a distinção entre produção, revisão, aprovação e validação empírica.
5. A Biblioteca CloudGPT é a origem documental desta migração. A migração foi feita por branch pública de staging e promovida à `main` em 2026-12-25, com autorização do usuário ([DEC-AT-005](05_DECISOES_E_HISTORICO/DEC_AT_005_PROMOCAO_PARA_MAIN.md)).

## 2. Fronteiras de repositórios e publicação

- Este corpus pode ser escrito em `Andraus35/Inteligencia-SOT`, exclusivamente sob `corpus/AGENTE_TRADING_FRACTAL_BTC/`, conforme o escopo autorizado pelo usuário.
- `Andraus35/Sistema-Operacional-de-Trading--SOT` e `Andraus35/bot-finance-trade` permanecem referências de **somente leitura**. Não criar ou alterar branches, arquivos, commits, PRs, issues, workflows ou qualquer estado nesses dois repositórios.
- Não alterar nesta migração arquivos globais, scripts, workflows, contratos, agentes ou documentos de outros projetos em Inteligencia-SOT. Qualquer adaptação posterior do Harness exige escopo delimitado e evidência de que não cria autoridade ou motor paralelo.
- O repositório de destino é público. Só entram materiais técnicos revisados e apropriados à publicação. Registros pessoais, histórico privado de sessão, alinhamentos internos, credenciais, snapshots sem inspeção e documentos que revelem detalhes privados ficam fora.
- A Biblioteca original não será apagada ou alterada como consequência da cópia. O manifesto registra origem, caminho, versão disponível, hash de origem, destino e verificação.

## 3. Escopo metodológico

As quatro escolas centrais são **Wyckoff, SMC, ICT e Power of Three (PO3/AMD)**. Elliott é referência complementar de estrutura/fractal, não uma quinta trilha equivalente. Order Flow, Volume Profile, microestrutura e dados de derivativos são camadas de evidência/validação, não novas escolas ou autoridades.

A pesquisa deve preservar diferenças conceituais e classificar as relações entre conceitos como:
- equivalência conceitual estrita;
- semelhança parcial;
- complementaridade;
- confluência contextual;
- divergência/contradição;
- hipótese não validada ou indeterminação.

Não inferir intenção institucional a partir de candles; não equiparar automaticamente Spring, UTAD, sweep, inducement, MSS, CHoCH, BOS ou PO3; não contar a mesma observação várias vezes como confirmação independente; não afirmar edge sem validação empírica adequada.

## 4. Universo de instrumentos

O universo operacional é restrito a futuros identificados:
- CME BTC/MBT;
- CME NQ/MNQ;
- COMEX GC/MGC;
- CME ES/MES;
- ICE Brent B;
- COMEX SI/SIL.

Spot, ações/ETFs à vista, índices à vista, CFDs e OTC não são instrumentos operacionais. Perpétuos/swap de cripto, quando pesquisados, constituem subclasse separada, identificada por venue e regras próprias; nunca devem ser agregados automaticamente a futuros datados.

## 5. Jornada metodológica

`PH-00` Governança e gramática de pesquisa  
→ `PH-01` Protocolo e templates comuns  
→ `PH-02` Wyckoff  
→ `PH-03` SMC  
→ pesquisa prévia de Wyckoff, ICT e PO3
→ `PH-04` ICT  
→ `PH-05` Power of Three  
→ `PH-06` Confluência interescolas MACRO  
→ `PH-07` Confluência interescolas MICRO e taxonomia de eventos  
→ `PH-08` Confluência Fractal entre escalas, escolas e eventos  
→ `PH-09` Hipóteses/modelos de continuação  
→ `PH-10` Hipóteses/modelos de reversão  
→ `PH-11` Validação empírica, limitações e auditoria de completude  
→ `G1` conclusão e homologação explícita do estudo independente.

Somente após G1 e autorização explícita do usuário: comparação com o SOT, análise das fronteiras do Bot Finance Trade e recomendações delimitadas para Claude Code. Pesquisa independente não depende de adaptar antecipadamente qualquer escola à arquitetura do SOT.

## 6. Estado atual e próxima ação

- **PH-01:** APPROVED_BY_USER. Os quatro documentos comuns v3.0 foram homologados.
- **PH-02/Wyckoff:** APPROVED_BY_USER como pacote. A homologação é documental/metodológica; não constitui backtest, edge ou autorização de execução.
- **PH-03/SMC:** subfases 03.1 a 03.9 entregues; A1 a A3 do DOC-SMC-08 abertos para o usuário.
- **DOC-SMC-00 v1.1:** APPROVED_BY_USER ([DEC-AT-004](05_DECISOES_E_HISTORICO/DEC_AT_004_HOMOLOGACAO_SMC_00.md)).
- **Regras comuns vigentes desde 2026-12-25:** protocolo comum v3.1 (substitui a v3.0) e, desde 2026-12-26, DOC-COMMON-05 v1.1 (validação comum, [DEC-AT-013](05_DECISOES_E_HISTORICO/DEC_AT_013_VALIDACAO_DIRETRIZ_ESCOLAS.md)).
- **Decisões registradas:** [DEC-AT-001](05_DECISOES_E_HISTORICO/DEC_AT_001_HOMOLOGACAO_WYCKOFF.md) (Wyckoff) e [DEC-AT-002](05_DECISOES_E_HISTORICO/DEC_AT_002_MATRIZ_TEMPORAL_E_DIRECAO.md) (matriz temporal e direção do modelo) e [DEC-AT-003](05_DECISOES_E_HISTORICO/DEC_AT_003_HOMOLOGACAO_REGRAS_COMUNS.md) (regras comuns).
- **PH-03.2 / DOC-SMC-01 v2.0:** APPROVED_BY_USER ([DEC-AT-006](05_DECISOES_E_HISTORICO/DEC_AT_006_HOMOLOGACAO_PH032.md)).
- **PH-03.3 / DOC-SMC-02 v1.0:** APPROVED_BY_USER ([DEC-AT-007](05_DECISOES_E_HISTORICO/DEC_AT_007_HOMOLOGACAO_PH033.md)).
- **PH-03.4 / DOC-SMC-03 v1.0:** APPROVED_BY_USER ([DEC-AT-008](05_DECISOES_E_HISTORICO/DEC_AT_008_PH034_E_SEQUENCIA.md)).
- **PH-03.5 / DOC-SMC-04 v1.0:** APPROVED_BY_USER ([DEC-AT-010](05_DECISOES_E_HISTORICO/DEC_AT_010_PH035_E_VALIDACAO.md)).
- **PH-03.6 / DOC-SMC-05 v1.0:** APPROVED_BY_USER ([DEC-AT-011](05_DECISOES_E_HISTORICO/DEC_AT_011_PH036.md)).
- **PH-03.7 / DOC-SMC-06 v1.0:** APPROVED_BY_USER ([DEC-AT-015](05_DECISOES_E_HISTORICO/DEC_AT_015_PH037.md)); pesquisa prévia em [DOC-PESQ-SMC-003](02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_003.md).
- **Depois da PH-03:** pesquisa de Wyckoff, ICT e PO3 feita em [DOC-PESQ-ESC-001](02_FONTES_E_EVIDENCIAS/PESQUISA_ESCOLAS_001.md) (DEC-AT-013).
- **Loop vigente:** [LOOP.md](06_CONTINUIDADE/LOOP.md) ([DEC-AT-012](05_DECISOES_E_HISTORICO/DEC_AT_012_LOOP.md), [DEC-AT-014](05_DECISOES_E_HISTORICO/DEC_AT_014_LOOP_SUPERVISIONADO.md), [DEC-AT-016](05_DECISOES_E_HISTORICO/DEC_AT_016_AUTONOMIA_DO_LOOP.md), [DEC-AT-017](05_DECISOES_E_HISTORICO/DEC_AT_017_PASSAGEM_DE_SESSAO.md)): ao vivo, sem agendamento; encadeia rodadas, mescla PRs só de corpus e homologa o que produz (`APPROVED_BY_LOOP`).
- **Regra vigente:** toda entrega é precedida de pesquisa ([regra do agente pesquisador](00_GOVERNANCA_E_HARNESS/REGRA_DO_AGENTE_PESQUISADOR.md)).
- **PH-03.8 / DOC-SMC-07 v1.1:** APPROVED_BY_LOOP ([DEC-AT-019](05_DECISOES_E_HISTORICO/DEC_AT_019_HOMOLOGACAO_PH038.md)); pesquisa prévia em [DOC-PESQ-SMC-004](02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_004.md). **PH-03.9 / DOC-SMC-08 v1.0:** APPROVED_BY_LOOP ([DEC-AT-020](05_DECISOES_E_HISTORICO/DEC_AT_020_HOMOLOGACAO_PH039.md)); pesquisa prévia em [DOC-PESQ-SMC-005](02_FONTES_E_EVIDENCIAS/PESQUISA_SMC_005.md). Sequência aprovada: 03.5 continuação; 03.6 reversão; 03.7 transferibilidade entre os seis futuros; 03.8 limitações e evidências; 03.9 revisão final.
- **Depois da 03.9:** pré-registro do primeiro teste; fontes de dados a levantar nesse momento.
- **DOC-SMC-01 v1.0:** material não canônico, fora de sequência e não homologado; preservado somente em quarentena, sem uso como dependência.

**Próxima ação autorizada:** PH-04.1 (ICT: modelo e terminologia), com pesquisa prévia ([DEC-AT-021](05_DECISOES_E_HISTORICO/DEC_AT_021_SUBFASES_PH04.md): subfases 04.1 a 04.9). Não declarar os documentos Wyckoff como validação empírica.

## 7. Organização do corpus

```text
corpus/AGENTE_TRADING_FRACTAL_BTC/
├── README.md
├── ROADMAP.md
├── 00_GOVERNANCA_E_HARNESS/
├── 01_METODOLOGIA_WYCKOFF_ICT_SMC_ELLIOTT/
│   ├── 00_GRAMATICA_COMUM/
│   ├── 01_WYCKOFF/
│   ├── 02_SMC/
│   ├── 03_ICT/
│   ├── 04_POWER_OF_THREE/
│   ├── 05_INTERESCOLAS/
│   └── 06_CONFLUENCIA_FRACTAL/
├── 02_FONTES_E_EVIDENCIAS/
├── 03_DOSSIES_DE_PESQUISA/
├── 04_TESTES_BACKTEST_E_VALIDACAO/
├── 05_DECISOES_E_HISTORICO/
└── 06_CONTINUIDADE/
```

O catálogo e o manifesto de migração identificam os arquivos efetivamente transferidos e distinguem documentos canônicos, revisões pendentes e material em quarentena. Não criar mecanismos paralelos de memória, checkpoint, fila, risco ou execução; aproveitar os controles do Harness existente quando forem adequados e estiverem adaptados ao domínio deste projeto.

## 8. Critério de conclusão da migração

A migração só será considerada concluída quando:
1. cada arquivo aprovado para publicação estiver no caminho funcional correto;
2. a origem e o SHA-256 estiverem registrados;
3. cada gravação tiver commit SHA, blob SHA e leitura de retorno integral;
4. o conteúdo de retorno corresponder exatamente ao conteúdo da origem (ou a transformação estiver documentada);
5. catálogo e manifesto estiverem reconciliados com o estado remoto;
6. itens excluídos/quarentenados estiverem listados por categoria, sem publicar conteúdo privado;
7. a branch passar por revisão; não fazer merge para `main` sem homologação específica.

A migração documental, a homologação metodológica, a validação empírica e qualquer implementação são efeitos separados.
