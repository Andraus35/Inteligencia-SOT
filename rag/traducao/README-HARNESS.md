# Operação do harness exclusivo da tradução

Este workspace está em `rag/traducao/`, separado do repositório SOT. Todos os comandos abaixo são executados a partir desta pasta. O `AGENTS.md` da raiz é a entrada geral, registrada por DEC-GOV-001; o daqui especializa a tradução. Não há instruções intermediárias em `rag/` ou registro global. O loader gera `work/<run-id>/<papel>/context.json` com etapa, papel, hashes, instruções, masters, manual e snapshot geral. A presença de um Markdown não impede leitores genéricos de abri-lo: o isolamento aplicado é ao processo iniciado pelo launcher.

O host confere os documentos gerais em `docs/governanca/registro.json` contra a versão esperada em `harness/policy.json`; ausência, link simbólico, hash ou versão divergente bloqueiam a operação. A entrada geral precisa ter o marcador de escopo de projeto; copiar a governança de tradução para a raiz não é aceito. O registro é mantido pelo coordenador conforme aprovação real, sem assinatura criptográfica de autoridade. O snapshot transporta entrada geral, política, matriz e decisões; seus hashes e o dos contratos são vinculados ao manifesto. Mudança exige nova execução; registros antigos sem vínculo não são migrados nem apagados.

`/scratch/context.json` é montado somente leitura sobre o scratch do papel. Não há montagem da raiz, do SOT ou dos documentos gerais do host. No job, leia a governança geral em `project_governance.documents` no contexto, em vez de tentar abrir caminhos da raiz. Isso não prova leitura ou entendimento pelo agente. A revisão da tradução e a aprovação de inclusão no corpus são decisões separadas; o estado técnico `DELIVERED` não libera RAG.

## Capacidades implementadas

- Specs/skills por papel em `specs/` e `.agents/skills/`: contexto `agent_contract`
  readonly com contrato comum, spec, skill comum e skill do papel. Manifesto
  vincula o conjunto dos três contratos; ausência, vazio, symlink ou alteração
  bloqueiam a operação. Legado sem vínculo exige nova execução, sem migração.
- Preparação OCR no host: `benchmarks/ocr_review_packet.py` gera pacote local
  rascunho com páginas/recortes, TXT/TSV brutos e HTML/Markdown. Consulta de
  integridade confere arquivos e recompõe PNG/linhas/crops sem aprovar fonte.
  [Operação e skill](../../docs/PREPARACAO-OCR-PILOTOS-2026-10-13.md).
- Validação de caminhos relativos, traversal e links simbólicos; escrita atômica de JSON.
- Hash do PDF original, da política, do plano congelado e do conjunto de artefatos de cada lote. Mudanças invalidam a revisão anterior.
- Inventário original congelado pelo coordenador; cobertura e IDs, páginas e tipos de bloco conferidos contra esse inventário.
- Comparação lexical de números, tokens protegidos e termos obrigatórios; preservação literal de fórmulas/código e valores por célula de tabela.
- Auditoria identificada, cobertura integral declarada e checks obrigatórios. Erros críticos/maiores não podem ser dispensados; menores precisam estar resolvidos ou aceitos explicitamente.
- Auditor adversarial híbrido: envelope obrigatório `hybrid` liga fonte,
  alvo, bundle e cálculo D atual. O host recalcula D, limita o parecer a 2 MB
  e bloqueia inconsistências ou questões P pendentes. O auditor transporta
  também `HYBRID-REVIEW.spec.md` (cinco documentos); os outros papéis mantêm
  quatro. [Procedimento, testes e limites](../../docs/REVISOR-ADVERSARIAL-HIBRIDO-2026-10-13.md).
- Gate de artefato obrigatório no host: contrato/referências independentes congelados
  antes do candidato, fonte/blocos/JSON e PDF real vinculados, perfis globais e
  prova recalculada no avanço/entrega. Execuções antigas sem vínculo não avançam.
  Procedimento e limites em [integração](../../docs/INTEGRACAO-GATE-TRADUCAO.md).
- Estados `CREATED → PLANNED → PILOT_TRANSLATED → PILOT_ACCEPTED → TRANSLATED → ACCEPTED → DELIVERED`, sem pular piloto. Reprovação passa para `PILOT_FAILED`/`FULL_FAILED`; somente `correct` abre `PILOT_CORRECTING`/`FULL_CORRECTING`, seguido de novo `mark-translated`. Até duas correções por lote, com snapshot anterior e motivo.
- Sandbox Docker: etapa montada somente leitura, escrita liberada apenas no diretório do papel e scratch, sem rede, sem socket Docker montado, usuário não privilegiado, capabilities removidas, recursos limitados e imagem fixada por digest. Nenhum token do host é passado pelo launcher.
- Locks no host: este fluxo lança jobs sequencialmente (limite mais restrito que o time de três agentes). Controles não competem com jobs e não há escritores concorrentes. Timeout de 900 segundos com remoção explícita do container; cleanup não confirmado coloca runtime em quarentena. Containers órfãos bloqueiam novos jobs. Encerramento por limite não equivale a tradução concluída.
- Integridade das referências upstream e avaliação independente da infraestrutura.

