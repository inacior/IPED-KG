# Modelo comum: item, propriedades e projeções

O contrato real está em [IItemReader](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L21), [IItem](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L32) e [Item](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/Item.java#L72). O catálogo completo de métodos e campos está no [inventário da API](catalogo/gerado/iped-api.md) e do [engine](catalogo/gerado/iped-engine.md); não reproduzimos interfaces Java aproximadas.

## Estado comum

O item conserva identificador local, pai, ordem do subitem, caminho, nome, extensão original, extensão detectada, MIME, tamanho, hash disponível, quatro datas, categoria, fonte, flags forenses e acesso ao conteúdo. A implementação acrescenta estado de processamento, localização do conteúdo, previews e atributos temporários.

`getHash()` não significa obrigatoriamente MD5. Os algoritmos e atributos adicionais dependem de HashTask/configuração; não há os getters universais `getSha1/getSha256/getSha512` apresentados na antiga nota.

`evidenceUUID` corresponde à fonte. Não é automaticamente UUID de caso. A cadeia `parentId` descreve a árvore de itens; anexos, citações, arquivos compartilhados e identidade são relações diferentes.

## Três locais de informação

1. Atributos básicos e estado do Item.
2. `Metadata` do Tika, acessível por `getMetadata()`, com nomes e valores de parser.
3. `extraAttributes`, acessível por `getExtraAttributeMap()`, com resultados de tarefas e outros atributos.

`ExtraProperties` é vocabulário de constantes, não um quarto mapa e não sinônimo de extraAttributes. A escrita original e a transformação para o índice devem ser rastreadas. Os [pontos de projeção](catalogo/gerado/propriedades.md) preservam chave/operação/origem; o [capítulo de núcleo](catalogo/nucleo-proveniencia-grafo.md) explica normalizações, remoções e tipos de indexação.

## Vocabulários transversais

- BasicProps: item, fonte, hierarquia, datas, hash, MIME e estado forense.
- ExtraProperties: comunicações, conversas, contatos/contas, anexo, localização, UFED, referências a itens e resultados de análise.
- MediaTypes: tipos comuns e relação de supertipos MIME, incluindo modelos UFED.
- Metadados Tika e prefixos por parser/formato: contratos que também dependem das bibliotecas e dos fluxos de normalização.

Todos os nomes exatos e inicializadores estão no [inventário](catalogo/gerado/iped-api.md). Chaves como `Communication:Date` podem ter aliases em constantes; nomes parecidos não devem ser unidos sem verificar produtor/consumidor.

## Modelos intermediários e objetos dinâmicos

Mensagens, contas e contatos têm modelos próprios por aplicativo. UFED combina subclasses especializadas, mapas genéricos e modelos relacionados. Browsers, EventTranscript, Timeline, LNK, P2P e GDrive conservam DTOs/beans que nem sempre são projetados por completo no índice.

Uma coleção Java não define cardinalidade OWL. Um primitivo Java pode conter valor padrão quando a entrada não fornece o dado. Metadado, campo do objeto, coluna SQL e texto renderizado precisam conservar representações próprias.

## Implicações para o grafo

- Separar EvidenceItem, ArtifactRecord, Representation e ExtractionActivity.
- Identificadores de caso/fonte/item/aplicativo devem ter escopo explícito.
- Distinguir hierarquia, derivação, referência, resolução aproximada e equivalência.
- Preservar origem, valor original, transformação e semântica de cada timestamp.
- Registrar campos que ficam somente na apresentação e os que não são persistidos.

O [contrato de modelagem](catalogo/contrato-modelagem.md) confronta essas decisões com todas as classes e propriedades da ontologia preliminar. O [catálogo por domínio](data-catalog.md) localiza modelos e relações específicos.

As antigas consultas com pseudo-prefixos `basic:*`/`extra:*` e operadores `==` foram removidas: não definiam um contrato de consulta IPED verificado.
