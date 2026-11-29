# Framework de parsers e contratos de extração

A configuração principal é [ParserConfig.xml](IPED/iped-app/resources/config/conf/ParserConfig.xml), com variações por perfil. O [registro extraído](catalogo/gerado/registros.md) mantém as ocorrências ativas e exclui os blocos comentados. Bibliotecas Tika, ferramentas externas e parsers locais coexistem; presença de classe no clone não garante ativação no perfil.

## Herança real do snapshot

- [StandardParser](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/standard/StandardParser.java#L67) estende `CompositeParser`.
- [RawStringParser](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/standard/RawStringParser.java#L43) estende `AbstractParser`; não é subclasse de StandardParser.
- [AbstractDBParser](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/AbstractDBParser.java#L47) estende `AbstractParser`.
- [SQLite3DBParser](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/sqlite/SQLite3DBParser.java#L54) estende `AbstractDBParser`; WhatsApp, Telegram e Threema herdam essa base.
- [SQLite3Parser](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/sqlite/SQLite3Parser.java#L48) é outro parser, estendendo `AbstractParser`.
- [MSGParser](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/MSGParser.java#L19) estende `OfficeParser`.
- Interfaces/adaptadores também podem implementar o contrato `Parser` diretamente.

A herança de todos os tipos está em [tipos.json](catalogo/dados/tipos.json). Bases/adaptadores não devem virar formatos de evidência ou classes ontológicas por herança mecânica.

## Detecção, dispatch e configuração

[SignatureTask](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/SignatureTask.java#L32) define o MIME detectado. [SetTypeTask](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/SetTypeTask.java#L21) define a extensão de tipo detectado. Esses campos são distintos.

[ParsingTask](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L139) prepara o ParseContext, incluindo o item, serviços de busca e extração incorporada. StandardParser coordena os parsers Tika e o fallback. `getSupportedTypes` é um contrato potencialmente condicionado por configuração/ambiente; parsers externos e Python podem formar o conjunto dinamicamente.

O catálogo registra:

1. declaração Java e retorno bruto de `getSupportedTypes`;
2. expansão conservadora das constantes/coleções estáticas;
3. bindings MIME e parâmetros dos XML ativos;
4. escritas MIME e emissões na classe do parser;
5. expressões que permanecem dinâmicas.

Ver [parsers.json](catalogo/dados/parsers.json), [registros](catalogo/gerado/registros.md) e [MIME](catalogo/gerado/tipos-mime.md). Um MIME de entrada, um MIME interno de saída e um prefixo de categoria têm papéis diferentes.

## Extração e criação de itens

`EmbeddedDocumentExtractor.parseEmbedded` é um callback para conteúdo incorporado/derivado. ParsingTask cria e agenda um subitem, interpreta IDs virtuais e consome metadados de controle. Um parser pode gerar zero, um ou vários subitens, conforme o tipo e a configuração.

Isso não implica que todo registro de domínio ganhe item próprio. Exemplos confirmados nos [capítulos de domínio](catalogo/README.md):

- buscas Chrome podem aparecer apenas no relatório;
- EVTX agrupa vários registros por item;
- OFX/OFC emitem planilha derivada;
- contatos/calendário podem manter campos somente no HTML;
- anexos de mensagens podem ser referenciados por consulta a itens preexistentes;
- UFED reconstrói objetos do container criado pelo reader XML.

## Saídas e relações

`ContentHandler`/XHTMLContentHandler produzem eventos SAX para extração/apresentação; a cadeia de handlers obtém texto indexável. Não é correto afirmar que todo XHTML é armazenado integralmente como o campo de conteúdo Lucene.

`Metadata` é o mapa Tika multivalorado. `ExtraProperties` fornece nomes de chaves e propriedades, enquanto `extraAttributes` é um mapa distinto do item. IndexItem normaliza e serializa uma projeção desses valores.

`linkedItems` pode conter uma consulta de busca por hash, track ID, caminho ou outro critério. Não é chave estrangeira universal; resultados aproximados ou múltiplos exigem proveniência da regra.

Os contratos de emissão, consumo, persistência e transformação estão em [núcleo/proveniência](catalogo/nucleo-proveniencia-grafo.md). Os [apêndices](catalogo/gerado/README.md) localizam as classes, campos, getters e pontos de escrita de cada família.
