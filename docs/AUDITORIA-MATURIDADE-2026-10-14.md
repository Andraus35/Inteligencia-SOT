# Auditoria de maturidade — 2026-10-14

**Parecer atual: `NOT_QUALIFIED` para o perfil local de exigência de 98%.**
Não há evidência suficiente para atribuir uma porcentagem global de maturidade
ao tradutor nem para afirmar fidelidade integral do livro. A auditoria avaliou
o mecanismo de avaliação e reaplicou seus critérios à evidência existente;
não executou nova tradução ou nova revisão semântica do PDF.

| Dimensão | Evidência atual | Conclusão |
|---|---|---|
| Avaliador independente | Módulo autônomo, snapshot externo, Python `-I`, entradas e código vinculados por SHA; 51 testes e rechecagem independente | Controles verificados no perfil textual testado |
| Revisor adversarial | 24 casos sintéticos anteriores: TP12, TN12, FP0, FN0, incerteza0 | Resultado experimental; insuficiente para homologar taxa de 98% |
| Qualidade do tradutor en→pt-BR | Sem avaliação do candidato em WMT24++; sem MQM humano público e de domínio | Qualidade linguística ainda não mensurada por esse protocolo |
| Livro real | Piloto01 com aceite histórico; piloto02 bloqueado; fonte/referência competentes pendentes | Sem aceite atual pelos contratos vigentes ou liberação ao corpus |

## Resultado reproduzível da evidência atual

[Parecer JSON local](../rag/traducao/work/maturity-audit-20261014/coordenador/assessment-current-final.json)
e [execução](../rag/traducao/work/maturity-audit-20261014/coordenador/assessment-execution-final.json):
exit3, `NOT_QUALIFIED`. O módulo foi copiado para
`/workspace/translation-maturity-evaluator/1a0b0c0ae380/translation_maturity.py`,
fora do projeto candidato, e executado isoladamente. O wrapper
`make maturity-assess` produziu parecer idêntico e propagou a falha como exit2
do Make, sem convertê-la em sucesso.

O conjunto anterior tem 24 documentos e foi agrupado conservadoramente em
12 famílias temáticas nesta auditoria. Essa classificação é retrospectiva,
não pré-registrada. São temas relacionados; os 12 grupos não são pares mínimos
confirmados com fonte idêntica e apenas uma alteração no alvo. O parecer P
selado anterior foi reutilizado; não houve novos casos ou julgamento semântico.

Após agrupar correlações, a sensibilidade tem 11 clusters positivos e a
especificidade 12 negativos, todos corretos observados. Seus limites inferiores
condicionais são **57,50%** e **60,22%**, respectivamente, com a correção simultânea
do perfil. Esses valores são limites estatísticos sobre taxas, não porcentagens
de maturidade ou de fidelidade do livro. Dependem de amostragem, independência
e gold válidos, ainda não autenticados. O estrato injection não tem caso positivo
de defeito e, portanto, não demonstra sensibilidade.

O perfil local reserva 22 endpoints, confiança familiar de 95% e taxa mínima
de 98%. Com zero falhas, exige pelo menos 302 clusters independentes por
endpoint; repetir os mesmos casos ou seus derivados não aumenta essa evidência.
Esse critério é local, inspirado em WMT/MQM, e não uma certificação WMT.

Os oito motivos do parecer são: PDFs sem prova visual independente implementada
neste avaliador; ausência de base de aceitação pré-registrada; evidência de
sensibilidade/especificidade abaixo do perfil; ausência/falha de MQM humano
público e de domínio; gold sintético; holdout privado não estabelecido; identidade
do modelo candidato desconhecida; identidade do modelo auditor desconhecida.

## Correções verificadas pela auditoria adversarial

Foram encontrados e corrigidos defeitos reais no avaliador antes do fechamento:

- Leitura fria alterava atime e causava falsa recusa. A identidade verificada
  mantém conteúdo, inode e metadados relevantes sem usar atime.
- Renomear documentos ou repetir famílias podia inflar a amostra. Documentos
  agora se vinculam ao SHA original e famílias conectadas contam como clusters;
  sobreposição entre calibração, público e domínio é recusada.
- Evidência pequena de qualidade podia passar sem sustentar a taxa exigida.
  Foram adicionados limites para os painéis público/domínio e a base congelada
  de cobertura, fontes e referências, além de tratamento conservador de incerteza.
