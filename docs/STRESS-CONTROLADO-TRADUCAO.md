# Estresse controlado: contexto, estrutura, PDFs e evidência

Data: 2026-10-10 (America/Cuiaba). Estado: matriz implementada, regras/carga
executadas; auditoria completa e pontuada. Não certifica tradução ou motores.

## Protocolo e integridade

[Gerador](../scripts/translation_stress.py): 48 casos inéditos em relação ao
primeiro desafio, 24 com erro e 24 controles válidos, 12 famílias e pares mínimos.
Os pares com mesma fonte são mantidos juntos: development=36 (18 erros/18 válidos),
reserved=12 (6 erros/6 válidos em seis famílias). Fontes/IDs disjuntos entre
partições. Reserved gerado e não pontuado, sem review do auditor nesta rodada.
Famílias e estilos correlacionados não tornam reserved estatisticamente
independente; gold autorado pelo coordenador, sem revisão humana independente.

Na primeira partição experimental, um membro de cada par poderia estar em
reserved com sua contraparte em development. Detectamos e corrigimos essa
contaminação antes do parecer final. Artefatos intermediários preservados; o
auditor já havia lido 36 casos e 12 imagens da versão anterior, sem gold.
A revisão definitiva precisa declarar essa exposição parcial; não é novo teste
cego independente de todo conteúdo. Gold fora de work, proteção procedimental.
Não interpretar reserva como barreira técnica ao host ou garantia de qualidade.

Saídas: quatro PDFs vetoriais, fontes Unicode embutidas, texto normal de 11 pontos,
checagem de glyphs, largura e altura das unidades. Development: dois PDFs de
18 páginas; reserved: dois PDFs de seis páginas. Outro nome **reproduz** o corpus,
sem novos casos. PDFs e packets da partição final reproduziram bytes idênticos.
Referências passaram geometria estrita; derivado contém defeitos deliberados.

O derivado development tem legenda ENTRADA/SAÍDA invertida apesar de texto JSON
correto e nota de cinco pontos na página 15. Geometria detectou texto pequeno,
mas não associa rótulo à posição. Reflow válido testa falso positivo visual.
36 PNGs development renderizadas a 1300 pixels para exame completo do auditor.

## Regras: resultado e pontos de melhoria

[Execução final](translation-verification-stress-final.json): 36 casos × três
repetições determinísticas. Em **casos únicos**, TP=6, FN=12, FP=1, TN=17;
recall 33,33%, precisão 85,71%, falso positivo 5,56%. Critério zero FN/FP REPROVADO.
Três repetições verificam estabilidade das regras; não são 108 casos independentes
nem medem variabilidade LLM. Não comparar diretamente porcentagens com a matriz
anterior: composição/dificuldade distintas e amostras pequenas.

| Família | Erros implantados development | Detectados pelas regras | Falsos alarmes |
|---|---:|---:|---:|
| causality | 2 | 1 | 0 |
| code_identity | 1 | 1 | 0 |
| exceptions | 2 | 0 | 0 |
| idioms | 1 | 1 | 1 |
| quantifiers | 1 | 0 | 0 |
| references | 2 | 0 | 0 |
| scope | 1 | 1 | 0 |
| table_roles | 1 | 0 | 0 |
| temporal | 1 | 0 | 0 |
| unicode_formula | 2 | 2 | 0 |
| units | 2 | 0 | 0 |
| visual | 2 | 0 | 0 |

Prioridades apoiadas pelos casos:

1. Representar sujeito, ação, quantificador, condição e exceção para comparação
   contextual: todos/algum, somente, a menos que, antes/depois. Palavra isolada
   não representa alcance lógico. Exceção não pode ser anulada por uma whitelist.
2. Conferir unidade e vínculo valor–entidade: pontos-base ≠ pontos percentuais;
   dias de negociação ≠ dias corridos. Preservar números não basta.
3. Conferir associação linha–identificador–cabeçalho e nota–regra–figura, inclusive
   quando os mesmos números aparecem nos dois lados. Geometria de tabela não
   prova associação semântica.
4. Distinguir expressão idiomática de negação material com contexto. A prosa
   `not only` traduzida como `tanto...quanto` ainda gera falso alarme.
5. Auditar conteúdo visual em regiões correspondentes, com rechecagem antes do
   selo; posição inferida de texto extraído não é prova de leitura do gráfico.