O coordenador confiável executa comandos de controle no host. Processos de trabalho não podem editar manifesto, política, governança ou o original. O launcher não restringe ferramentas externas usadas diretamente fora dele nem autentica uma pessoa por uma string em JSON. Agentes da interface só ficam sujeitos a essas montagens se suas ferramentas forem efetivamente executadas pelo launcher.

O gate usa locks exclusivos contra os jobs, confere o mesmo bundle antes/depois da avaliação e vincula a aprovação a esse hash. Um `SIGKILL` do launcher não executa cleanup; por isso containers remanescentes com o label da etapa bloqueiam o próximo launch. A recuperação exige conferir/parar o container identificado e remover a quarentena somente após verificação; não existe comando automático que dispense essa evidência.

## Limites explícitos

O runtime base tem Python, não um tradutor instalado. Este harness **não traduz PDFs**, não implementa RAG e não prova equivalência semântica. Comparação lexical não detecta todas as alterações de significado, unidades não anotadas ou inversões de regras: isso depende da auditoria contextual. O inventário exige revisão contra o PDF, pois cobertura perfeita de um inventário incompleto não comprova cobertura da fonte.

A verificação de PDF exige assinatura, integridade e identidade de texto/raster
com referências independentes congeladas. Não certifica validade completa,
acurácia do OCR, segurança PDF ou equivalência semântica. Fonte escaneada sem
camada textual bloqueia o perfil nativo v1; o caminho v2 exige o contrato de
fonte OCR revisada descrito abaixo. O auditor registra
`layout=true` somente após inspeção real. Hash do bundle inclui todos os arquivos;
alteração exige nova auditoria. Ver [contrato e comandos novos](../../docs/INTEGRACAO-GATE-TRADUCAO.md).

São declarações registradas, e não autenticação de consentimento humano: `glossary_approved_by`, `reviewer` e `accepted_by`. O coordenador deve registrar apenas decisões efetivamente dadas pelo usuário. O runtime é offline por padrão. Tradução remota, imagem com modelos e mudanças de política exigem escopo próprio; não há fallback remoto nem bypass sem sandbox.

## Estrutura e ownership

```text
rag/traducao/
  AGENTS.md
  MASTER-AGENTES.md
  MASTER-PROJETO-TRADUCAO.md
  README-HARNESS.md
  .agents/skills/translation-quality/SKILL.md
  harness/
    harness.py
    policy.json
    tests/test_harness.py
    vendor/                     # referências fixadas, sem registro global
  templates/                    # incompletos por intenção; não são dados de execução
  input/                        # PDF fonte; ignorado pelo Git
  runs/<run-id>/
    control/                    # manifesto, gates, snapshots: coordenador confiável
    coordenador/                # plano e inventário congelado
    tradutor/pilot/              # translation.json, translated.pdf e derivados
    tradutor/full/
    auditor/pilot/               # review.json
    auditor/full/
  work/                         # scratch, contextos, locks: ignorado pelo Git
  .harness-eval/                 # relatórios upstream locais: ignorado pelo Git
```

## Validação da infraestrutura

```sh
python3 -B harness/harness.py doctor
python3 -B harness/harness.py selfcheck
python3 -B -m unittest discover -s harness/tests -v
TRANSLATION_TEST_DOCKER=1 python3 -B -m unittest discover -s harness/tests -v
python3 -B harness/harness.py score
```

O teste Docker tenta escrever no original, governança, manifesto, papel alheio e sistema; testa também ausência do SOT/credenciais, escrita permitida do papel e bloqueio de conexão externa. A imagem deve estar previamente disponível no daemon; o launcher usa `--pull=never`. Sua falta bloqueia a execução.

Para disponibilizar exatamente a imagem fixada (download de infraestrutura, sem conteúdo documental):

```sh
docker pull python@sha256:05cda9777409a9c3ffddd94a4c476b79f0769a0b4857f0c7ed9226b6800b0d6f
```

## Execução do PDF real

