# DEC-AT-007 — homologação da PH-03.3 (eventos micro SMC)

- **Data:** 2026-12-26.
- **Autoridade:** usuário.
- **Escolhas:** inducement mantido como evento opcional; order block definido pela máxima e mínima do último candle contrário, válido só após BOS ou CHoCH, com o corpo registrado à parte; sweep no mesmo candle e sweep com retorno posterior mantidos como eventos separados.
- **Decisão:** “homologar e ir à PH-03.4”. `DOC-SMC-02` v1.0 passa a `APPROVED_BY_USER` como base de pesquisa; MSS e breaker ficam sem detecção por falta de definição nas fontes.
- **Limites:** regras não testadas; não há validação de edge nem autorização de execução.
