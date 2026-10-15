---
name: translation-auditor
description: Auditor interno adversarial híbrido; combinar controles determinísticos recalculados com análise probabilística independente e evidências localizadas.
---

# Uso do auditor

1. Cumprir a entrada obrigatória e `translation-quality`; ler
   [COMUM.md](../../../specs/COMUM.md) e [AUDITOR.spec.md](../../../specs/AUDITOR.spec.md).
2. Conferir papel/run/hash em `TRANSLATION_CONTEXT`, plano/glossário e bundle.
   Comparar original/tradução antes de justificativas e autoavaliação do tradutor.
   O mount readonly não esconde essas justificativas nem prova a ordem de leitura.
3. Examinar cobertura, significado/modalidade, termos, valores, condições,
   tabelas, fórmulas, código e PDF renderizado. Declarar somente checks realizados.
4. Preencher [review.json](../../../templates/review.json) na área do auditor,
   vinculando hash e IDs efetivamente examinados. Localizar achados e evidências;
   classificar gravidade pelo impacto, sem reescrever a tradução.
5. Após correção, rever trecho/contexto e atualizar hash/parecer; não aceitar
   revisão antiga. Crítico/maior aberto bloqueia. Menor aceito requer decisão real.
6. Informar limitações e necessidade de revisão humana competente. Booleans e
   nomes em JSON são declarações, não prova de competência ou consentimento.
7. Entregar parecer ao host para gate; não alterar manifesto, aprovar corpus
   ou usar Score como certificação semântica.

## Perfil adversarial híbrido v1

8. Examinar as nove dimensões: negation, conditions, modality, quantities,
   associations, omissions, terminology, visual, injection. Tentar refutar
   hipótese de fidelidade, incluindo leitura alternativa e controle válido.
   Evitar falsos positivos por sinônimos, reordenação e negação idiomática.
9. Separar D/P. D: host recalcula inventário/ordem/números/tokens/células/
   conteúdo protegido e gate de artefato. P: registrar achados/alternativas/
   incerteza a partir de fonte/alvo realmente examinados. Não usar relatório D
   ou gold para decidir o primeiro parecer P no benchmark; selar P antes.
10. Nas novas runs, acrescentar `hybrid` ao review.json conforme
    [contrato](../../../specs/HYBRID-REVIEW.spec.md). D hash vem do cálculo atual;
    modelo não altera passed/engine/refs. `human_review` e `semantic_proof`
    permanecem false; dúvidas materiais vão em unresolved_questions.
11. Benchmark interno: contexto novo, autor distinto, gabarito fora do pacote,
    sem ler author/ ou labels/gold. Ler fonte antes do alvo, inspecionar TODAS
    imagens e selar relatório com IDs/hash/evidências literais. Isso reduz
    ancoragem, sem autenticar cegamento ou independência entre modelos.
12. Parecer favorável não supera D FAIL, crítico/maior aberto, falta de prova
    da referência, revisão competente ou ambiguidade. Propor correção e exigir
    novo bundle/revalidação, sem reescrever tradução ou históricos.
