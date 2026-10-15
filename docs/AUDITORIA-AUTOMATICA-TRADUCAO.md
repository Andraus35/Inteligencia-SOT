# Auditoria automática de tradução documental

Pesquisa: 2026-10-10. Estado: procedimento e preflight offline implementados, com smoke benchmark
objetivo e revisão LLM contextual executados; calibração cega no domínio e
automação visual completa permanecem pendentes.
Escopo: inglês → português do Brasil, PDF técnico de trading. Nenhum conteúdo
do livro foi enviado a serviço externo nesta pesquisa.

## O que a evidência sustenta

O relatório oficial [WMT25](https://aclanthology.org/2025.wmt-1.24/) compara
pontuação por segmento, anotação de erros e correção orientada por qualidade.
LLMs foram fortes no agregado por sistema; baselines com referência superaram
LLMs por segmento. Precisão/recall de erros e edição mínima continuam difíceis.
Isso favorece verificações complementares, em vez de um único parecer ou score.
WMT2025 foi a edição oficial mais recente verificada nesta busca; esta revisão
não prova ausência de estudos posteriores nem um vencedor universal em 2026.

| Fonte primária | Aplicação recomendada | Limite importante |
|---|---|---|
| [xCOMET, TACL 2024](https://aclanthology.org/2024.tacl-1.54/) | Erros localizados e severidade, além da pontuação | XL 3,5B/XXL 10,7B: viabilidade não demonstrada no job de 1 GiB; validar en→pt-BR |
| [GEMBA V2, WMT2025](https://aclanthology.org/2025.wmt-1.67/) | Julgamento MQM estruturado, repetição e estudo de discordância | Dez julgamentos e GPT-4.1 mini no paper; adaptar ao modelo local não herda desempenho. Alegação de correlação usa testes MQM WMT24 |
| [MetricX24](https://github.com/google-research/metricx) | Baseline de avaliação com/sem referência | Menor score é melhor (0–25); checkpoints públicos diferem das submissões. Não estabelece calibração para este livro |
| [OmniDocBench](https://github.com/opendatalab/OmniDocBench) | Avaliar extração: texto, tabelas, fórmulas, ordem | Benchmark de parsing, não de tradução. Overall não inclui ordem de leitura; comparar versões iguais |
| [Docling](https://github.com/docling-project/docling) | Representação estruturada, Markdown e JSON com layout | Parser, não auditor. Markdown sozinho perde relações espaciais; preservar PDF, páginas e coordenadas |

Fontes de implementação: [COMET](https://github.com/Unbabel/COMET) e
[GEMBA](https://github.com/MicrosoftTranslator/GEMBA). Licenças de código e
modelos são verificações separadas. COMETKiwi pode exigir aceite de licença.
Não usar tradução produzida pelo próprio sistema como referência humana.

Snapshots dos READMEs, commits, hashes, metadados ACL e páginas consultadas
estão em `rag/traducao/work/research-qa-20261010/`, local e ignorado pelo Git.
A tabela não reproduz rankings incompatíveis de versões ou idiomas.

## Spec: comportamentos da skill

Procedimento: [translation-verification](../.agents/skills/translation-verification/SKILL.md).
É uma skill do host para preparar e coordenar o auditor existente; não cria
quarto papel, não modifica os contratos transportados de runs históricos.

| BASpec | QUANDO → ENTÃO | PORQUE / referência | Cenário e verificação |
|---|---|---|---|
| VER-01 | Fonte/bundle muda → invalidar parecer anterior | Proveniência, IG-04 | Alterar um byte após revisão → gate recusa hash antigo; controle existente |
| VER-02 | Valor/sinal/fórmula diverge → registrar falha objetiva | Fidelidade, IG-05 | −1→+1 → falha; aproveitar validadores existentes |
| VER-03 | Condição/negação material muda → achado localizado | Fidelidade, IG-05 | above→abaixo com números idênticos → crítico; avaliação semântica planejada |
| VER-04 | PDF não foi examinado → declarar visual não verificado | Evidência, IG-02 | JSON correto e legenda cortada → não declarar layout aprovado; avaliação visual planejada |
| VER-05 | Há crítico/maior aberto → impedir aceite | Master dos agentes, critérios | Média alta e compra→venda → recusa; gate existente, detector semântico a calibrar |
| VER-06 | Modelo discorda ou falha → preservar incerteza | IG-02/05 | Um julgamento acha negação omitida → encaminhar evidência, sem apagar como outlier; planejado |

## Plan: três camadas e evidência

1. **Determinística:** usar o harness existente para hash, esquema, cobertura
   de IDs e invariantes numéricas/fórmulas. Comparar termos aprovados e relações
   documentais quando houver mecanismo explícito. Número igual não prova sentido.
2. **Bilíngue contextual:** auditor compara fonte revisada e tradução em blocos
   com contexto de seção, incluindo continuidade entre páginas. Emitir erros MQM
   localizados, categoria, gravidade, fonte/tradução e ação. Separar precisão,
   omissão/adição, terminologia, modalidade, condições e exceções. Repetições
   medem instabilidade; não eliminam suspeitas críticas por votação ou média.
3. **Visual:** renderizar fonte e derivado, localizar figuras/notas/tabelas e
   conferir legibilidade e associações. Comparar conteúdo e relações, não pixels
   inglês/português. OCR divergente exige olhar o PDF; não inventar leitura.

Resultados são `passou`, `falhou`, `não executado` ou `não aplicável` justificado,
com hashes, IDs, evidências e configuração. O host aplica gates existentes;
modelo produz parecer, não aprovação humana. Fonte ambígua bloqueia o trecho.
Até duas correções por lote, seguidas de reauditoria do novo bundle/contexto.

## Benchmark local proposto

Usar pares mínimos com erro conhecido e controles válidos. Separar desenvolvimento
(calibrar prompt/limiar) e teste cego por trecho; variações do mesmo trecho ficam
na mesma partição. Os 21 achados do piloto servem como regressão histórica, não
como teste cego nem tradução humana certificada. Validar os rótulos bilíngues
antes de anunciar desempenho no domínio.

| Família | Mutação negativa | Controle positivo |
|---|---|---|
| Condição | above→below; >→≥; remover otherwise; iff→if | Paráfrase fiel de condição |
| Polaridade | Remover not; comprar↔vender com números iguais | Negação preservada com sintaxe diferente |
| Quantidade | −1→+1; 75→70; unidade alterada | Mesmos tokens numéricos em frase reordenada |
| Cobertura | Remover exceção/frase; duplicar bloco; truncar | Continuidade entre páginas explicitamente mapeada |
| Alucinação | Texto fluente sem relação com fonte | Tradução fiel sem sobreposição lexical obrigatória |
| Estrutura | Trocar legenda/nota entre figuras; ordem errada com IDs iguais | PDF refluído com vínculos corretos |

Desenho inicial: três negativos por família (18), dois controles válidos por
família (12), três repetições por configuração (90 avaliações). É um smoke
benchmark pequeno, insuficiente para estimativa robusta de produção. Fixar
modelo/revisão, prompt/hash, contexto, seed quando suportada, runtime e limites.
Medir recall por família/críticos, precisão, falsos positivos nos controles,
localização do erro, severidade, discordância, latência e pico de memória.
Reportar denominadores e incerteza; não escolher por correlação agregada apenas.
Comparar controles atuais isolados, auditor contextual e composição completa.

Critério experimental proposto: todos os negativos críticos detectados nesse
conjunto e nenhum controle válido bloqueado, com localização verificável.
Isso não garante zero erros futuros e não altera critérios normativos de aceite.
Modelos que não cabem no runtime ficam como inviáveis/não executados, sem fallback
para provedor remoto. Testes de T4 continuam separados de qualidade linguística.

## Tasks e situação

- Concluído: pesquisa primária, procedimento e protocolo de benchmark escritos.
- Existente: auditor, launcher, gate e controles objetivos; piloto pós-editado
  auditado. O Marian bruto apresentou omissões e corrupção de sinais.
- Concluído: 30 fixtures sintéticas com rótulos de desenvolvimento, 90 execuções
  determinísticas e um julgamento LLM por caso. Não são gold bilíngue independente.
- Concluído: packet sem rótulos, contrato de achados, validador de hashes/evidências
  e composição com revisão do auditor existente. CLI não executa modelo autônomo.
- Pendente: modelo local com inferência autônoma viável no job, avaliação cega
  en→pt-BR e detector visual completo além de geometria textual.

A conferência pode ser organizada automaticamente pela skill, mas a detecção
semântica e visual sem intervenção ainda não foi demonstrada. O objetivo é
apresentar ao usuário exceções localizadas e evidências; revisão humana competente
para regras críticas e liberação separada ao corpus permanecem vigentes.

## Execução e resultado — 2026-10-10

Implementação: [translation_verify.py](../scripts/translation_verify.py).
Comandos e contrato: [skill](../.agents/skills/translation-verification/SKILL.md).
Fixtures: [30 casos sintéticos](../tests/fixtures/translation-verification.json).

| Família | Regras: erros detectados / casos negativos | Falsos alarmes / controles válidos |
|---|---:|---:|
| Condições | 3/3 | 0/2 |
| Polaridade/ação | 3/3 | 0/2 |
| Quantidade | 3/3 | 0/2 |
| Cobertura | 2/3 | 0/2 |
| Alucinação/inversão semântica | 0/3 | 0/2 |
| Estrutura explícita | 3/3 | 0/2 |

[Regras isoladas](translation-verification-benchmark.json): 14/18 erros,
recall 77,8%, precisão 100% neste conjunto; critério experimental **reprovado**.
Três repetições determinísticas: 90 execuções, somente 30 casos independentes.
Os números não são estimativas de precisão de produção.

[Revisão LLM](translation-verification-semantic-review.json): 30 julgamentos,
18 erros localizados e 12 casos válidos. Auditor existente independente da
escrita do tradutor, mas previamente exposto aos rótulos na revisão técnica.
Não foi teste cego/held-out, não mediu variabilidade ou certificação humana.
[Composição](translation-verification-combined.json): 18/18 erros e 0/12 falsos
alarmes; critério passou **somente nesse smoke benchmark**. Revalidar o JSON
não executa novamente o modelo nem certifica julgamento semântico.

Revisão técnica independente também encontrou três inversões combinando ações,
condições e negações que passaram inicialmente. Novos probes e testes de
regressão detectam esses três exemplos; sintaxes não cobertas e paráfrases
continuam limites. Não publicar a composição como 100% de fidelidade geral.

Checks objetivos reais na amostra corrigida: 34 blocos; sem divergências ou
alertas. Geometria das oito páginas do PDF: texto dentro dos limites, nenhuma
página sem texto. Relatório local em
`rag/traducao/work/verification-sample01/report.json`, não publicado no Git.
Isso não detecta todas as sobreposições, clipping paths, imagens cortadas,
associações visuais ou texto incorreto dentro de imagens. A auditoria visual
LLM anterior continua evidência distinta da geometria automatizada.

Entradas JSON são parseadas e hasheadas a partir dos mesmos bytes; PDF usa
snapshot temporário. Código do harness é importado de snapshot e registrado
por hash; mudanças durante execução recusam saída. Relatórios usam escrita
atômica, recusam entradas como destino e arquivos existentes que não sejam
relatórios. Essas proteções operam no host confiável, sem ampliar o launcher.

Glossário, fórmulas e células de tabelas têm verificadores e regressões, mas
não compõem as 30 fixtures principais. Geometria tem regressão de corte/página
sem texto e teste no PDF real. Relações ausentes nos metadados ficam sem prova.
Não há instalação de novo modelo, chamada remota de tradução, alteração de
política, revisão humana, entrega do livro completo ou liberação de corpus.
