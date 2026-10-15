# LLM inteligente com gate de qualidade determinístico

Diretriz do usuário: “deixar o llm fazer o que ele tem de melhor em sua
inteligencia e validar o gate com exigencias de qualidade deterministicas”.
Data: 2026-10-10, America/Cuiaba. Estado: arquitetura candidata, não integrada
ao gate de produção. Base: [pesquisa e matriz completa](PREVENCAO-DETERMINISTICA-TRADUCAO.md).
Especializa o desenho anterior: **o LLM não precisa traduzir toda a prosa por
templates; a decisão do gate não depende de nota ou voto de outro LLM.**

## Separação de responsabilidades

O LLM usa contexto para interpretar, traduzir pt-BR natural, explicar termos,
propor alinhamentos, apontar ambiguidades e corrigir problemas. Sua liberdade
não inclui modificar a fonte, glossário/contrato congelados, inventário, orçamento,
gravidade das exigências ou critérios para aprovar a própria saída.

O gate executa verificadores fixos sobre inputs congelados e candidato atual.
Calcula o que pode calcular, exige evidência independente verificável para
obrigações formais e bloqueia quando uma exigência obrigatória fica sem prova.
Revisor LLM pode produzir suspeitas ou sugestões, mas seu campo `passed=true`,
score, autodeclaração de leitura e explicação convincente não são prova D.

As entradas de referência semântica precisam ter origem confiável. Uma AST
proposta pelo LLM é candidata até ser estabelecida sua correspondência com a
fonte. A partir de uma referência formal validada, verificar a equivalência pode
ser D. Esse passo não transforma a interpretação humana/LLM inicial em processo D.

## Contrato de qualidade antes da tradução

Congelar `source_contract` com fonte/hash, inventário, glossário, IDs de relações,
elementos protegidos, regiões, pressupostos e domínios, requisitos por tipo e
autoridade das referências. Cada exigência tem:

```text
requirement_id, source_location, expected_reference, reference_authority,
validator_id/version/hash, mandatory, supported_domain,
expected_result, coverage_rule, operation_budget, acceptance_basis
```

O LLM fornece candidato e evidências propostas. O gate confere referências e
calcula a decisão. Valores ausentes ou desconhecidos não assumem um default
que libera material. Não deixar o produtor declarar um trecho como “não crítico”
ou “código” para escapar da verificação de uma obrigação da fonte.

`acceptance_basis` é congelado por requisito: `deterministic_proof` ou
`authorized_external_decision`. No primeiro, o checker prova somente o domínio
declarado; falta de prova bloqueia. No segundo, o checker valida decisão externa
competente, identidade/autoridade concedida, escopo e vínculo aos hashes atuais;
não prova seu conteúdo semântico. Campo `reviewer`, assinatura do próprio
produtor ou parecer de outro LLM não concedem essa autoridade automaticamente.
Esse fundamento não cria exceção para números, cobertura ou outras exigências
objetivas da política vigente. Não mudar o fundamento após ver o candidato para
contornar uma falha; mudança exige novo contrato/versão e autoridade aplicável.

## Exigências verificáveis

| Exigência | Verificação D | Consequência da divergência ou falta de prova |
|---|---|---|
| Integridade/proveniência | Hashes e snapshots de fonte, plano, candidato, PDF/PNG, ferramentas e referência | Bloquear input stale/inconsistente; invalidar parecer do bundle antigo |
| Cobertura | IDs/ordens e componentes internos, notas/células/formulas/referências previstos | Bloquear lacuna, extra ou duplicata; não aprovar só porque a contagem de blocos coincide |
| Valores e conteúdo protegido | Número literal e vínculo entidade/papel/unidade; código/fórmula/slots protegidos | Bloquear troca/perda; repor somente a referência autorizada |
| Terminologia | Conceito e realização aprovada no tipo de segmento e contexto definidos | Bloquear violação; evitar substituição global ou tradução de sigla desconhecida |
| Relações críticas | AST fonte confiável e alvo estabelecido no fragmento suportado; igualdade/procedimento finito | Bloquear ação, alcance, modalidade, exceção, unidade ou condição divergente; AST autodeclarada não basta |
| Representação da tradução real | Vínculo entre frase/slot entregue e representação verificada | Bloquear se a prova é de um JSON correto acompanhado de prosa diferente |
| Tabelas/notas/figuras | Chaves e relações esperadas, resolvidas no artefato efetivamente entregue | Bloquear associação falsa mesmo com mesmos números/tokens |
| PDF final | Perfil de saída, fontes/glyphs, layout por tipo e cena/render contra referência | Bloquear corte, ausência, sobreposição indevida, fonte abaixo do contrato e label incorreto |
| Evidência | Schema fechado, origens/hashes, citações/âncoras e cobertura verificável | Bloquear fabricação, falta ou autodeclaração sem produto verificável |
| Fonte incerta | Pendência externa vinculada à localização e bundle | Bloquear obrigação afetada; LLM não decide por inferência que a fonte deixou de ser ambígua |
| Recursos/domínio | Limites de operações e linguagem suportada definidos antes do candidato | Bloquear fora do domínio/budget; interrupção não gera aprovação |
| Correções/histórico | Novo hash, checks atuais e limite de duas rodadas vigente | Revalidar novo candidato; esgotamento mantém bloqueio e histórico |

Para prosa livre, substring, regex, similaridade, temperatura0 ou conteúdo de
uma explicação não comprovam sentido. Onde uma exigência semântica obrigatória
não possa ser D, ela deve permanecer pendente até haver referência/realização
verificável ou a revisão competente exigida pela política vigente. Nesse último
caso, o gate verifica a presença/autorização da decisão; não declara que provou
o significado por algoritmo. Registrar a diferença entre prova D e decisão externa.