- Texto declarado podia divergir do arquivo candidato, inclusive na calibração.
  Ambos os painéis exigem vínculo exato entre alvo UTF-8 e bytes do artefato.
- PDF com LF/prefixo podia contornar a identificação inicial. Extensão sem
  distinção de caixa ou assinatura na janela inicial bloqueiam qualificação
  textual. Isso é uma recusa conservadora, não um parser ou validador visual.

Recibos anteriores com falhas e suítes interrompidas foram preservados no work/;
não são contados como aprovação. A [revisão independente final](../rag/traducao/work/maturity-benchmark-20261013/independent/REVIEW-FINAL-20261014.md)
repetiu os **51 testes, todos aprovados em 8,95s**, sem conftest, configurações,
cache ou autoload de plugins do candidato. Replays bloquearam PDF com LF nos
dois painéis, enquanto o controle textual positivo passou. A função estatística
permaneceu idêntica à conferida em 30 cálculos independentes, com diferença
máxima de 8,88e-16. Nenhum achado adicional ficou aberto no perfil testado.

O controle positivo é uma fixture sintética com declarações humanas simuladas;
não constitui revisão humana real. Mesmo quando o resultado textual qualifica,
autenticação humana, autenticação das premissas estatísticas, prova de fidelidade,
aprovação de produção e aprovação de corpus permanecem falsas.

## Integração permanente e benchmark

O [procedimento especializado](../.agents/skills/translation-maturity/SKILL.md),
a [spec](../rag/traducao/specs/MATURITY-EVALUATOR.spec.md), o
[protocolo pinado](../rag/traducao/benchmarks/translation-maturity/protocol.json)
e os comandos `make maturity-check` e `make maturity-assess` tornam a avaliação
reexecutável após mudança de modelo, prompt, skill, scorer ou gate. Os testes
integram a suíte geral. Trata-se de uma ferramenta do host, sem novo papel nos
jobs de tradução, alteração de política ou aprovação automática.

O [benchmark pesquisado](BENCHMARK-MATURIDADE-TRADUCAO-LLM.md) adota
`google/wmt24pp`, configuração **en-pt_BR**, revisão
`fd7405c06494bc66a57b25f55d217a72f96e60dc`, referência `target`. O dataset
ainda não foi baixado nem pontuado contra o candidato. O
[registro das fontes](BENCHMARK-MATURIDADE-FONTES-2026-10-13.json) preserva
consultas, versões e falhas; 62 respostas HTTP200 da pesquisa independente
foram conferidas por hash. Referência humana do dataset não equivale a MQM
humano da tradução produzida. COMET/MetricX/GEMBA não são porcentagens de
fidelidade nem escalas oficiais de maturidade.

## Lacunas e sequência de avanço

1. Fixar a identidade/versão reais do candidato e do auditor, congelar previamente
   o protocolo e os conjuntos e registrar a ordem fora do controle do candidato.
2. Executar o candidato em WMT24++ en-pt_BR com contexto documental, licença,
   filtros e revisão de contaminação; preparar holdout privado de domínio.
3. Obter gold de calibração e MQM bilíngue competentes, com cobertura integral
   pré-registrada. Ampliar fontes/famílias independentes e todos os estratos,
   incluindo injection positivo, sem reutilizar holdout como treino.
4. Para o livro, concluir transcrição/inventário OCR revisados e referência
   competente; resolver `AUD-SAMPLE02-001`, p01-b03, antes de nova execução.
   As duas correções daquele lote já se esgotaram.
5. Revalidar PDF com os gates de produção e revisão visual/semântica próprios.
   Seleção comparativa de motores/frameworks T6 permanece pendente.

[Preservação histórica](../rag/traducao/work/maturity-audit-20261014/coordenador/historical-preservation.json):
63 arquivos dos pilotos e dois PDFs originais mantêm os hashes anteriores.
Ambas as consultas readonly recusam avanço porque o contrato de agente mudou
ou não foi vinculado. Nenhum estado histórico foi migrado, nenhuma tradução
nova foi gerada e nenhum documento foi enviado a terceiros.

O [ledger de fechamento](translation-maturity-audit-20261014.json) registra
hashes, resultados e logs finais de validação técnica. `make check` passou:
**446 testes em 896,70s**, Docker real, lint, tipos, formato e governança;
Harness Score L4 estrutural **98/105 (93%)**. Infraestrutura e testes
não substituem as dependências linguísticas acima.