Os pilotos existentes e seus bloqueios atuais estão registrados no catálogo e
na [verificação de integração](../../docs/translation-verification-production-integration.json).
O exemplo abaixo usa arquivo/ID ilustrativos e **não foi executado**; substituir
pelos dados reais. Criar/importar o PDF em `input/` com autorização, sem publicar
seu conteúdo por inferência.

```sh
python3 -B harness/harness.py init-run --run-id documento-001 --source input/documento.pdf --source-language en --target-language pt-BR
```

Preencher `templates/plan.json` em `runs/documento-001/coordenador/plan.json`. Registrar o par escolhido, glossário aprovado, inventário revisado, piloto, ferramentas/versões, modelos/parâmetros e SHA-256 do prompt. `privacy` deve ser `local`. `source_blocks` usa IDs, página, tipo e texto; tabelas acrescentam `cells`, fórmula/código `preserved_content`, unidades/identificadores podem usar `protected_tokens`.

```sh
python3 -B harness/harness.py freeze-plan --run-id documento-001 --plan runs/documento-001/coordenador/plan.json
```

Antes de criar o candidato ou lançar o tradutor, preparar referência independente
revisada e executar `freeze-artifact-contract`, conforme
[contrato e comando completo](../../docs/INTEGRACAO-GATE-TRADUCAO.md).
Sem esse passo, `launch` e `mark-translated` bloqueiam. Scans sem texto extraível
exigem também `freeze-source-ocr` e contrato v2, conforme a seção de fonte OCR
revisada; a preparação de rascunhos não satisfaz a revisão competente. O procedimento exige nova execução;
não migrar um aceite antigo para preencher evidências ausentes.

```sh
python3 -B harness/harness.py launch --run-id documento-001 --role tradutor -- python -c 'import os; print(os.environ["TRANSLATION_CONTEXT"])'
```

O segundo comando só demonstra o loader, não executa tradução. Após instalar e validar uma imagem adequada para o tradutor, o comando real deverá produzir `translation.json` (lista dos blocos traduzidos no mesmo esquema) e `translated.pdf` no diretório do lote. A versão inicial não suporta exclusões/divisões/fusões de blocos: o inventário é preservado integralmente.

```sh
python3 -B harness/harness.py mark-translated --run-id documento-001 --batch pilot
python3 -B harness/harness.py bundle --run-id documento-001 --batch pilot
```

O auditor usa o hash retornado em seu `review.json`, preenche todos os checks após revisão e relaciona todos os blocos. Para cada achado: `id`, `block_id`, `severity` (`critical|major|minor`), `status` (`open|resolved|accepted`), `source_evidence`, `translation_evidence`, `reason`; resolvidos requerem `resolution_evidence`, menores aceitos requerem `accepted_by`.

Preencher também o envelope `hybrid` do template vigente: registrar modelo
efetivamente usado, hash do prompt, nove eixos, hipóteses alternativas e dúvidas.
Usar `envelope(source_blocks, target_blocks, bundle_sha256, probabilistic)` de
`scripts/translation_hybrid_review.py` no host para construir os bindings dos
blocos atuais; o gate recalcula os mesmos valores e não aceita digest fornecido
como prova. `source_first` e independência só podem ser declarados após o
procedimento real da skill do auditor. Identidade interna não exposta deve ser
relatada como desconhecida. Não preencher checks ou booleans por ausência de
achados. D pode passar uma inversão de significado com os mesmos números;
P não dispensa referência independente ou revisão competente.

```sh
python3 -B harness/harness.py gate --run-id documento-001 --batch pilot
python3 -B harness/harness.py correct --run-id documento-001 --batch pilot --reason 'Corrigir os achados documentados na revisão do piloto'
```

Executar `correct` apenas após gate reprovado. O snapshot é feito **antes** da alteração. Depois o tradutor corrige, o auditor atualiza o hash e revisa novamente, e o gate é repetido. Após piloto aceito, repetir para `full`; por fim executar `deliver --run-id documento-001`. `DELIVERED` significa bundle estruturado com os contratos implementados atendidos, não integração ao SOT nem certificação da tradução.

## Harness Eval: procedimento upstream, escopo local

Fonte: Tech Leads Club `harness-eval` v1.8.3, commit `6df68d52028b9261058231e0f4998048c0352f45`. A skill é de **avaliação**, não de setup; foi consultada para desenhar a avaliação deste harness. Cópia integral e protocolo estão em `harness/vendor/harness-eval/`.

```sh
python3 -B harness/harness.py eval-inventory --run-id bootstrap
```

Antes de Track A, ler os candidatos opcionais e cumprir Q1/Q2 do `SKILL.md`: escolher documentos opcionais e orçamento de B/C. Não executar B/C por inferência. A verifica caminhos/comandos; B examina redundância com dois juízes e armadilhas; C utilidade com dois juízes, armadilhas e dependências de leitura. Relatório não autoriza cortes.

