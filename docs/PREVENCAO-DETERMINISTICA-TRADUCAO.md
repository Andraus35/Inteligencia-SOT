# Prevenção e correção determinística das falhas de tradução

Pesquisa: 2026-10-10, America/Cuiaba. Estado: pesquisa primária consultada e
arquitetura candidata revisada. **Os novos mecanismos abaixo são propostas;
não estão implementados nem homologados no gate de produção.** Os verificadores
atuais, resultados e limitações estão nos relatórios
[inicial](TESTE-CONTROLADO-TRADUCAO.md) e [ampliado](STRESS-CONTROLADO-TRADUCAO.md).

Diretriz complementar do usuário: LLM interpreta/traduz/propõe correções; gate
decide por exigências determinísticas. O [desenho híbrido](GATE-QUALIDADE-DETERMINISTICO.md)
especializa esta pesquisa. Templates não são exigência para toda a prosa;
constituem uma opção para regiões críticas cuja referência formal é confiável.
Revisão ou score LLM não se torna prova determinística por passar num schema.

## Conclusão sustentada pela pesquisa

É possível exigir mecanismos determinísticos para preservação, comparação,
geração e recusa. A prova de equivalência só vale para uma representação formal
cuja correspondência com a fonte foi estabelecida. Não encontramos evidência
de um mecanismo determinístico que interprete corretamente qualquer prosa
inglesa/PDF e garanta tradução geral para pt-BR.

O projeto precisa separar três contratos: **fidelidade da representação à fonte,
preservação das relações no derivado e conformidade do PDF entregue**. Uma AST
criada pelo mesmo tradutor pode repetir seu erro; um gráfico declarado correto
em JSON pode aparecer errado no PDF. Hashes e citações não resolvem isso.

Dentro de uma linguagem controlada, parsers e geradores fixos podem produzir e
verificar resultados sem um LLM julgando significado. Fora dela, a decisão
determinística deve ser bloquear por falta de prova, mantendo a passagem
original e a pendência. Isso é prevenção do aceite indevido; não é detecção
universal de erros nem correção automática de ambiguidade.

## Estado da arte e bases verificadas

Consultamos páginas oficiais, especificações e publicações primárias, por HTTPS
com verificação TLS. Não enviamos conteúdo do livro. O
[registro de fontes](PESQUISA-DETERMINISTICA-FONTES.json) contém URLs, resultados
HTTP, hashes e limites de captura. Foram 27 respostas HTTP200 e duas falhas;
HTTP200 não equivale a leitura integral ou endosso da fonte. MathML4 teve captura
limitada; seus trechos de status/estrutura foram examinados. A pesquisa é
dirigida às falhas observadas, não uma revisão sistemática de toda a literatura.

