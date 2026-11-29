# IPED: arquitetura e catálogo para o grafo de conhecimento

O objetivo deste diretório é levantar a estrutura de dados do IPED para construir o esquema do grafo deste projeto, sem população com evidências de um caso. O código oficial está no [clone local](IPED/), fixado no commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5` (23/10/2026), versão `4.4.0-SNAPSHOT`.

**Comece pelo [catálogo técnico completo do snapshot](catalogo/README.md).** Ele reúne os capítulos de engenharia e os inventários de código com links permanentes de arquivo e linha.

## Documentação principal

- [Núcleo, proveniência, índice e grafo operacional](catalogo/nucleo-proveniencia-grafo.md): IItem, Metadata, IDs, hierarquia, GraphTask, detectores, cripto, OFX/OFC e perdas de projeção.
- [Comunicações](catalogo/comunicacoes.md): UFED, mensagens, conversas, participantes, contas, contatos, chamadas, anexos, apps, e-mail e vCard.
- [Artefatos](catalogo/artefatos.md): browsers, Windows, bancos, nuvem, P2P, arquivos, documentos, mídia, localização e segurança.
- [Contrato de modelagem](catalogo/contrato-modelagem.md): distinções necessárias ao grafo e revisão das 19 classes e 22 propriedades da ontologia preliminar.
- [Inventário por módulo/família](catalogo/gerado/README.md): tipos Java, campos, enums, getters e locais de projeção.
- [Registro de parsers/tarefas](catalogo/gerado/registros.md), [propriedades](catalogo/gerado/propriedades.md), [MIME](catalogo/gerado/tipos-mime.md) e [extensões](catalogo/gerado/extensoes.md).

A análise cobre 1.336 fontes Java do clone por árvores sintáticas, com 1.550 tipos nomeados e 9.172 campos/constantes de produção. Esses totais incluem infraestrutura; não representam a quantidade de classes ontológicas. Método, denominadores e limites estão no [manifesto e guia do catálogo](catalogo/README.md).

## Arquitetura em uma leitura

O IPED combina nove módulos Maven: api, engine, parsers, carvers, viewers, geo, utils, bfac e app. Leitores criam itens, tarefas detectam tipos e enriquecem conteúdo, parsers produzem modelos/texto/metadados/subitens, e o índice persiste uma projeção desses resultados.

Não há um único modelo Java universal de mensagem, endereço ou carteira. Campos de objetos intermediários, metadados de item, apresentações HTML/XLS e relações derivadas precisam ser catalogados separadamente. O [overview](repository-overview.md) apresenta esse percurso.

## Notas temáticas revisadas

Os endereços antigos foram preservados, mas seu conteúdo foi revisto para remover exemplos e contratos incorretos:

- [Framework e dispatch de parsers](parser-architecture.md).
- [Chats e mensagens](chat-message-parsers.md).
- [E-mail](email-parsers.md).
- [Modelo comum](data-model.md).
- [Pipeline](processing-pipeline.md).
- [Índice temático de dados](data-catalog.md).

## Snapshot, licença e reprodução

A licença é [GPLv3 com permissões adicionais](IPED/LICENSE.txt). As referências remotas fixam o commit analisado; o checkout atual é shallow e aninhado, sem registro como submódulo.

A ferramenta [gerar_catalogo.py](catalogo/ferramentas/gerar_catalogo.py) usa Python 3.9+ e JDK 17+ para analisar sintaxe sem compilar/executar o IPED. A reprodução, validação de hashes e arquivos de dados estão no [guia do catálogo](catalogo/README.md#reproduzir-e-conferir).