Templates são opcionais para regiões críticas com representação confiável;
servem para garantir vínculo entre sentido formal e frase entregue. O LLM pode
escrever prosa livre nas demais regiões, dentro das obrigações estabelecidas.
Não permitir que comentário livre acrescente garantia, exceção ou instrução
material à regra protegida e escape da cobertura. Se não é possível verificar
essa fronteira, falta prova e não se declara validação integral.

## Algoritmo do gate candidato

```text
validar manifestos, tipos, origens e inputs completos
recusar candidato cujo contrato difere do congelado
para cada requisito obrigatório, em ordem fixa:
    se acceptance_basis=deterministic_proof:
        executar checker versionado com budget determinístico
    se acceptance_basis=authorized_external_decision:
        validar autorização, competência concedida, escopo e hashes da decisão
        registrar que PASS é do vínculo/autorização, não prova semântica
    conferir cobertura e vínculo da referência com a fonte e com a saída real
    guardar PASS, FAIL ou UNPROVEN e evidência calculada
se existe FAIL ou UNPROVEN obrigatório: BLOCKED
se a execução foi interrompida/incompleta: nenhum efeito de aprovação
se todos os obrigatórios PASS e decisões externas vigentes são válidas:
    CONSTRAINTS_PASSED, com escopo e limites explícitos
```

Esses resultados são candidatos, não estados novos do harness. A satisfação
das exigências mensuráveis não é certificação de fidelidade100% de prosa geral.
Conservar revisão crítica/humana e separação do corpus conforme política atual.

Algoritmo lógico usa enumeração finita/procedimento decisório especificado e
ordem/orçamento de operações fixos. Solver heurístico com seed e timeout não
garante decisão D; não compõe o núcleo proposto. Premissas inconsistentes,
antecedente material impossível não autorizado, domínio não especificado ou
abstração incompleta impedem uma prova válida.

## Correção com inteligência e controle

Gate devolve diagnóstico estruturado:

```text
requirement_id, location, failure_code, expected_reference,
observed_artifact, counterexample_or_difference, allowed_change_scope
```

O LLM recebe as diferenças e propõe nova tradução, preservando partes conformes.
O gate não acredita em “corrigi”; reexecuta os checks sobre o novo bundle.
Conteúdo literal protegido pode ser restaurado D; template/região crítica pode
ser regenerado D de referência confiável. Revisão de prosa pelo LLM continua
probabilística, submetida às obrigações determinísticas e decisões externas.

Não reparar fonte ambígua por voto ou consenso LLM. Não ampliar orçamento de
correções, mascarar falha como aviso nem alterar expectativa para aceitar a saída.
Correção de layout deve preservar componentes, relações e legibilidade; quando
não cabe, paginar/quebrar conforme contrato ou bloquear, sem suprimir conteúdo.

## Critérios de teste da arquitetura

1. Candidato fluente e semanticamente errado, com todos os números iguais:
   relações críticas verificáveis devem reprovar ou ficar UNPROVEN, nunca passar
   por nota de qualidade do LLM.
2. Candidato correto com paráfrase fora do parser: declarar domínio não coberto,
   medir bloqueio do caso válido e não contar isso como erro detectado.
3. AST/JSON corretos e frase/PDF errado: vínculo entre prova e entrega deve falhar.
4. Tradução e sua AST adulteradas simultaneamente: fonte confiável independente
   impede aprovação da dupla falsificação.
5. Campo `passed=true`, categoria/gravidade modificadas ou tipo `code` forjado:
   metadados do produtor não mudam exigência congelada.
6. Regra com premissas inconsistentes ou antecedente impossível: nenhum sucesso
   vacuamente verdadeiro sem autorização específica da condição.
7. Nota/figura omitida, rótulo invertido e reflow válido: falhas reais bloqueiam;
   reflow que preserva relação e contrato passa.
8. Nova versão de candidato, parser, fonte ou glossário: review antigo não libera;
   repetir validação de todas as dependências afetadas.
9. Ordem de execução, budget de operações e configuração iguais: resultado
   decisório reproduzível; timeout externo apenas interrompe, sem conceder efeito.
10. Ajuste depois de abrir reservado: não chamar a avaliação seguinte de cega;
    novos critérios exigem novo conjunto independente.

## Estado e próxima implementação

Hoje: preflight determinístico, cobertura/hash, identidade de elementos,
probes lexicais limitados, geometria textual e validação estrutural de reviews.
Não existe ainda o gate completo acima, parser semântico confiável, scene graph
vinculado à fonte ou verificador geral da prosa livre. O auditor LLM existente
continua revisão distinta, sem substituir essas faltas por seus18/18 no stress.

Próxima implementação proposta: manifesto de exigências confiáveis e relatório
por requisito; depois vínculos quantitativos/relacionais e um fragmento lógico
delimitado, antes da integração do render. Manter a matriz reservada fechada
até congelar implementação/contrato. Piloto02 segue bloqueado. Esta diretriz
não declara nova política de corpus, não altera runs antigas e não instala nada.

## Implementação experimental posterior

O [gate de identidade do artefato](GATE-ARTEFATO-IMPLEMENTADO.md) implementa
contrato congelado, checks por página e recusa de prova ausente sobre PDF real.
É um subconjunto experimental: não implementa lógica geral, representação
semântica confiável, autorização externa ou integração de aprovação do harness.
Ver os resultados/limites próprios; desenho completo acima continua candidato.