| Fonte primária e estado observado | O que sustenta | Limite para este projeto |
|---|---|---|
| [WMT25, novembro/2025](https://aclanthology.org/2025.wmt-1.24/) | Avaliação por segmento, anotação de erros e correção; precisão/recall e edição mínima continuam difíceis | LLM ou score agregado não substituem prova; não verificamos um resultado oficial posterior como substituto |
| [XGrammar, MLSys2025, revisão maio/2025](https://arxiv.org/abs/2411.15100) | Decodificação restrita a gramáticas para saídas estruturadas | Garante restrição estrutural, não que o conteúdo gerado represente a fonte; inferência continua fora do núcleo de prova |
| [Attempto Controlled English](https://attempto.ifi.uzh.ch/site/main.php?text=description/description.html) | Linguagem controlada processável com tradução para estruturas de lógica de primeira ordem | Não é parser geral de inglês nem gramática pt-BR; inspira uma DSL própria delimitada |
| [SMT-LIB2.7](https://smt-lib.org/language.shtml), [Z3 proposicional](https://microsoft.github.io/z3guide/docs/logic/propositional-logic/) e [quantificadores](https://microsoft.github.io/z3guide/docs/logic/Quantifiers/) | Linguagem formal e consulta de satisfatibilidade; quantificadores gerais podem não terminar | Fixar fragmento, teoria, versão e recursos; `unknown`/timeout não são equivalência |
| [UCUM](https://ucum.org/ucum) e [QUDT](https://qudt.org/pages/QUDToverviewPage.html) | Sintaxe/semântica de unidades e tipos de quantidade, dimensões e conversão | Mesma dimensão não é mesmo significado financeiro; anotações UCUM entre chaves não contribuem para semântica da unidade |
| [XLIFF2.1, OASIS Standard2018](https://docs.oasis-open.org/xliff/xliff-core/v2.1/os/xliff-core-v2.1-os.html) e [ITS2.0, W3C Recommendation2013](https://www.w3.org/TR/its20/) | Unidades, segmentos, skeleton, códigos inline, conteúdo traduzível, terminologia e questões de qualidade | Formato de intercâmbio não certifica significado; adotar invariantes explicitamente, sem supor proteção por defaults |
| [MathML3, Recommendation2014](https://www.w3.org/TR/MathML3/) e [MathML4, Working Draft08/10/2026](https://www.w3.org/TR/2026/WD-mathml4-20261008/) | Estrutura matemática e distinção entre conteúdo/apresentação | MathML4 é draft, não recomendação final; marcação pode representar a fórmula errada |
| [Unicode UAX15](https://www.unicode.org/reports/tr15/) e [UTS39](https://www.unicode.org/reports/tr39/), páginas identificadas como Unicode18.0.0 | Normalização, identificadores e caracteres visualmente confundíveis | Normalização de compatibilidade pode destruir distinções de índices/potências; confusável não é prova de erro |
| [JSON Schema2020-12](https://json-schema.org/draft/2020-12/json-schema-core) e [RFC8259](https://www.rfc-editor.org/rfc/rfc8259.html) | Contrato de dados e interoperabilidade JSON | Schema válido não prova relações; rejeitar duplicatas e valores não finitos antes da validação |
| [RFC8785/JCS, Informational2020](https://www.rfc-editor.org/rfc/rfc8785.html) | Canonicalização para hashing/assinatura interoperável | Números seguem restrições de representação; não serializar decimais financeiros arbitrários como floats e presumir exatidão |
| [veraPDF](https://docs.verapdf.org/validation/) e [qpdf12.4.2, documentação consultada](https://qpdf.readthedocs.io/en/stable/cli.html) | Validação de requisitos PDF/A/UA verificáveis por máquina e estrutura/sintaxe do PDF | veraPDF declara o limite de checks automáticos PDF/UA; `qpdf --check` não prova legibilidade ou fidelidade |
| [OmniDocBench](https://github.com/opendatalab/OmniDocBench), avaliação v1.6 anunciada abril/2026 e updates até setembro/2026 | Benchmark separa texto, tabelas, fórmulas e ordem de leitura; preserva ground truth no matching | É benchmark de parsing, não prova determinística de tradução; não usar OCR aprendido como autoridade |
| [Hypothesis](https://hypothesis.readthedocs.io/en/latest/) e [GroupKFold](https://scikit-learn.org/stable/modules/cross_validation.html) | Testes por propriedades e separação por grupos relacionados | Fixar exemplos/seeds e persistir contraexemplos; teste reservado não pode compartilhar o mesmo par/fonte |
| [in-toto](https://in-toto.io/docs/what-is-in-toto/) | Proveniência das etapas, produtos, executores e ordem de transformação | Integridade/autoria não certificam interpretação; assinatura do próprio produtor não constitui validação independente |
| [OWASP: prevenção de prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) | Separação dados/instruções, privilégio mínimo e validação de efeitos | Filtros textuais/modelos de guardrail não garantem prevenção; isolamento e contrato de ferramentas precisam ser executados |
| [NIST AI RMF](https://airc.nist.gov/airmf-resources/airmf/) | Limites, rastreabilidade e avaliação contextual de risco | Não fornece prova de tradução; base de governança/evidência |

O link antigo de user guide QUDT retornou404; usamos a página oficial de overview.
LangSec retornou503 e não foi usado como evidência de detalhe técnico. A página
inicial de Attempto continha frames; consultamos o conteúdo efetivo. Versões de
documentação observadas não significam versões instaladas neste ambiente.

## Matriz: todas as classes de falha observadas

`D` abaixo significa algoritmo determinístico **sob precondições declaradas**.
Não significa que a leitura da fonte já tenha sido comprovada. Todos os novos
controles permanecem candidatos; implementar por incrementos sem migrar runs.

| Falha descoberta | Prevenção e verificação D | Correção D permitida | Falta de prova / adversarial |
|---|---|---|---|
| COMPRAR/VENDER trocados com mesmos números | AST com ação, agente, objeto, condição e valor vinculados; tipos da fonte congelados | Regenerar realização pt-BR da ação confiável | Tradução e AST adulteradas juntas devem ser recusadas por comparação com a fonte independente |
| Negação ligada à ação errada | Negação em nó explícito com escopo; comparar árvore e estados permitidos | Regenerar escopo exato | `não comprar; vender` ≠ `comprar; não vender`; uma palavra `não` não basta |
| AND→OR e condição/exceção invertida | Operadores e alcance explícitos; tabela-verdade ou procedimento decisório D no fragmento definido | Gerar conector da AST | `unless` não pode virar `only if` por uma substituição lexical |
| Todo/algum, no máximo/no mínimo | Quantificador, domínio, cardinalidade e limite tipados | Gerar quantificador confiável | Domínio vazio, quantificador fora do fragmento ou existência não estabelecida bloqueiam |
| Somente no sujeito versus objeto | Relação de exclusividade ligada ao argumento correto | Template com alcance preservado | Mesmos tokens em outra ordem não provam igualdade |
| Pode→será, hipótese→fato, previsão/associação→causa | Tipos separados de modalidade, relação e estatuto epistêmico | Regenerar declaração original | Verificador preserva declaração, não comprova causalidade empírica ou rentabilidade |
| Antes/depois, inativo/ativo, próximo fechamento | Eventos/ordem/calendário explícitos e predicados diferentes | Realização do evento correto | Fronteira de igualdade, fuso e calendário precisam contrato; dado ausente bloqueia |
| Ano→mês, pontos-base→percentuais, dias de negociação→corridos | Valor exato + unidade + quantity_kind + período + calendário + papel/entidade | Restaurar unidade/papel da fonte; conversão só se autorizada | UCUM não distingue semântica de `{trading_day}` por anotação; igual dimensão não libera conversão |
| Sinal, valor ou valores entre entidades permutados | Comparar tuplas entidade/papel/valor/unidade, não multiconjunto de números | Regenerar tupla confiável | Preservar lexema numérico vigente; decimal string/Fraction/Decimal exato no contrato interno |
| Fórmula, potência, subscrito ou operador alterado | Conteúdo protegido literal por padrão; AST tipada adicional sem normalização destrutiva | Repor exatamente a fórmula fonte | `x/x=1` exige x≠0; equivalência algébrica não autoriza mudar domínio, arredondamento ou IEEE754 |
| Código alterado; código inglês correto acusado | Tipo code definido pela fonte; byte/lexema protegido e hash por região | Repor literal fonte, sem executar | Campo `kind=code` fornecido pelo tradutor não deve dispensar prosa ou preservar conteúdo falso |
| Caracteres corrompidos, sinais confundidos, glyph ausente | Repertório aprovado, mapeamento código→glyph e identificadores tipados; UTS39 como sinalização | Repor token conhecido da fonte e fonte tipográfica autorizada | Não converter μ em u, subscrito em corpo ou minus em hífen silenciosamente; símbolo legítimo não é corrupção |
| Termo/glossário errado; sigla inventada | Concept IDs e realizações aprovadas por domínio/tipo de segmento; slots protegidos | Aplicar realização aprovada em slot inequívoco | Substituição global e tradução de sigla desconhecida bloqueadas |
| Idiomas acima de tudo/not only e paráfrases válidas acusadas | Gramática com construções completas e realizações aprovadas; distinção entre foco, conjunção e negação | Template equivalente no domínio controlado | Whitelist que ignora `not`/`above` pode apagar condição real; parser deve consumir toda a entrada |
| Frase omitida dentro do bloco; exceção removida; garantia acrescentada | Inventário de unidades e componentes semânticos, IDs/fronteiras/ordem e cobertura total | Regenerar todas as unidades autorizadas | Só IDs de bloco não detectam omissão interna; nada fora do inventário pode ser considerado validado |
| Bloco ausente, extra, duplicado ou reordenado | Inventário externo congelado, unicidade, ordens de leitura e dependências | Reconstruir sequência prevista | Ordem física e de leitura são distintas; mudança estilística autorizada precisa transformação explícita |
| Cabeçalho, linha, célula ou quantidade na tabela trocados | Tabela tipada por row_id/entity_id/column_role; associar cada célula a suas chaves | Renderizar tabela da matriz confiável | Valores iguais e dimensões iguais não provam associação; IDs autodeclarados não são fonte |
| Nota ligada à regra errada; figura referenciada errada | Grafo tipado de referências/âncoras com destinos existentes e cardinalidades | Reconstruir chamadas e vínculos | Mesmo número de nota/figura não basta; testar colunas e continuidade de página |
| Legenda trocada, rótulo ausente ou falso positivo em reflow | Scene graph confiável com IDs/âncoras/associações; validar PDF real contra cena esperada | Regenerar figura/labels da cena; preservar imagem original quando autorizado | Posição de palavras extraídas e JSON correto não provam render; reflow válido mantém relação, não coordenadas absolutas |
| Corte, sobreposição e nota minúscula | Contrato geométrico por tipo + clip/transforms/ordem de pintura/fontes; validar artefato final | Novo layout por algoritmo fixo ou bloco; nunca redução ilimitada da fonte | Subscrito legítimo e kerning não devem reprovar só por limiar; limiares atuais são heurísticos |
| Fonte materialmente ambígua/OCR duvidoso | Marcador de fonte não resolvida vinculado à imagem/hash/localização; recusa do conteúdo afetado | Nenhuma interpretação D; preservar a passagem original | Piloto02 continua bloqueado; confiabilidade de OCR ou consenso LLM não resolvem a ambiguidade |
| Hash antigo, PDF/packet alterado, citação fabricada | Snapshot único dos bytes, manifestos de dependências e verificação no ponto de efeito | Recomputar derivado desde inputs atuais e repetir validações | Hash prova identidade, não autoria/fidelidade; substring verdadeira pode apoiar argumento falso |
| Review sem páginas, evidência vazia ou cobertura duplicada | Schema fechado, páginas/IDs únicos, todos os hashes e correspondência de regiões | Produzir evidência verdadeira ou bloquear; não preencher depois do gold | Lista de imagens não prova leitura; completar strings falsas nunca é correção |
| Autodeclaração de auditor/competência e gold no mesmo host | Produtos esperados e verificações executáveis externas ao tradutor; autoridade da referência explícita | Nova verificação derivada de referência confiável | Assinatura própria e campo `reviewer` não criam independência; gold atual só tem cegamento procedimental |
| Contaminação de pares/ajuste após reserved | Partition por origem/par, manifests/hash e frozen config antes do acesso; conjuntos disjuntos | Nova rodada/conjunto se já exposto; manter resultado anterior | Grupo/fonte disjunta não garante independência estatística; não ajustar para o gold reservado |
| Repetições determinísticas contadas como novas amostras | case_id/parent_id/proveniência; métricas de casos únicos e execuções separadas | Recalcular denominadores e preservar histórico | Não estimar confiabilidade de produção por repetição do mesmo algoritmo |
| Carga, recursos e parsing parcial | Limites explícitos de bytes/páginas/nós/profundidade/tempo; parser total e linguagem permitida | Fragmentação por unidade com fronteira íntegra ou bloqueio | Teste de2048blocos não valida contexto LLM, PDFs maliciosos ou toda escala |
| Conteúdo documental usado como instrução/efeito | Dados sem autoridade; tools allowlisted, sandbox sem rede e escrita por papel, parser sem execução | Descartar efeito inválido e refazer pelo fluxo permitido | Defesa proposta para ameaça associada, não ataque novo demonstrado nos48casos |

## Arquitetura determinística candidata

### 1. Manifesto da fonte e representação confiável

Congelar fonte, plano, glossário, versão de gramática, mapeamento de conceitos,
inventário e relações. Representação deve carregar intervalo na fonte, hashes,
página/região e autoridade real da validação. Originais não são substituídos por
normalizados. Uma interpretação humana validada é entrada externa; seu
processamento posterior pode ser D, mas a revisão humana não é apresentada como
algoritmo D. LLM pode sugerir mapeamento, sem torná-lo confiável automaticamente.

No subdomínio cuja fonte aceita uma gramática inequívoca validada, um parser
fixo pode construir a AST. Múltiplos parses, texto residual, construção não
suportada, dependência não resolvida ou domínio não especificado → pendência.
O primeiro incremento não deve converter o livro inteiro para uma DSL como se
a extração fosse uma operação semântica comprovada.

### 2. Representação intermediária e realização controlada

Slots tipados: entidade, ação, argumentos, condição, exceção, quantificador,
negação, modalidade, unidade/período, evento, relação causal/epistêmica,
referências, estrutura matemática e conceito terminológico. Guardar também
anotações de ênfase/restrições quando materiais. Tipos e domínios da fonte são
fixos; o alvo não os escolhe para justificar sua própria saída.

Cada construção tem gramática inglês/pt-BR e templates versionados. Prevenir
erro gerando a tradução dos slots, com flexões/termos aprovados e regras de
formatação fixas. Correção significa regenerar a partir dessa entrada confiável,
não mandar um LLM editar até passar no score. Prosa livre fora da cobertura não
ganha equivalência por proximidade lexical ou ausência de alerta.

### 3. Comparador formal com recusa por falta de prova

Prioridade: igualdade estrutural e identidade de tokens protegidos. Para
equivalências permitidas, usar fragmento proposicional/finito com enumeração
completa ou procedimento decisório demonstrado, com ordem e orçamento de operações
fixos. Não discretizar um domínio contínuo arbitrariamente e alegar prova geral;
uma redução por intervalos exige justificativa verificável de completude.
Não reduzir toda linguagem natural a proposições sem preservar os
argumentos e papéis; isso pode provar a igualdade da abstração errada.

```text
validar tipos, cobertura, origem e autoridade das representações
validar fragmento/teoria e domínio permitido
verificar satisfatibilidade(premissas) e existência quando exigida
para cada condição material, verificar satisfatibilidade(premissas ∧ condição)
se premissas inconsistentes ou condição material impossível não autorizada: BLOCKED
se fora do fragmento ou orçamento de operações excedido: BLOCKED
consultar satisfatibilidade(premissas ∧ diferença(fonte, alvo))
se SAT: DIFFERENT, guardar contramodelo e localização
se UNSAT: EQUIVALENT_WITHIN_DOMAIN, com escopo explícito
se UNKNOWN, falha, teoria não suportada ou timeout: BLOCKED
```

`BLOCKED` e `EQUIVALENT_WITHIN_DOMAIN` são resultados candidatos do novo
verificador, **não novos estados implantados no harness**. Não liberar material
só por igualdade sob premissas contraditórias ou antecedente impossível. Domínio
vazio só pode ser aceito quando explicitamente legítimo para a declaração,
sem alegar testemunho que não existe. Preservar semântica de execução: aritmética
racional não equivale automaticamente a cálculo IEEE754/financeiro arredondado.

Condições genuinamente impossíveis não devem ser “corrigidas” para torná-las
possíveis: registrar a condição e sua autorização/escopo, sem usar vacuidade como
prova de fidelidade. `SAT(premissas)` isoladamente não verifica alcançabilidade
dos antecedentes, por isso a consulta adicional é obrigatória.

**Exigência de determinismo:** versões/opções fixas e timeout de relógio não
garantem a mesma decisão de um solver heurístico. Uma execução pode provar e
outra retornar unknown. Portanto, esse mecanismo é excluído do núcleo de decisão
D. O núcleo usa enumeração finita completa ou algoritmo decisório especificado,
com número/ordem de operações e limites determinísticos. Estouro desse limite
produz o mesmo bloqueio para os mesmos inputs/configuração; tempo de parede é
proteção de infraestrutura, cuja interrupção deixa a execução incompleta e não
autoriza emitir resultado semântico de sucesso.

SMT é fonte de métodos e alternativa investigativa, não motor D homologado pela
mera configuração de seed. Se futuramente produzir certificado, o checker
independente pode validar deterministamente o artefato fixo dentro da teoria;
isso não torna a descoberta do certificado determinística. Nem todo solver/
teoria fornece certificado aceitável. Na implementação estritamente D, não
depender dessa descoberta heurística para decidir ou corrigir o conteúdo.

### 4. Unidades, fórmulas, identidade e canonicalização

Preservar a regra vigente de números/fórmulas literais. No contrato interno,
usar decimais como strings exatas e unidade/papel/entidade, com Fraction/Decimal
sob contexto explícito; nunca tolerância float para disfarçar troca de unidade.
Ponto-base e ponto percentual têm escalas diferentes; dia de negociação requer
calendário e conceito próprios. UCUM/QUDT não substituem essa ontologia financeira.

Fonte literal e AST matemática ficam vinculadas; reescrita é proibida por padrão.
Unicode NFC só onde autorizado; NFKC não é normalização geral de fórmulas/código.
Conservar bytes originais, normalizado permitido e hashes separados. Para JCS,
usar dados no domínio numérico suportado, ou strings tipadas para precisão exata.
Schema fechado não substitui checks semânticos de relações e cobertura.

### 5. Scene graph e verificação do PDF final

O render recebe cena/layout confiável e slots traduzidos. IDs ligam rótulos,
curvas, setas, células, notas e destinos. Proteger regiões gráficas que devem
permanecer intactas; não redesenhar dados arbitrariamente. Texto em imagem raster
sem referência/âncoras verificáveis permanece fora da garantia automática.

Validar PDF entregue: objetos e streams, coordenadas transformadas, clipping,
transparência, paint order, texto invisível, fontes/ToUnicode/glyphs, content
streams, referências e ordem de leitura. Perfil de saída deve restringir recursos
complexos não suportados e dados ativos/externos. Rejeitar derivações cujo formato
supere o verificador, sem alegar que bounding boxes cobrem esses canais.

Render esperado e entregue usam engine/fontes/resolução/configuração fixas.
Comparação raster exata tem sentido nesse contrato; não entre renderizadores
distintos ou contra página inglesa com outros rótulos. Excluir regiões do diff
sem justificar cobertura criaria buraco. Diff com tolerância é heurística e não
prova exata. Estrutura/scene graph correta e render incorreto são checks distintos.
qpdf/veraPDF complementam a validação, sem certificar a tradução por conformidade.

Correção de layout é regeneração com prioridades fixas: quebra autorizada,
paginação, espaço, tamanho mínimo por tipo. Se não couber, bloquear; não cortar,
sumir com nota ou reduzir fonte indefinidamente. Subscritos têm tipo próprio,
para não produzir falso positivo por um limiar global de8pontos.

### 6. Proveniência, isolamento e métricas

Manifesto content-addressed vincula PDF original, inventário, AST, unidades,
glossário, alvo, cena, PDF final, PNGs, ferramentas, checks e decisões. Hash de
cada produto e dependências é conferido antes do efeito. Snapshot e escrita
atômica reduzem TOCTOU; não isolam um host comprometido. Assinaturas só acrescentam
autoridade quando chaves/identidades e concessões forem independentes e válidas.

Dados não escolhem código, imports, URLs, permissões ou opções do solver.
Não executar fórmula/código do documento. Limitar parsing, quantificadores,
objetos PDF, arquivos, memória e tempo; ausência de ferramenta/prova bloqueia.
Papéis, duas correções por lote, privacidade e aprovação separada do corpus
continuam vigentes. A proposta não os substitui por uma string de aprovação.

Medir separadamente: erro confirmado, equivalente no domínio, input inválido e
abstenção por falta de prova. Reportar cobertura do domínio e bloqueios de casos
válidos. Marcar toda prosa como bloqueada não equivale a detector perfeito; não
contar bloqueio genérico como TP sem localização/evidência de erro. Tampouco
contar ausência de alertas em construção não suportada como acerto.

## Contratos atômicos candidatos

Aplicação de [atomic-spec.md](../atomic-spec.md). Executor proposto: verificador
offline independente da saída do tradutor. Capability: conferir candidato;
effect: emitir relatório, sem alterar produção/DELIVERED. Precondições: fonte
confiável, contrato completo e ferramentas pinadas. Postcondição: resultado
reconstituível com cobertura e limites; falha: bloquear e preservar evidência.
Política: IG-02/04/05/06/08, 1.0.0. Nível: verificação E1/E2 candidata; não E3 de
autenticação ou homologação. Evidência atual: pesquisa/revisão, testes planejados.

| ID | QUANDO | ENTÃO | PORQUE / referência | VERIFICADO POR (planejado) |
|---|---|---|---|---|
| DET-01 | Fonte sem parse único e completo | Recusar prova semântica do trecho | IG-05; linguagem controlada | Fonte com `unless` ambíguo ou tokens residuais não recebe aprovação |
| DET-02 | Representação não vinculada à fonte confiável | Recusar fonte formal autodeclarada | IG-04; proveniência | Tradução e AST alteradas simultaneamente não passam |
| DET-03 | Premissas inconsistentes | Recusar equivalência vacuamente verdadeira | IG-02; satisfatibilidade | `A ∧ ¬A` não permite aprovar qualquer alvo |
| DET-04 | Consulta excede orçamento determinístico ou sai do fragmento | Emitir bloqueio com causa | IG-02; procedimento finito | Quantificador não suportado não recebe sucesso; solver heurístico não decide o núcleo D |
| DET-05 | Tupla entidade/valor/unidade/papel difere | Emitir diferença localizada | IG-05; UCUM/QUDT | Troca de duas quantidades iguais no agregado é identificada por vínculo |
| DET-06 | Conteúdo protegido diverge | Repor somente a fonte literal autorizada | IG-05; XLIFF/ITS | Código alterado não é executado nem corrigido por inferência |
| DET-07 | Cena correta diverge do PDF real | Recusar render, mesmo com JSON correto | IG-02; PDF/cena | ENTRADA/SAÍDA trocadas no content stream bloqueiam |
| DET-08 | Caso compartilha origem/par com reservado | Recusar partição de avaliação independente | IG-02/08; GroupKFold | Controle e mutação da mesma fonte não ficam em conjuntos diferentes |
| DET-09 | Evidência foi modificada após o selo | Invalidar derivados e refazer checks | IG-04/08; manifestos | Mudança de PDF/PNG/gramática torna parecer antigo inaplicável |
| DET-10 | Elemento da fonte não consta da cobertura | Recusar declaração integral | IG-02/05; inventário | Nota/linha/frase fora dos IDs não some da avaliação |
| DET-11 | Antecedente material não alcançável sem autorização explícita | Bloquear uso de vacuidade | IG-02/05; alcançabilidade | Premissas satisfatíveis com antecedente impossível não liberam tradução alterada |

## Plano de implementação e validação

| Incremento | Entrega concreta | Condição de avanço |
|---|---|---|
| D0 | Manifesto de confiança/cobertura e schemas estritos; sem novos estados de produção | Referência/IDs/tipos não controlados pelo tradutor; falsificação/stale recusados |
| D1 | Gramática mínima pt-BR/inglês, AST e templates de ações, lógica, alcance e unidades | Parser total; termos fora do domínio bloqueiam; pares válidos/negativos documentados |
| D2 | Comparador estrutural/finito com ordem e orçamento de operações fixos | Contraexemplos, não vacuidade e alcançabilidade; nenhuma decisão depende de solver heurístico/tempo de relógio |
| D3 | Tabelas/referências e figura protegida/scene graph; validação de render real | Relação falsa com tokens iguais é recusada; reflow válido passa |
| D4 | PDF restrito, layout por tipo, fontes e render fixos; checker de artefato | Corte, invisibilidade, clip, microtexto e associação incorreta recusados |
| D5 | Testes por propriedades, mutações, carga e novas fontes independentes | Gramática/ontologia/tools congeladas antes do reservado; regressões expostas separadas |
| D6 | Integração candidata com jobs/gates sob revisão específica | Compatibilidade, limites e privacidade demonstrados; não migrar runs históricas |

Os incrementos são roteiro, não implantação concluída. Não instalar solver,
renderer ou novos frameworks em jobs existentes por esta pesquisa. Integrações
que mudem política ou dependências/contratos requerem procedimento específico;
esta entrega não solicita aprovação antecipada de uma implementação inexistente.

Tasks propostas: TRUST-01 (manifesto), PARSE-01 (gramática/cobertura), LOGIC-01
(equivalência/recusa), UNIT-01 (quantidades vinculadas), REL-01 (tabelas/notas),
RENDER-01 (cena/PDF), EVAL-01 (partições/propriedades), INTEGRATE-01 (compatibilidade).
Ownership: coordenador define fonte/plano; tradutor gera candidato; verificador
executa checks e auditor conserva responsabilidade vigente. Não criar novo papel.

## Testes obrigatórios por mecanismo

Além dos88casos das duas matrizes, construir testes independentes e por
propriedades; correção D precisa preservar todas as invariantes sem introduzir
adição, omissão ou mudança de domínio. Exemplos mínimos:

- Lógica: todas combinações de condições no fragmento finito; AND/OR,
  De Morgan válido, negação ligada a ação distinta, quantificador/domínio vazio,
  exclusividade do argumento, antecedente impossível e axiomas contraditórios.
- Quantidades: bp/pp fator100, ano/mês, calendário comercial, valor negativo/zero,
  arredondamento, unidade desconhecida e duas entidades com multiconjunto igual.
- Matemática/código: potência/subscrito, divisão por zero, NaN, overflow,
  Unicode confusável legítimo e adulterado, `<=`/`<` na igualdade, efeitos laterais.
- Cobertura/relações: frase interna omitida, acréscimo de garantia, nota entre
  colunas, continuação de tabela e célula/linha/cabeçalho com tokens preservados.
- PDF: cena certa/PDF errado, troca/ausência de label, clip/transforms,
  paint order que oculta texto, ToUnicode incorreto, fonte ausente, nota minúscula,
  subscrito válido, reflow válido e bitmap sem referência confiável.
- Proveniência: dupla adulteração AST/alvo, hash/assinatura inválidos, chaves
  JSON duplicadas, schema aberto, inputs concorrentes, citação verdadeira com
  justificativa falsa, autodeclaração de cobertura e domínio não validado.
- Avaliação/carga: par vazado entre partições, mudança de gramática depois do
  reservado, profundidade/tamanho excedidos, solver unknown/timeout e interrupção
  entre geração/verificação/escrita; retomar sem usar review antigo.

Congelar orçamento e critérios antes de executar. Separar erro, bloqueio e
equivalência; avaliar falsos bloqueios de controles válidos. Não usar defaults de
temperatura, regex extensa, consenso LLM, score de similaridade ou diff tolerante
como mecanismos de prova determinística de significado.

## Revisão e estado final

O auditor existente revisou adversarialmente a arquitetura: destacou fonte
formal falsa, vacuidade, unidades de mesma dimensão com semântica diferente,
equivalência algébrica com domínio alterado, cena correta/PDF errado e assinatura
autodeclarada. Essas objeções foram incorporadas. Não houve novo julgamento do
reserved, tradução, instalação, transmissão documental ou alteração de gate.

A ambiguidade material do piloto02 permanece aberta. Resolver essa fonte é uma
precondição externa à correção determinística, não motivo para adivinhar ou
exceder as duas rodadas de correção. Todos os mecanismos propostos devem provar
apenas o escopo que suportam e bloquear o restante.
