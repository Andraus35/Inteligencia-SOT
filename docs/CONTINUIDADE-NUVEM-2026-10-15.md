# Continuidade entre sessões e dados na nuvem — 15/10/2026

O documento e os idiomas já foram informados. Consultar primeiro o
[manifesto do documento ativo](../rag/traducao/documento-ativo.json):
**Evidence-Based Technical Analysis, inglês → português do Brasil**.
O manifesto registra caminhos e hashes; não contém o texto dos PDFs.

Em15/10, esta sessão constatou:

- PDFs disponíveis neste workspace; seis arquivos PDF locais, incluindo os dois
  recortes dos pilotos e as partes1/3/5/6 disponíveis.
- Handoff e implementações recentes ainda sem commit. O `main` remoto apontava
  para `ca5e4b5e0f0370fdea4969ca7ed7c242d762efac`.
- A API GitHub informou `isPrivate=false`. A decisão anterior DEC-ENVIO-003
  previa destino privado. O usuário confirmou “manter público” para o envio técnico. PDFs e evidências
  documentais ficam fora do Git público. O destino auxiliar privado proposto é
  `Andraus35/Inteligencia-SOT-dados`; a criação automática foi recusada por
  `Resource not accessible by integration (createRepository)`. Pacotes e hashes
  podem ser preparados localmente; o envio depende de disponibilizar um destino
  privado acessível. Não interpretar preparação local como upload confirmado.
- O relatório citado pelo usuário (T4:465 verificações,150 medições e76 testes
  Docker) não está neste checkout. Seus resultados não foram reexecutados nem
  incorporados como validação desta sessão. Outra sessão não é diretamente
  acessível por este executor; não afirmar seu ID/estado sem evidência.

Um clone não recebe mudanças não commitadas nem `input/`, `runs/`, `work/` e
caches ignorados. Por isso, atualizar somente o Git resolve o código/handoff,
mas não transporta os PDFs, referências e evidências privadas.

## Caminho principal: publicar o ambiente preparado

O workspace desta sessão já está em uma máquina na nuvem, mas não é
sincronizado automaticamente com outra sessão. O fluxo gerenciado permite ao
usuário publicar uma nova versão do ambiente com snapshot do filesystem
preparado. A próxima sessão deve selecionar esse ambiente/versão. Clonar apenas
o repositório continua sem trazer os dados ignorados.

As instruções start_skill foram atualizadas e salvas em rascunho com
requires_publish=true. A publicação é concluída pelo usuário no produto;
a ferramenta de salvar configuração não publica o snapshot nem migra tarefas
já abertas. O repositório privado é alternativa de backup externo, não requisito
para publicar o ambiente gerenciado.

Os três pacotes locais de retomada estão em
`rag/traducao/work/cloud-transfer-20261015/`, com inventário/hash. Preparação e
verificação local não significam upload GitHub ou publicação do snapshot.
O recibo de preparação da nuvem documenta os estados sem os confundir.

## Procedimento de retomada

1. Preservar alterações locais da sessão de destino. Conferir `git status` e
   comparar o commit com o remoto antes de atualizar; não usar reset/clean/force
   nem sobrescrever o trabalho T4 da outra sessão. Resolver divergências por
   integração explícita, mantendo suas evidências.
2. Ler [handoff](HANDOFF-PROXIMA-SESSAO-2026-10-15.md), catálogo e roadmap.
3. Ler `rag/traducao/documento-ativo.json`. Conferir disponibilidade e hashes dos
   arquivos. Se faltar um PDF, informar **arquivo ausente neste ambiente**;
   não perguntar novamente os idiomas ou tratar a fonte como desconhecida.
4. Restaurar os pacotes privados de `Andraus35/Inteligencia-SOT-dados`
   (release de retomada indicada no recibo de publicação), conferir seus
   SHA-256 e inventário e então validar os arquivos restaurados. Não publicar
   dados documentais em release/repositório público por inferência.
5. Executar `selfcheck`/`doctor` e controles proporcionais. Retomar P1/P2 do
   handoff: proteção literal de sinais no fluxo de produção e contrato OCR.
   Referência/glossário competentes aprovados continuam requisitos do piloto.

Pacotes locais preparados para transferência não são backup na nuvem confirmado.
A publicação/URL e o resultado da conferência posterior devem constar de recibo
separado, com conteúdo/visibilidade reais. Não incluir credenciais, `.git`, `.env`
ou arquivos de identidade. Código segue no Git; dados/evidências/modelos em
artefatos privados separados. Nada disso aprova tradução ou corpus.

Recibo técnico desta entrega: [código publicado, pacotes e estado da publicação](cloud-continuity-preparation-20261015.json).
A publicação gerenciada depende da ação do usuário; o Git já contém a continuidade técnica.
