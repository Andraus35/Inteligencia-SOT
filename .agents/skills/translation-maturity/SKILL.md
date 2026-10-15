---
name: translation-maturity
description: Audite no host a maturidade evidenciada de tradução LLM e do juiz, com benchmark WMT/MQM, avaliador independente, controle adversarial e sem aprovação automática.
---

# Auditoria permanente de maturidade de tradução

1. Ler entrada raiz, política, catálogo/roadmap e governança da tradução. Usar
   [benchmark/procedimento](../../../docs/BENCHMARK-MATURIDADE-TRADUCAO-LLM.md) e
   [spec](../../../rag/traducao/specs/MATURITY-EVALUATOR.spec.md). Atuar no host,
   sem quarto papel nem alteração dos contratos de jobs ou política.
2. Disparar avaliação quando mudar modelo/prompt/skill/scorer/gate, após defeito
   material, nova referência ou pedido de auditoria. Antes do candidato congelar
   código/perfil e gold/plano independentes. Guardar evidência externa dessa ordem;
   hash/flag/timestamp produzido depois não demonstra pré-registro.
   Cada vínculo deve indicar caminho, SHA, papel, cardinalidade e escopo. Se um
   autor receber subconjunto, congelar também seus arquivos e a regra de projeção;
   não comparar SHA do pacote completo com SHA dos arquivos filhos. Separar
   controles externos de linhas públicas na contagem. Errata posterior fica
   aditiva, sem substituir plano antigo ou fingir pré-registro.
   Para regressões públicas textuais e stress, usar o
   [preflight de entradas](../../../rag/traducao/specs/RUN-PREFLIGHT.spec.md)
   antes de gerar alvos: executar snapshot confiável externo de
   `translation_run_preflight.py`, comando `freeze`, com SHA do programa/plano;
   guardar o SHA resultante fora do controle candidato. Antes de reutilizar
   entradas, executar `verify` com esse SHA, em saída nova. Exigir conclusão
   antes de disparar os agentes pelo procedimento do host. O helper verifica
   vínculos, projeções, contagens e ausência nos caminhos futuros declarados;
   não prova cronologia externa, cegamento, identidade/versionamento real ou
   qualidade dos alvos. Modelos internos desconhecidos continuam null; não
   qualificar a cadeia por versão inventada ou por simples `verify` positivo.
3. Copiar o módulo aprovado para snapshot fora do projeto candidato, manter
   versão/hash esperado em controle do avaliador. Executar Python isolado `-I`;
   não importar/testar/rodar código candidato na avaliação de dados. Testes do
   avaliador são desenvolvimento confiável separado, não score da tradução.
4. Adotar WMT24++ en-pt_BR na revisão pinada; controlar locale, licença, filtro,
   contexto documental e contaminação. Preservar `target`/IDs. Referência humana
   não é anotação MQM humana do candidato. Não instalar modelos por inferência.
   O [helper público](../../../scripts/translation_wmt24pp.py) prepara painel
   fonte-only e referências separadas; seguir a
   [spec diagnóstica](../../../rag/traducao/specs/WMT24PP-DIAGNOSTIC.spec.md).
   Isolar referências/raw do processo candidato e conferir IDs/ordem/SHA antes
   de pontuar. Baseline Marian bruto não representa pós-edição ou auditor LLM.
5. Separar development, holdout privado e domínio; manter fontes/famílias juntas,
   detectar duplicatas e revisar quase-duplicatas. Caso exposto vai para regressão,
   nunca para prova de teste cego. Corpus reservado anterior não é aberto por esta skill.
6. Calibrar juiz em contexto novo separado do autor: fonte antes do alvo, sem
   gold/distribuição/justificativa. Incluir traduções fluentes erradas e controles
   válidos; nove estratos, campos/evidências/bindings e incerteza explícita. Selar P
   antes de D/gold/pontuação. Registrar modelo/versão reais; desconhecido fica null.
7. Produzir referência e revisão MQM bilíngue competentes para candidato público
   e domínio, contexto e todos os samples do plano. No perfil textual vincular
   cada alvo aos bytes UTF-8 e documento original ao SHA. PDF exige prova visual
   própria e não pode qualificar aqui por extração/declaração de texto.
   BLEU/chrF e rascunho MQM com campos null não são erros humanos observados.
   Comparar documentos/famílias disponíveis com o mínimo por endpoint; o
   conjunto público escolhido sozinho não satisfaz o perfil de 302 clusters.
8. Montar recibo final `translation-maturity-contract-v1`: scope, en/pt-BR,
   cases/decisions/quality/frozen_basis com paths relativos+SHA e provenance.
   `quality=null` ou `frozen_basis=null` é legítimo para diagnóstico incompleto,
   sem preencher aprovações fictícias. Seguir campos fechados do módulo/testes.
9. Executar no host confiável, com SHA esperados obtidos dos controles aprovados:

   ```sh
   python3 -I /CAMINHO/EXTERNO/translation_maturity.py \
     --contract /EVIDENCIAS/contract.json --contract-sha256 SHA_CONTRATO \
     --tool-sha256 SHA_FERRAMENTA --output /SAIDA_NOVA/report.json
   ```

   Caminhos/SHA acima são placeholders; usar arquivos existentes e diretório de
   saída já criado. Nunca calcular confiança só do hash fornecido pelo candidato.
10. Interpretar exit0 como qualificação dentro do escopo declarado, exit3 como
    não qualificado, exit2 como recusa. Reportar TP/TN/FP/FN/incerteza, clusters,
    intervalos, qualidade separada e motivos; nenhum percentil/maturidade global
    fabricado. Não remover críticos ou retestar holdout indefinidamente até passar.
11. Emitir parecer adversarial com achados, tentativas, correções e limitações,
    revisar cálculo/corpus independentemente e registrar hashes/resultado no
    catálogo. Máximo três agentes ativos, sem subagentes adicionais. Um segundo
    agente do mesmo modelo não autentica independência ou competência humana.
12. Não alterar traduções, manifests históricos, fonte, política ou corpus.
    Não enviar documentos a APIs externas. Gates de produção, revisão competente
    e autorização de corpus permanecem separados. Dependência desconhecida é
    lacuna de evidência; não é prova de que toda tradução está errada.
