# DEC-AT-017 — Passagem de sessão aos 55% de contexto

- **Data:** 2026-12-26.
- **Autoridade:** usuário. Pedidos: “A interrupção aos 55 não deve ser arbitrária, mas segura permitindo a entrega completa do bloco de trabalho antes de passar”; “Assim que chegar a 55% inicia a atualização e persistência dos trabalhos para próxima sessão de forma automática já abre outra sessão e inicia o loop lá de novo”; “O loop não deve se sobrepor”; “Implementar a autonomia do loop. O loop pode mesclar.”
- **Passagem:** concluir o bloco em curso, persistir no repositório, abrir sessão nova que continua o loop e parar o loop na anterior.
- **Merge:** reafirma a DEC-AT-016 (só PRs do loop com todo o diff no corpus).
- **Limite:** a cadeia de sessões tem profundidade máxima 8; no limite, ou se a criação for recusada, avisar o usuário.
- **Sem mudança:** nada fora do corpus passa a ser mesclado sem o usuário.
