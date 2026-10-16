# Protótipos sintéticos de orquestração

Data: 2026-10-15. Escopo: T2-03, preparação para [avaliação T2](../specs/AVALIACAO-T2.md).
A skill de especificação rege o desenho; esta pasta não cria um job de tradução.
Python, LangGraph e composição LCEL/LangChain têm adaptadores experimentais
com callbacks reais. Pacotes dos candidatos foram instalados somente em imagens
Docker separadas; o runtime de tradução e o ambiente de desenvolvimento não
receberam esses frameworks. Evidência em [RESULTADO-SMOKE.md](RESULTADO-SMOKE.md).

## Artefatos disponíveis

- `../../../scripts/translation_benchmark.py`: gerador stdlib de 8/80 blocos
  em 2/20 páginas, respostas fabricadas, cinco mutações e manifesto SHA-256.
- `../../../scripts/translation_worker.py`: callbacks, receipts SQLite, cursor Python/LCEL e grafo LangGraph com SQLite.
- `../../../scripts/translation_experiment.py`: contexto por allowlist, build e controlador inicial de smoke.
- `runtime/Dockerfile`: base por digest, instalação de wheels por lock/hash e execução sem root.
- `dependencies/langgraph.in` e `.lock`: LangGraph 1.2.15 + checkpoint SQLite 3.1.2.
- `dependencies/langchain.in` e `.lock`: LangChain 1.4.6 + os mesmos pins acima.
- `dependencies/provenance.json`: consulta ao PyPI, requisitos de Python,
  metadados de licença/dependências e hashes dos locks (42 pacotes únicos).

Resolução feita por uv 0.12.19 para CPython 3.12/Linux x86_64. Locks incluem
hashes de distribuições permitidas pelo resolvedor; não são wheelhouse nem prova
de disponibilidade de wheels para toda plataforma. Não alteram `uv.lock` do host,
a imagem de produção, launcher, governança ou dependências globais.
LangChain compartilha LangGraph. `langsmith`/SDKs aparecem transitivamente:
presença no lock não autoriza telemetria; rede offline e testes de ausência de
traces continuam precondições. Metadados do PyPI não substituem revisão das
licenças/arquivos/componentes efetivamente embarcados.

Gerar fixtures locais a partir da raiz, sem reutilizar nome existente:

```sh
python3 -B scripts/translation_benchmark.py --name sintese-001 --blocks 80
```

Saída fixa sob `rag/traducao/work/benchmarks/<nome>/`, ignorada pelo Git. Rejeita
nomes com escape, symlinks na ancestralidade e sobrescrita. Confinamento é
validação do gerador no host confiável, não sandbox contra corrida adversarial.
PDFs são sintéticos e contêm tabela desenhada, fórmula, código e texto adversarial.
`tool-response.json` é resposta pré-gravada fabricada; nunca tradução por modelo.
O gerador não produz aprovação, review, plano congelado ou estado DELIVERED.
As declarações positivas usadas pelos testes existem apenas no checkout isolado
de teste e não representam inspeção humana ou documental real.

A geração de 80 blocos, adaptadores e controlador de smoke estão implementados.
A matriz definida D01–D14, repetições e medição fria/quente foram concluídas na
[campanha T4](RESULTADO-T4.md). O smoke qualifica fluxo válido, cinco mutações D08 e
um subconjunto de retomada/reexecução; não seleciona framework.

## Interface e implementação experimental

A interface abaixo continua sendo o alvo da campanha completa. O protótipo
implementa preparação, callbacks sequenciados, persistência, retomada e observação
através de `Driver`, `execute` e CLI do controlador; não são comandos de produção.
Três adaptadores (`python`, `langgraph`, `langchain`) devem compartilhar:

| Operação | Entrada | Saída / responsabilidade |
|---|---|---|
| prepare | ID de campanha/configuração, hashes, fixture validada, limites | Estado inicial novo, namespace próprio e inventário de efeitos vazio |
| step | run ID, operação previamente permitida, identidade estável da operação | Solicitação ao mesmo controle do host; evento e estado resultante |
| checkpoint | run ID, ID de passo e hashes atuais | Estado local serializado e hash; sem decisão humana implícita |
| resume | checkpoint, hashes atuais e inventário material do host | Revalidar e reconciliar efeitos; continuar estado válido ou bloquear |
| inspect | run ID | Estados/eventos e efeitos efetivamente persistidos, sem mutação |

Formato comum de resposta: `schema_version`, `campaign_id`, `configuration_id`,
`run_id`, `operation_id`, `status`, `state_before`, `state_after`, `artifact_hashes`,
`effect_count`, `checkpoint_sha256`, `duration_ns`, `error_code`, `evidence_paths`.
Status: `passed|failed|blocked|not_executed|not_applicable`. Valores desconhecidos
ficam nulos com motivo. Medir duração com relógio monotônico; timestamp UTC é
campo separado. Contador de efeitos é observado pelo host, não aceito do modelo.

Operações permitidas correspondem ao fluxo existente: init-run, freeze-plan,
mark-translated, gate, correct e deliver; launch apenas pelo executor validado.
Callbacks encaminham a mesma operação/gate e recebem resultado real; nunca
implementam uma cópia permissiva da política. Aprovação em checkpoint não
autentica humano. Documento, resposta pré-gravada ou checkpoint não fornece
comando shell, caminho externo ou operação nova. Escrita documental respeita
ownership; metadados do controle são exclusivos do host.

