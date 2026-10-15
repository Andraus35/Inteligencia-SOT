# Spec — avaliador independente de maturidade

ID MATURITY-EVAL-001, versão1.0.0, 2026-10-14. Autorização explícita do usuário
para benchmark, ferramenta independente/adversarial/permanente e auditoria atual.
IG1.0/masters vigentes. Procedimento do host, sem quarto papel ou alteração
dos contratos de tradução. [Fontes/limites](../../../docs/BENCHMARK-MATURIDADE-TRADUCAO-LLM.md).

Missão: avaliar evidência de qualidade do tradutor, competência do juiz e
integridade separadamente; procurar contraexemplos e recusar qualificação
insuficiente. Efeito: publicar relatório novo fora dos artefatos do candidato.
Precondições: tool/contrato SHA confiáveis, entradas declaradas, snapshot fora
do candidato e Python isolado. Pós-condição: relatório vinculado aos bytes,
limites/recusas e nenhuma aprovação de tradução/corpus. E2 para integridade;
sem E3 de autenticação humana ou prova semântica. Host confiável.

| BASpec | QUANDO / ENTÃO / PORQUE | Referência | Verificado por |
|---|---|---|---|
| MAT-01 | Candidato fornece código/contexto: ler só dados explícitos, sem import/exec | IG-03/06 | PYTHONPATH envenenado não executa; CLI snapshot separado |
| MAT-02 | Hash/schema/cobertura/path não corresponde: recusar, sem output de qualificação | IG-04/05 | Replay, omissão, extras, booleanos, symlink/FIFO/budget |
| MAT-03 | Variantes compartilham documento/família: agrupar e usar pior resultado | IG-02/04 | Renomear docSHA recusa; família não multiplica trials |
| MAT-04 | Calibração/qualidade/splits compartilham fontes: recusar | IG-02/05 | Overlap por source/document/family/SHA |
| MAT-05 | Amostra/holdout/gold/pré-registro faltam: NOT_QUALIFIED | IG-02/05 | Zero casos recusa; amostra pequena/modelo desconhecido/basis null não qualifica |
| MAT-06 | Anotação/texto e candidato real divergem: recusar | IG-04/05 | Bytes UTF-8 diferentes bloqueiam em ambos os painéis |
| MAT-07 | PDF/contêiner ambíguo entra no perfil textual: bloquear qualificação | IG-02/05 | HeaderLF/prefix/extensão.PDF em calibration/quality |
| MAT-08 | Score alto com crítico/maior: bloquear; reportar penalidade separada | IG-03/05 | MQM material não compensável, incerteza conta como falha |
| MAT-09 | Operador relata resultado: distinguir evidência, execução e autorização | IG-02/09 | Mesmo fixture positivo mantém cinco flags de prova/autoridade false |

Plano: stdlib `scripts/translation_maturity.py`, testes dedicados em CI/pytest,
`make maturity-check` e `make maturity-assess`, skill permanente do host, snapshot
externo pinado, protocolo JSON. Critérios locais, não escala oficial WMT.

Tasks: pesquisa primária e licença→perfil/calibração→testes adversariais→revisão
independente→correções→snapshot/diagnóstico→suíte completa→handoff.
Estado/contagens/hashes e pendências: [auditoria](../../../docs/AUDITORIA-MATURIDADE-2026-10-14.md).
Não confundir skill e texto com job LLM instalado ou avaliação humana executada.
