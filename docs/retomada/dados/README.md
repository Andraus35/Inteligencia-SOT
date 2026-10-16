# Dados privados de retomada T3

Repositório existente: **Andraus35/Inteligencia-SOT**, privado confirmado em16/10/2026.
Branch de armazenamento: **dados/retomada-t3-20261016-v1**.
Este ramo distribui artefatos; não substitui o main nem implementa o novo revisor.
Nenhum repositório auxiliar Inteligencia-SOT-dados é necessário.

## Conteúdo e estado real

- OCR `rag/traducao/work/ocr-region-projection-20261015/package-v1`.
- Referência `rag/traducao/work/book-block-validation-20261014/tradutor/bilingual-reference-revision1.json` e glossário candidato.
- PDFs disponíveis (partes1/3/5/6 e dois recortes), pacote T3 v2 e provas selecionadas.
- Handoff da origem e cópias documentais para integração, sem substituir governança.

Fonte/inventário/glossário/referência continuam sujeitos à revisão competente;
nenhum novo piloto, gold ou corpus aprovado. Partes2/4 ainda faltam.
O revisor bilíngue técnico especializado continua PAUSADO/PENDENTE; não há
revisor humano designado. Ver HANDOFF-ORIGEM.md. O pacote não inclui modelos,
Docker, todas as runs nem um snapshot completo do sistema.

A autenticação disponível permitiu Git e API de metadados, mas o envio de anexos
à Release falhou com HTTP401 em uploads.github.com. Por isso, os dados foram
colocados neste ramo privado, sem alterar main/HEAD/índice/arquivos locais.
Os maiores pacotes estão divididos em partes de no máximo24MiB. Conferir hashes.

## Transferência conferida

Conteúdo do commit9591bf4169269960da50c65c5140c8b6f1827872 baixado novamente
por fetch em repositório bare temporário vazio:19 arquivos publicados conferidos,
7 pacotes recompostos e789 membros internos reabertos e verificados por SHA256.
Tentativa de reutilizar saída existente foi recusada sem alteração dos pacotes.
Ver RECIBO-TRANSFERENCIA.json, que se refere ao commit do conteúdo validado;
a inclusão posterior deste recibo/documentação não modifica os pacotes.

## Restaurar em outra sessão sem trocar de branch

No checkout EXISTENTE, conferir privacidade e preservar git status. Requer Git
com acesso ao mesmo repositório privado. Os comandos abaixo não fazem checkout,
merge, reset, clean ou push. Usar caminhos temporários novos.

```sh
git fetch origin refs/heads/dados/retomada-t3-20261016-v1:refs/remotes/origin/dados/retomada-t3-20261016-v1
git archive --format=tar --output=/tmp/retomada-t3-dados.tar refs/remotes/origin/dados/retomada-t3-20261016-v1 docs/retomada/dados
mkdir /tmp/retomada-t3-dados
tar --keep-old-files --no-same-owner --no-same-permissions -xf /tmp/retomada-t3-dados.tar -C /tmp/retomada-t3-dados
cd /tmp/retomada-t3-dados/docs/retomada/dados
sha256sum -c SHA256SUMS-PARTES
```

Inspecionar o script de recomposição antes de executá-lo. Ele valida partes,
recusa saída já existente e só recompõe arquivos; não extrai nem executa os dados.

```sh
python3 recompor-pacotes.py --output /tmp/retomada-t3-pacotes
cd /tmp/retomada-t3-pacotes
sha256sum -c SHA256SUMS
```

Ler **RESTAURAR.md** para extrair em staging novo e comparar inventario.json
antes de copiar ao checkout. Caminhos existentes com bytes diferentes são
conflitos: não sobrescrever. Os documentos em contexto-documental-origem/ são
cópias para revisão do diff; seu destino não é substituir masters automaticamente.
O RESTAURAR.md preserva a proposta inicial de Release; **o transporte efetivo é
este ramo**, que contém os mesmos sete arquivos recompostos e conferidos.
O main remoto avançou desde a origem; integrar código/documentos separadamente.

Entrada final após integração dos dados:
`rag/traducao/work/t3-review-ready-20261016-v2/INICIAR-AQUI.md`.
Não perguntar novamente idiomas: inglês→pt-BR. A frase sobre volatilidade já foi
escolhida; sua aprovação limitada não libera o piloto. Revisão humana crítica e
aprovação do glossário/referência continuam pendentes.
