# Revisor interno adversarial híbrido

ID HYBRID-REVIEW-001, versão1.0.0, 2026-10-13. Autorização explícita: tornar
revisor adversarial híbrido e refazer testes com revisor independente interno.
Especializa auditor existente, sem quarto papel, alteração de política/rede/
sandbox ou dispensa de referência competente. Usa IG1.0 e masters vigentes.

Efeito: auditor produz parecer em sua área; host recalcula D, valida bindings e
envelope P e bloqueia D fail/incerteza. Controle D/E2 para schema/hash/estado;
julgamento P sem prova semântica/E3 de competência. Sem aprovação de corpus.

Canal D: inventário/ordem/localização, números literais, tokens, fórmulas/código
e células numéricas. JSON/PDF/refs e imagens são conferidos no host; não prova
fidelidade da prosa. Canal P: adversarial contextual por nove eixos, evidência
literal localizada, alternativa plausível, confiança sem autoridade e incerteza.
Verificador confere evidência/declaração, não verdade do reason ou leitura.

Envelope obrigatório `hybrid` em review.json: schema
`internal-adversarial-review-v1`, profile `auditor-adversarial-hybrid-v1`,
bundle_sha256/source_blocks_sha256/target_blocks_sha256/deterministic_sha256,
probabilistic {model,prompt_sha256,source_first,independent_of_author,
examined_axes,alternative_hypotheses,unresolved_questions,human_review,
semantic_proof}. Nomes/modelo são declarações; versão interna não exposta é
relatada como desconhecida, nunca inventada. Booleanos estritos e schema fechado.

| Obrigação | Cenário positivo/negativo | Tasks |
|---|---|---|
| HYB-01 D atual | envelope válido; hash/bloco/bundle/stale adulterado | módulo/host/regressões |
| HYB-02 P separado | clear válido; D falha com P favorável → bloquear | combinar sem override |
| HYB-03 indep. interna | autor distinto/contexto novo/gold separado; leitura declarada insuficiente para autenticar | corpus congelado + agente |
| HYB-04 evidência | imagens/IDs/trechos completos; omitidos/duplicados/inventados/NaN → recusar | validador de parecer |
| HYB-05 dúvida | incerteza explicitada → bloqueio; human/proof true → recusar | host/envelope |
| HYB-06 herança | specs/skills novas exigem nova run; arquivos antigos preservados | testes/governança |

Plan: stdlib scripts/translation_hybrid_review.py, binding do engine no harness,
verificação obrigatória em gate, transporte pela spec/skill auditor pinadas.
Módulo não instala modelo; execução P é agente interno da sessão, mesmo modelo
pode compartilhar erros. CLI de benchmark local prepare/combine não aprova.
Corpus controlado novo, autor separado, IDs neutros e freeze anterior ao
revisor. Distribuição/rótulos pertencem somente ao protocolo privado do host,
não ao contexto do auditor. Fonte sintética; não usar reserved antigo
nem promover corpus/gold a referência humana do livro. Conter writer em sua área.

Tasks: implementar → testes adversariais D/envelope/integridade → selar corpus
→ revisor P fresco sem histórico/gold → combinar/recalcular → pontuar com gold
só após selo → suíte completa Docker → evidências/preservação/handoff.
