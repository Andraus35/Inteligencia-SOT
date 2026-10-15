# Gate experimental vinculado ao PDF real

Data: 2026-10-10, America/Cuiaba. Estado: implementação experimental do host,
fora dos estados e gates de aprovação do harness. Política IG-01..IG-10 preservada.
O LLM continua responsável por interpretar/traduzir/corrigir; este verificador
calcula obrigações objetivas sem consumir suas justificativas como prova.

## Pesquisa e escolhas técnicas

A pesquisa atualizou fontes primárias/especificações e manuais dos mecanismos.
O [registro HTTP](PESQUISA-GATE-ARTEFATO-FONTES.json) registra respostas, falhas,
URLs e hashes dos bytes consultados; caches locais preservam capturas.
A URL inicialmente usada para metrics retornou404; encontramos e consultamos
a tarefa unificada WMT25 de avaliação, com previsão de qualidade, detecção por
trecho, correção e challenge sets. O link antigo de metrics aponta paraWMT23
e foi identificado como histórico, não como edição atual. NIST retornou 403 em duas URLs; nenhuma conclusão desta implementação
depende de conteúdo que não conseguimos consultar. Nenhum texto do livro saiu
do ambiente. HTTP200 comprova acesso, não qualidade ou autoridade automática.

| Base consultada | Achado aplicável | Implementação/limite |
|---|---|---|
| [MQM contextual, TACL 2021](https://aclanthology.org/2021.tacl-1.87/) | Avaliação contextual por erros e referência humana competente | Parecer LLM permanece distinto da prova calculada; não criamos gold humano |
| [OmniDocBench](https://github.com/opendatalab/OmniDocBench) | Texto, tabelas, fórmulas, localização e ordem exigem dimensões distintas | Verificamos texto e raster de todas as páginas; benchmark de parsing não certifica tradução |
| [in-toto, specs](https://in-toto.io/docs/specs/) | Referências e cadeia de artefatos precisam identidade verificável | Digest do contrato recebido por canal confiável e hash da fonte; não implementamos assinaturas/identidade humana |
| [Poppler pdftotext](https://manpages.debian.org/bookworm/poppler-utils/pdftotext.1.en.html) | Extração tem modos e ordem próprios, não representa toda visibilidade | Extração bbox é comparada ao texto esperado, separadamente do raster |
| [Poppler pdftoppm](https://manpages.debian.org/bookworm/poppler-utils/pdftoppm.1.en.html) | Página/resolução/formato precisam configuração explícita | PPM RGB, 144dpi, página física, igualdade de todos os bytes; nenhuma máscara/tolerância |
| [WMT25, avaliação unificada](https://www2.statmt.org/wmt25/mteval-subtask.html) | Qualidade por segmento, detecção por trecho, correção e challenge sets são tarefas distintas, com contexto documental | Matriz mede predicados locais e registra categorias separadas; não declaramos desempenho WMT nem validação en–pt-BR |

Esta é uma aplicação delimitada das práticas consultadas, não uma demonstração
de superioridade ao estado da arte. A revisão técnica independente apontou
limites de recursos, dependências do render e perfil PDF, registrados abaixo.

## Spec comportamental

**ART-TRUST-01 — identidade confiável.** QUANDO contrato/hash da fonte diverge do
congelado recebido pelo executor confiável, ENTÃO bloquear antes dos checks,
PORQUE a referência não pode mudar junto com o candidato. Referências: IG-04,
GATE-QUALIDADE-DETERMINISTICO. Verificação: adulteração simultânea de referência
e candidato com digest externo original; troca de fonte; schema fechado,
chaves/IDs duplicados, página booleana, checker desconhecido.

**ART-PDF-02 — entrega efetiva.** QUANDO todas as páginas do candidato são
verificadas, ENTÃO calcular texto e raster desde cópia privada dos mesmos bytes,
PORQUE packet/reason/JSON corretos não provam PDF correto. Referência: IG-05.
Verificação: número diferente, cabeçalho trocado, regra acrescida/omitida,
páginas faltantes/extras/trocadas, pintura opaca, texto invisível e recorte.

**ART-PROOF-03 — ausência de prova.** QUANDO requisito obrigatório não possui
checker semântico implementado, ENTÃO registrar UNPROVEN e BLOCKED, PORQUE
string passed/reason/nota LLM não concede prova. Referências: IG-02/IG-03.
Verificação: semantic_equivalence com texto/raster conformes; autodeclaração e
justificativa falsa fornecidas como campos de prova são recusadas pelo schema.

**ART-FAIL-04 — interrupção segura.** QUANDO orçamento, processo, ferramenta,
input ou evidência está incompleto/inválido, ENTÃO bloquear sem aprovação,
PORQUE ausência de resultado não significa conformidade. Referência: IG-03.
Verificação: timeout, página não renderizada, binário alterado, JSON profundo,
limites de leitura/stdout e recursos reais de subprocessos, FIFO/link simbólico,
interrupção antes da publicação e recusa de sobrescrita.

## Plan implementado

1. `translation_artifact_gate.py` recebe contrato e digest confiável separado,
   fonte/candidato, congela bytes e valida esquema fechado.
2. Contrato exige texto **e** raster de cada página física. IDs/checker/página
   únicos; nenhuma obrigação opcional, checker/flag/comando definidos pelo dado.
3. Fonte tem hash e âncora por requisito. Âncora comprova presença textual,
   não interpretação/autoridade da tradução esperada. Contrato exige revisão
   confiável externa ao tradutor; string/digest enviados pelo próprio produtor
   não estabelecem essa confiança.
4. Poppler usa cópias em diretório privado, arquivos de render diferentes por
   página e executáveis `/usr/bin` cujo hash é conferido antes/depois.
5. Texto compara tokens na ordem bbox, relaxando somente whitespace via split/join;
   sem normalização Unicode, números, sinais ou caixa. Código cuja semântica
   depende de whitespace exige checker literal adicional ainda não implementado.
6. Raster compara todos os bytes PPM RGB a 144dpi com referência prévia.
   Nenhuma região pode ser escondida por máscara/tolerância. Metadata diferente
   sem mudança textual/visual passa; reflow visual válido reprova neste perfil.
7. Resultado por obrigação: PASS/FAIL/UNPROVEN; qualquer falta obrigatória
   bloqueia. CONSTRAINTS_PASSED comprova somente identidade com referência,
   nunca equivalência semântica geral ou aprovação de corpus.
8. Publicação atômica por arquivo temporário completo e link exclusivo, com
   fsync antes do efeito; interrupção não publica JSON parcial. Relatórios em work ou `docs/translation-verification-*`;
   não sobrescrevem históricos, não alteram estado/política/runs do harness.

Orçamentos fixos: contrato1MB, PDF40MB, até64páginas/192obrigações, dimensões
até1000pt, raster até4milhões de pixels, XML8MB. Processos têm RLIMIT_AS768MiB,
RLIMIT_FSIZE24MB, CPU30s e128descritores; stdout/stderr usam arquivos limitados.
Timeout30s é interrupção operacional, não procedimento decisório com budget de
operações. A função Python é API interna do host confiável; CLI restringe leituras
e saídas; inputs devem ser arquivos regulares sem symlink. Não executar a função dentro de servidores multithread: o limite usa
preexec_fn POSIX. Não é substituto da sandbox Docker do launcher.

## Tasks e evidências

- Implementação e cenários em [gate](../scripts/translation_artifact_gate.py),
  [matriz](../scripts/translation_artifact_stress.py) e
  [testes](../tests/test_translation_artifact_gate.py).
- Resultado final: [matriz executada](translation-verification-artifact-gate-reviewed.json).
- Primeira rodada: [histórico](translation-verification-artifact-gate.json).
  Uma repetição atravessou edição do checker e diferiu no hash da implementação;
  todos os resultados decisórios esperados coincidiram. Não ocultamos a rodada:
  final usa configuração estável e arquivo/diretório distintos.
- Gold da matriz é sintético/de desenvolvimento, escrito pelo autor e conhecido.
  Referência é gerada antes dos candidatos; não é benchmark cego nem validação
  bilíngue independente. Reserved anterior permaneceu fechado.

Verificação completa: `make check` passou com **144 testes**, Docker, lint,
tipos, formato, governança eL4 98/105. Revisão técnica independente executada
por leitura; testes foram executados pelo autor no host.

Resultado final: **32cenários/64execuções**, todos com resultado esperado e
relatório idêntico em duas execuções na configuração estável:28defeitos
bloqueados,2controles de identidade aceitos,1reflow legítimo fora do perfil
bloqueado e1requisito semântico sem prova bloqueado como UNPROVEN. O reflow é
bloqueio de caso válido por restrição do perfil, não erro detectado. Estas
categorias não são agregadas em uma alegação de100% de fidelidade.

## Como executar

Na raiz, matriz em diretório/relatório inéditos:

```sh
python3 scripts/translation_artifact_stress.py \
  --work rag/traducao/work/artifact-gate-nova-execucao \
  --output docs/translation-verification-artifact-gate-nova-execucao.json
```

Esse comando reproduz os mesmos cenários; novo nome não cria novos exemplos.
Para validar um candidato, digest é recebido do responsável pelo contrato
congelado, separadamente do candidato. Não recalcular automaticamente o digest
fornecido para fazer passar um contrato alterado:

```sh
python3 scripts/translation_artifact_gate.py \
  --contract rag/traducao/work/artifact-gate-reviewed/contract.json \
  --trusted-contract-sha256 DIGEST_CONFIAVEL_CONGELADO \
  --source rag/traducao/work/artifact-gate-reviewed/source.pdf \
  --target rag/traducao/work/artifact-gate-reviewed/reference.pdf \
  --output rag/traducao/work/artifact-gate-reviewed/nova-conferencia.json
```

Código0: obrigações de identidade passaram; código2: bloqueio calculado;
código3: entrada/execução/saída inválida, sem aprovação ou relatório sintético. Nenhum código
aprova tradução. Parecer LLM não é entrada do gate e não pode sobrescrever PASS.
A cobertura de todas as páginas da fonte depende do contrato confiável; este
protótipo exige cobertura de todas as páginas do alvo. A lacuna do scorer anterior quanto à verdade de reason permanece nele; este
mecanismo remove a dependência da justificativa **nas obrigações implementadas**.

## Limites e maturidade

Não verificamos segurança do arquivo PDF, JavaScript/anexos/ações, nem aparência
em todo visualizador/zoom. O resultado declara `pdf_file_safety_verified=false`.
Igualdade estática Poppler a144dpi pode ignorar outros recursos do documento.
Hash dos executáveis não pina bibliotecas, fontconfig e fontes: repetibilidade
observada vale neste ambiente; congelar imagem/dependências é próximo requisito.
Uma referência incorreta/encoberta continuará incorreta mesmo com igualdade.
Sem referência confiável, o protótipo não pode criar sua própria prova semântica.

Avanço: passamos do desenho a um gate experimental executável para identidade
textual/visual e recusa explícita de prova ausente. Continua **protótipo avançado**,
sem aprovação autônoma do livro, sem gate lógico de prosa, sem scene graph para
reflow, sem integração em produção e sem avaliação independente reservada.
Próximos passos: contrato confiável bilíngue para regiões críticas, imagem de
render fixada integralmente, representação lógica delimitada e cena verificável
que permita reflow, antes de integração autorizada ao ponto de aprovação.

## Evolução posterior: perfis autorizados e estresse98

O [loop com protocolo congelado](STRESS-META-98.md) adicionou profiles-v2,
interseção global e revalidação de relatórios/tipos JSON. V1 mantém identidade
exata e pode bloquear reflow; v2 aceita somente alternativas pré-autorizadas.
Os resultados32casos acima são históricos, não porcentagem de maturidade geral.
Ver a nova avaliação, suas contagens e intervalos antes de interpretar a meta.