Após registrar a escolha do usuário:

```sh
python3 -B harness/vendor/harness-eval/scripts/track_a_correctness.py --root . --run-id bootstrap
```

Os resultados ficam nesta etapa, nunca na raiz do projeto/SOT. Se forem autorizados B/C, usar o coordenador e dois juízes independentes, sem exceder três agentes; o segundo não vê as notas do primeiro ou o gabarito das armadilhas. Ler os prompts upstream antes disso. Correções do harness devem responder a evidência; cortes de governança propostos por B/C exigem decisão após relatório.

## Harness Score: diagnóstico, não meta artificial

Fonte: [paladini/harness-score](https://github.com/paladini/harness-score), ligado à comunidade Tech Leads Club. A skill upstream se chama `harness-engineering`, não `harness-score`; está em `harness/vendor/harness-engineering/`. Referência fixada no commit `90f67d40d56cfe8bd11112e76f48880752f196d1`. CLI npm `harness-score@1.8.1`, sem dependências runtime, fixada por integridade SHA-512 e hashes individuais em `provenance.json`.

O comando local recebe apenas esta pasta e não faz chamadas LLM. Mede estrutura,
não fidelidade do PDF. Por DEC-HARNESS-002, a raiz dispõe de workflow CI, sensores
e gate L4 oficial: executar `make check` na raiz e consultar
`docs/HARNESS-QUALIDADE.md` no host. Os jobs mantêm permissões restritas à etapa;
Score da raiz e Score local têm escopos diferentes. Execução remota de CI exige
evidência própria; presença do workflow não comprova execução.

## Prevenção e correção de regressões

### Fonte scan com OCR revisado

[Contrato OCR integrado](../../docs/CONTRATO-OCR-IMPLEMENTADO.md) e
[Spec/Plan/Tasks](specs/OCR-SOURCE.spec.md). Depois de `freeze-plan`, uma nova
run pode usar `freeze-source-ocr --run-id ID --contract CAMINHO --observations
CAMINHO --trusted-contract-sha256 SHA`, antes do freeze do contrato de destino
e de qualquer candidato. Contrato cobre todo plano, páginas físicas, regiões,
células, crops e observação bruta; aprovação externa e revisão competente
continuam necessárias. `verify-source-ocr --run-id ID` é consulta sem avanço.

Destino v2 exige `source_ocr_sha256` pinado. Original não é substituído por
camada OCR; v1 continua exigindo texto nativo. Gate/avanço/entrega recalculam
prova; não migrar execuções anteriores. Strings/hash/review não autenticam
humano nem provam acurácia da transcrição. Nenhum modelo novo nos jobs.

Reproduzir erro com fixture sem conteúdo do PDF → corrigir o mecanismo responsável → executar testes afetados → auditoria independente → suíte completa e avaliação de infraestrutura. Não alterar fontes upstream vendorizadas; adaptações são implementadas no harness local e atribuídas. Nunca apagar achados para melhorar nota. Configurações, scripts e masters são revisados como artefatos do projeto, e não por agentes de tradução com permissão de escrita na governança.

## Continuidade e bootstrap CTX-01

O manifesto novo inclui continuity_sha256. Init/load/launch revalidam root,
roadmap/catálogo/handoff atual/atomic-spec e as instruções locais, além dos vínculos
anteriores. O bootstrap obrigatório verifica o snapshot readonly e os contratos
antes do comando filho; o host confere seu recibo. Versões antigas sem vínculo
exigem nova run, sem migração. Não é atestado cognitivo ou aprovação documental.
O contexto transportado não amplia a montagem /stage nem a rede dos três papéis.

<!-- context-facts:start -->
```json
{
  "fact_sources": {
    "max_agents": {
      "keys": [
        "max_agents"
      ],
      "path": "rag/traducao/harness/policy.json"
    },
    "max_correction_rounds": {
      "keys": [
        "max_correction_rounds"
      ],
      "path": "rag/traducao/harness/policy.json"
    },
    "policy_version": {
      "keys": [
        "project_governance_version"
      ],
      "path": "rag/traducao/harness/policy.json"
    },
    "roles": {
      "keys": [
        "roles"
      ],
      "path": "rag/traducao/harness/policy.json"
    }
  },
  "facts": {
    "max_agents": 3,
    "max_correction_rounds": 2,
    "policy_version": "1.0.0",
    "roles": [
      "coordenador",
      "tradutor",
      "auditor"
    ]
  },
  "relations": []
}
```
<!-- context-facts:end -->