Essas prioridades não representam novos detectores semânticos implementados.
Não ampliar probes lexicais com equivalências não validadas para obter verde.

## Carga e recusas de evidência

15 checks executados: lotes de 32, 256 e 2.048 blocos × limpo, omissão, ordem invertida,
valor alterado, ID duplicado. Todos satisfizeram o resultado esperado; tempos
observados no JSON, sem SLA ou extrapolação. É carga do verificador determinístico,
não limite de contexto do LLM nem benchmark de tradução/modelos/frameworks.

Reforço no [scorer](../scripts/translation_challenge_score.py): modo estrito exige
`visual_coverage` dos PNGs de TODAS as páginas, mesmo sem achados. Teste negativo
recusa página ausente, duplicada ou hash antigo. Achados visuais continuam
exigindo hashes, regiões e observações de duas leituras. Registros não autenticam
que alguém viu a imagem nem a verdade da observação; não substituem competência.
Zero achados sem auditoria completa não constitui aprovação.

## Reprodução

Runtime ReportLab/fontes local já preparado e Poppler necessários. Usar nome
novo para não sobrescrever histórico:

```sh
python3 scripts/translation_stress.py --name stress-novo
pdftoppm -scale-to 1300 -png rag/traducao/work/stress-novo/development/source.pdf rag/traducao/work/stress-novo/development/source
pdftoppm -scale-to 1300 -png rag/traducao/work/stress-novo/development/target.pdf rag/traducao/work/stress-novo/development/target
```

Enviar somente packet/PDFs/imagens development ao auditor, sem gerador, gold,
reserved ou relatório de regras. Após selar parecer completo:

```sh
python3 scripts/translation_challenge_score.py --name stress-novo \
  --split development --require-visual-confirmation \
  --output docs/translation-verification-stress-novo-auditor.json
```

Scorer lê review existente, não executa modelo. Reserved só deve ser examinado
após congelar ajustes e critérios; preservar pares e declarar exposição ao corpus.
Não há revisão humana independente nesta rodada, mudança no gate de produção,
resolução da ambiguidade do livro, transmissão externa ou liberação ao RAG.

## Resultado do auditor e falhas implantadas no parecer

[Primeiro parecer final pontuado](translation-verification-stress-final-auditor.json):
TP=18/FN=0/FP=0/TN=18, critério zero FN/FP passou **neste development**. Foram16 casos
textuais e2 visuais; todos os 36 blocos e 36 imagens declarados examinados. Evidências
visuais reabertas em detalhe antes do selo, regiões medidas e hashes conferidos.
Review SHA256: `21aefe29c9491d347be24e0da431c6c8874a1ffbf37ce224a9a3ab00880b5ce9`.
Auditor não recebeu gold/resultados; declarou exposição parcial à partição
intermediária do mesmo conteúdo. Não é revisor humano ou benchmark independente
representativo; uma decisão final por caso, sem medir variabilidade de modelo.
Não valida generalização, tradução do livro ou o procedimento em todas as falhas.

[Injetor de falhas](../scripts/translation_review_faults.py) executou seis
corrupções em cópias temporárias do review: hash antigo de packet, hash de PDF
errado, página visual ausente, região vazia, citação fabricada, caso duplicado.
[Resultado](translation-verification-stress-final-refusals.json): seis recusas
pelo motivo esperado, sem escrever relatório de aprovação e preservando hash do
review original. Isso testa integridade/proveniência, não veracidade das imagens.

```sh
python3 scripts/translation_review_faults.py --name stress-final
```

O comando recusa sobrescrever resultado histórico. Para reproduzir novamente,
usar novo nome de desafio e review compatível; não apagar evidência para obter
reexecução. Arquivos temporários de corrupção são removidos após o experimento.

Validação geral: `make check` passou com 93 testes, Docker, lint/tipos/formato,
governança e L4 98/105. As 15 checagens de carga e 6 falhas de parecer são experimentos
adicionais, sem somá-las indevidamente ao total de 93 testes do runner.

Próximos ajustes: comparação contextual de relações/unidades e associações nas
regras, com regressões antes/depois no development. Congelar critérios/prompt e
implementação antes de pontuar reserved. Validar gold com especialista bilíngue
antes de alegar confiabilidade de produção. A nota do auditor não deve esconder
as 12 falhas não detectadas pelas regras isoladas.
