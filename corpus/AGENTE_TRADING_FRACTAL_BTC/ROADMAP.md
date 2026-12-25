# ROADMAP — Corpus AGENTE_TRADING_FRACTAL_BTC

**Estado:** estrutura inicial criada; migração documental ainda não iniciada.  
**Destino:** `Andraus35/Inteligencia-SOT`, branch `main`, prefixo exclusivo `corpus/AGENTE_TRADING_FRACTAL_BTC/`.  
**Natureza:** corpus documental independente, segregado do projeto Inteligência SOT já existente neste repositório.

## 1. Fronteira de separação

Este diretório é o espaço exclusivo do trabalho de pesquisa metodológica AGENTE_TRADING_FRACTAL_BTC.

- Não mover, renomear, sobrescrever ou reorganizar arquivos já existentes na raiz, em `docs/`, `rag/`, `.agents/`, `.claude/`, `.github/`, `scripts/` ou `tests/`.
- Não incorporar documentos do projeto de tradução/RAG por conveniência.
- Não alterar a governança, os agentes, os workflows, o código ou os contratos do Inteligência SOT.
- Não escrever nos repositórios Sistema-Operacional-de-Trading (SOT) ou bot-finance-trade; permanecem referências exclusivamente de leitura.
- Todo artefato deste corpus deve permanecer sob este prefixo. Não criar cópias paralelas fora dele.

A raiz deste corpus contém somente este `ROADMAP.md`. Os demais documentos devem ficar em subpastas funcionais.

## 2. Estrutura documental

```text
corpus/AGENTE_TRADING_FRACTAL_BTC/
├── ROADMAP.md
├── 00_GOVERNANCA_E_HARNESS/
├── 01_METODOLOGIA_WYCKOFF_ICT_SMC_ELLIOTT/
│   ├── 01_WYCKOFF/
│   ├── 02_SMC/
│   ├── 03_ICT/
│   └── 04_ELLIOTT/
├── 02_FONTES_E_EVIDENCIAS/
├── 03_DOSSIES_DE_PESQUISA/
├── 04_TESTES_BACKTEST_E_VALIDACAO/
├── 05_DECISOES_E_HISTORICO/
└── 06_CONTINUIDADE/
```

Cada pasta funcional receberá seus próprios documentos de índice/controle quando o primeiro artefato real for migrado. Não criar arquivos vazios nem marcadores sem finalidade.

## 3. Escopo metodológico e operacional

O corpus pesquisa Wyckoff, SMC, ICT e Elliott de forma distinguível, incluindo induções, capturas de liquidez, estrutura, deslocamento, zonas e confluências. Não presumir equivalência terminológica entre escolas.

O escopo de instrumentos operacionais continua restrito a futuros:
- CME BTC/MBT;
- CME NQ/MNQ;
- COMEX GC/MGC;
- CME ES/MES;
- ICE Brent B;
- COMEX SI/SIL.

Spot, ações/ETFs à vista, CFDs e OTC não são instrumentos operacionais deste corpus. Perpétuos de cripto, caso futuramente pesquisados, são subclasse separada, com venue e regras próprias, sem equivalência automática com futuros datados.

## 4. Estado de pesquisa herdado — não é homologação

- PH-01: homologada.
- PH-02 / Wyckoff: homologada.
- PH-03 / SMC: em andamento.
- DOC-SMC-00 v1.0: conteúdo auditado favoravelmente e aguardando revisão/homologação do usuário; não considerar aprovado.
- PH-03.2: permanece LOCKED até homologação expressa do DOC-SMC-00.
- DOC-SMC-01: material não canônico, fora de sequência e não homologado; não usar como dependência nem promover por inferência.

Este estado é um retrato de continuidade e deve ser atualizado somente com evidência e decisão correspondentes. Não converte parecer técnico em aprovação humana.

## 5. Regra determinística de gravação GitHub

Este repositório substitui a Biblioteca GPT como destino de persistência deste corpus. A gravação deve usar exclusivamente o conector GitHub neste repositório e neste prefixo.

Para cada arquivo, individualmente:

1. Confirmar branch, caminho, existência e estado atual do arquivo por leitura.
2. Se o caminho não existir, criar; se existir, reler e obter o blob SHA atual antes de atualizar.
3. Efetuar uma única gravação por chamada. Nunca executar gravações paralelas no mesmo caminho.
4. Registrar o commit SHA retornado.
5. Fazer readback do caminho no branch de destino e comparar o conteúdo completo, além do blob SHA.
6. Só marcar como persistido após o readback confirmar o conteúdo esperado e o commit correspondente.
7. Se o resultado da gravação for ambíguo, não repetir. Primeiro consultar caminho, blob e histórico de commits; reconciliar o estado observado.
8. Em conflito de SHA, reler o arquivo e reconciliar; nunca sobrescrever uma versão concorrente por tentativa cega.
9. Alterações ficam limitadas ao prefixo deste corpus. Uma alteração fora dele é bloqueada.

O fluxo de gravação não publica PDFs, arquivos de execução, caches, decks, credenciais, dados pessoais ou materiais privados. Como o repositório é público, qualquer documento gravado neste prefixo ficará publicamente acessível; somente material adequado à publicação pode ser migrado.

## 6. Próxima sequência

1. Criar os controles mínimos de governança e índice dentro do prefixo.
2. Migrar documentos já existentes preservando versão, proveniência, estado de aprovação e hashes quando disponíveis.
3. Verificar cada arquivo após a gravação e reconciliar o manifesto somente depois do readback.
4. Retomar a PH-03 sem avançar gates por presunção.

Nenhum documento de pesquisa foi migrado por este commit. Este arquivo estabelece apenas a fronteira e o protocolo do corpus.
