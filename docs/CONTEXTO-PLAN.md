# Plano de CTX-01

1. Pesquisar repos oficiais por revisão/path/hash e comparar mecanismos verificáveis.
2. Configurar documentos obrigatórios, fatos/consumidores e relações canônicas.
3. Implementar snapshots e objetos por SHA256; rehash integral em cada conferência;
   recibos por repo/sessão/escopo/papel e escrita atômica com precondição.
4. Implementar simetria derivada, blocos factuais e comprovante ligado ao diff do
   índice Git. CI lê blobs do commit, não mistura worktree e staged.
5. Integrar ao contexto/init/load/launch e bootstrap sem novas montagens/permissões.
   Adaptar fixtures e hooks de clientes sem alegar ativação automática no Codex.
6. Stress adversarial, cold/warm/retomada, custos de rehash, revisão independente,
   make check com Docker, Eval A e Score L4. Não comparar latência de modelos.
7. Atualizar handoff atual/navegação, preservar históricos e salvar startup testado.
