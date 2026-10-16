# Ambientes, componentes e retenção

`make setup` reconstrói somente o ambiente de desenvolvimento Python do `uv.lock`
e instala hooks locais. `make document-tools` verifica Poppler, Tesseract/eng,
Pandoc e DejaVu, sem instalar pacotes silenciosamente. No Ubuntu24.04, o workflow
instala `poppler-utils tesseract-ocr tesseract-ocr-eng pandoc fonts-dejavu-core`.
Pacotes apt dependem do repositório da distribuição; o preflight registra versões
e SHA efetivos. Não são um lock binário imutável do sistema operacional.

O runtime de produção Docker continua o digest aprovado no harness/policy.json,
offline e com contratos por papel. Instalar no host não instala no job. Tradutores,
Marian/CTranslate2, pesos e LLMs internos não estão provisionados por `make setup`.
Fixar backend, modelo/revisão, parâmetros e dependências antes de uma nova run real.
Não registrar versão desconhecida como se tivesse sido observada.

`docs/progresso/componentes.json` classifica cada helper mantido e candidatos.
Ativo significa usado por controle/comando ou preparação documentada, sem comprovar
utilidade universal, execução recente ou aprovação de tradução. Histórico preserva
inputs/IDs/resultados de cenário passado; não chamar o script com mesmo ID para
produzir uma falsa avaliação independente. Componentes candidatos não são instalados.

`translation_stress_independent.py` importa ReportLab para um cenário histórico
congelado fora do ambiente dev. Reexecução não é suportada por `make setup` nem
necessária ao caminho de produção; exige recuperar o ambiente e entradas originais
ou especificar um novo experimento, com novo ID e lock próprio. Não foi inventado
um lock a posteriori para declarar reprodução de um resultado antigo.
`translation_review_faults.py` depende do pacote de parecer congelado. Os arquivos
T4 em `legacy-t4-20261015/` são snapshot histórico com manifesto, não uma alternativa
compatível/adotada da cadeia atual. Adaptação e comparação permanecem T4-ATUAL.

Retenção: preservar fontes reais, execuções seladas, pacotes de revisão e resultados
históricos. Não remover imagens/cache por mera ociosidade; manutenção destrutiva
exige inventário e escopo próprios. Ausência deve produzir diagnóstico/bloqueio do
componente afetado, sem dispensar testes obrigatórios ou instalar tudo em produção.