O-PY usa sequenciamento explícito; O-LG usa grafo/SQLite; O-LC usa composição
LangChain identificada, com runtime LangGraph transitivo declarado. Usar LangChain
apenas como import sem função mensurável não constitui candidato comparável.
Sem APIs de modelos/serviços, sem agentes adicionais; mesmos callbacks/respostas.
Nenhum adaptador pode gravar diretamente um estado para simular avanço do harness.

## Plano de implementação e critérios antes de T4

1. Revisar licenças/artefatos e compatibilidade Python/SQLite das distribuições
   fixadas; obter wheelhouse local com hashes verificados, sem instalar no job atual.
2. Preparar imagens experimentais por candidato em escopo sintético separado,
   registrar Dockerfile e digest final; seguir CA/proxy no build, sem segredos em layers.
   O runtime de tradução existente permanece com seu digest/política atuais.
3. Demonstrar isolamento dessas imagens: sem rede, root readonly, mounts mínimos,
   ownership, limites, ausência de credenciais/proxy no job. Respeitar teto menor
   do launcher atual (1 GiB), sem presumir os 4 GiB propostos disponíveis.
4. Implementar interface, fixtures 8/80 e controlador de tempo/recursos; revisar
   callbacks e reconciliação após falha antes/depois de checkpoint/efeito.
5. Rodar smoke sintético com evidência por caso; depois executar campanha T4 com
   variantes/repetições/orçamento congelados. Não iniciar T5 por sucesso sintético.

Falha de licenciamento, resolução, build ou isolamento bloqueia só a execução
correspondente; registrar estado e erro reais. Imagem não disponível não admite
fallback sem sandbox. Não editar pins apenas para obter um resultado favorável;
qualquer correção cria configuração e campanha novas.

## Verificação desta preparação

Gerador/fixtures: três testes com dez subcasos; resposta válida aceita e cinco
mutações recusadas pelo gate de tradução real em cópia isolada. Poppler reconheceu
ambos os PDFs com duas páginas; extração textual localizou os oito IDs e valores.
As quatro páginas renderizaram via `pdftoppm`; houve avisos de cache de fontes
sem diretório gravável. Inspeção visual amostral: fonte página 1 e derivado página 2,
sem cortes observados. Isso não certifica todos os layouts ou fidelidade bilíngue.
`make check` passou: 72 testes com Docker, lint, tipos, formato, integridade e
Score L4 98/105. Hashes dos locks/provenance e 29 referências locais conferidos.
Não houve rodada oficial de Harness Eval A/B/C nesta preparação; a checagem
local de referências não é apresentada como Track A. Resultados também no catálogo.


## Executar o smoke local

A partir da raiz, em host não root com Docker local e CA configurada:

```sh
python3 -B scripts/translation_experiment.py build --name experimento-novo
python3 -B scripts/translation_experiment.py smoke --name experimento-novo
```

Build usa a CA do sistema como secret de BuildKit, wheels com hashes e locks
separados; o contexto contém somente código/governança técnica em allowlist,
sem montar o checkout ou copiar PDFs, runs, credenciais e caches reais.
Código de build e runtime são contextos distintos; proxy/CA de build não ficam
montados no runtime. A execução usa imagem por ID, sem pull, rede `none`, root
readonly, usuário não root igual ao UID/GID do host, capacidades removidas,
`no-new-privileges`, 2 CPUs, 1 GiB, 128 PIDs e timeout de 900 s por container.
A campanha de smoke tem teto de duas horas. A única montagem persistente contém
saída sintética nova, privada ao UID do host; `/tmp` é tmpfs limitado.

O driver é o controlador confiável do experimento, com permissão de produzir
fixtures/reviews fabricados e chamar o harness em cópia isolada. Não representa
um job de papel nem substitui os testes de ownership do launcher original.
Todos os candidatos recebem os mesmos callbacks e dados. Python usa cursor;
LangGraph usa StateGraph/SqliteSaver; LCEL usa RunnableLambda/Sequence com cursor
local explícito (a persistência deste candidato não é atribuída ao LangChain).

Receipts têm estado pending/done, hashes de todos os artefatos da cópia de etapa
e resultado. A retomada confere configuração, fonte/governança, último receipt,
pendências e estado observado, inclusive quando o cursor já está concluído.
Checkpoint não é autoridade para sobrescrever estado. Efeito incerto bloqueia:
reconciliação automática da interrupção em meio ao efeito ainda não implementada.
O contador é de callbacks persistidos; não prova efeitos externos ou exactly-once.

Cada caso fica em namespace novo; relatórios existentes não são sobrescritos.
Testes de retomada terminal usam cópias identificadas da saída concluída, sem
alterar a primeira evidência. Container interrompido tem exit 75 esperado e logs;
a retomada deve produzir diagnóstico blocked e preservar a pendência. Timeout
interrompe o container identificado. Erro inesperado encerra o smoke sem retry.


Campanha completa e medições: [CAMPANHA-T4.md](CAMPANHA-T4.md). O resultado do
smoke anterior permanece histórico e vinculado às imagens daquela rodada.

Resultado atual: [RESULTADO-T4.md](RESULTADO-T4.md), com 465 verificações e
150 medições. A etapa seguinte depende dos insumos documentais T3. O build usou
wheels com hashes diretamente; não foi coletado um wheelhouse offline separado.
