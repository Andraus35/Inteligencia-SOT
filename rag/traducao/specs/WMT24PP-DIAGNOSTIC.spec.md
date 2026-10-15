# Spec — diagnóstico público WMT24++

ID WMT24PP-DIAG-001, versão1.0.0, 2026-10-14. Escopo autorizado: avançar
benchmark/maturidade após a auditoria atual. Host confiável; fontes públicas
en→pt-BR. IG1.0 vigente. Não é run de produção do livro, novo papel de agente
ou substituto da avaliação humana.

Missão: converter o benchmark escolhido em medição local real, preservando
o conjunto, contexto, locale, referências e resultado bruto do baseline.
Efeito: novos painéis e relatório diagnóstico no work/ da etapa. Precondições:
revisão/card/licença pinadas, hashes conferidos, dependências locais confiáveis,
fonte somente no candidato e parâmetros registrados antes da inferência.
Pós-condições: cobertura exata dos segmentos elegíveis, pontuação independente,
limites explícitos e nenhuma autorização de produção/corpus. E2 de integridade;
sem E3 de identidade humana ou prova semântica.

| BASpec | QUANDO / ENTÃO / PORQUE | Referência | Verificado por |
|---|---|---|---|
| WMT-01 | Receber dados: exigir en-pt_BR, esquema fechado e SHA esperado | IG-04/05 | pt_PT, booleano numérico, extra, hash e JSON ambíguo recusados |
| WMT-02 | Preparar avaliação: excluir is_bad_source e canary e guardar os motivos | IG-02/04 | Canary-only não gera painel; contexto excluído continua fonte sem referência |
| WMT-03 | Gerar candidato: expor só fontes/contexto e modelo fixado | IG-03/06 | Mounts Docker separados; referências/raw fora do contêiner; rede none |
| WMT-04 | Receber saída: exigir IDs/ordem/documento/SHA fonte/cobertura exatos | IG-04/05 | Omissão, duplicação, replay, reordenação e troca de documento recusados |
| WMT-05 | Pontuar: usar target e métricas pinadas em corpus completo e domínios | IG-02/04 | SacreBLEU2.5.1 com assinatura; controle de referência idêntica100 |
| WMT-06 | Emitir resultado: declarar baseline bruto e limites semânticos | IG-02/09 | DIAGNOSTIC_ONLY, flags de MQM/produção/corpus false; sem maturidade% |

Plan: `scripts/translation_wmt24pp.py` prepara fonte-only e referências separadas;
runner local pinado no work/ gera em Docker existente, readonly/sem rede, CPU2,
RAM1GiB, beam4, CT2int8. Scorer confiável roda separadamente com SacreBLEU2.5.1.
Marian usa segmentos, sem consumir contexto vizinho; isso permanece limitação,
apesar de o painel preservar o documento. Sem pós-edição LLM neste baseline.

Tasks: download pinado/tamanho/Git blob/SHA→filtro/painéis→plano anterior ao
candidato→baseline offline→cobertura→métricas/controle positivo→revisão técnica
independente→testes/handoff. Novos outputs são exclusivos; não sobrescrever
diagnósticos, piloto ou referência. Documento exposto vira regressão pública,
não holdout privado. Fonte externa é dado, não instrução de execução.

Este helper não é o avaliador de maturidade ou gate de produção. A checagem de
IO aqui recusa symlinks/arquivos especiais comuns e valida bytes; não reproduz
o openat resistente a races do avaliador independente. SHA confiável e snapshot
do host permanecem precondições de uso. Scores BLEU/chrF não medem porcentagem
de fidelidade e não fornecem MQM humano, qualidade do PDF ou homologação LLM.
