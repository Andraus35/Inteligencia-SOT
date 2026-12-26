---
document_id: DOC-PESQ-LOOP-001
project: AGENTE_TRADING_FRACTAL_BTC
version: 1.0
created_at: 2026-12-26
status: READY_FOR_REVIEW
rule: DOC-GOV-PESQ-01
scope: técnica de loop de agente; rodada curta
---

# PESQUISA LOOP 001 — RALPH LOOP

## 1. Resposta curta

O “Ralph loop” repete um mesmo comando a um agente, com contexto novo a cada volta e o estado guardado em arquivos. As fontes tratam de **programação**; não encontrei uso descrito em pesquisa metodológica.

## 2. Buscas

2026-12-26; busca web e leitura TinyFish. Termos: Ralph Wiggum loop, Geoffrey Huntley, condições de parada, riscos, limites de iteração, aprovação humana. Nenhum código foi instalado ou executado.

## 3. Fontes

| ID | Fonte | Leitura | Sustenta | Não sustenta |
|---|---|---|---|---|
| L1 | Huntley, [Ralph Wiggum as a “software engineer”](https://ghuntley.com/ralph/), 2025 | lida | Uma tarefa por volta; plano e especificações em arquivos; verificação automática como freio; o resultado exige ajuste humano. | Uso em pesquisa. O autor diz que não o usaria em base de código existente e usa muitos subagentes. |
| L2 | Thoughtworks, [Radar: Ralph loop](https://www.thoughtworks.com/en-us/radar/techniques/ralph-loop), 2026 | lida | Contexto novo a cada volta evita degradação; custo alto em tokens; classificado como “Assess” (avaliar). | Maturidade para adoção ampla. |
| L3 | [Plugin Ralph Loop](https://claude.com/plugins/ralph-loop) | só o resumo da busca | Há versão por hook, com limite de iterações e sinal de conclusão. | Comportamento atual do plugin. |

Nível pelo protocolo comum: `EDUCACIONAL` para as três; nenhuma prova eficácia.

## 4. Cobertura temática

Alinhamento macro, micro, relação macro–micro, reversão, continuação, intraconfluência e interconfluência: **não se aplicam** a um roteiro de trabalho.

## 5. O que foi adotado

- Uma tarefa por rodada, sessão nova, estado nos arquivos do corpus.
- Condições de parada e pontos que dependem do usuário.
- CI e gate como freio, sabendo que não avaliam conteúdo.

Não adotado: laço sem fim, execução sem permissões, muitos subagentes (limite do usuário: 2) e alteração do Harness.

## 6. Limites

Rodada curta; três fontes. Não encontrar não prova que não exista.

## 7. Complemento (DEC-AT-016)

A homologação pelo próprio loop **não tem apoio** nas fontes lidas; L1 relata que o resultado exige ajuste humano. É decisão do usuário, com o risco declarado. Mitigações adotadas: estado distinto (`APPROVED_BY_LOOP`), releitura contra checklist e parada em lacuna que mude conclusão.
