# parsers-database: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.parsers.database.EDBParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L42) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1938967091470933178L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L47) |
| `EDB` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-edb") ⇒ application/x-edb` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L49) |
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(EDBParser.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L51) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `Collections.singleton(EDB)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L52) |
| `TOOL_NAME` (static) | `String` | scalar-or-object | `"esedbexport" ⇒ esedbexport` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L53) |
| `OUT_SUFFIX` (static) | `String` | scalar-or-object | `".export" ⇒ .export` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L54) |
| `tested` (static) | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L55) |
| `TABLE_PREFIX` (static) | `String` | scalar-or-object | `"Table" ⇒ Table` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L56) |
| `rawParser` | `RawStringParser` | scalar-or-object | `new RawStringParser()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L58) |
| `TOOL_PATH_PROP` (static) | `String` | scalar-or-object | `TOOL_NAME + ".path" ⇒ esedbexport.path` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L60) |
| `TOOL_PATH` | `String` | scalar-or-object | `System.getProperty(TOOL_PATH_PROP, "")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L61) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L82). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parse` | `tableMetadata.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `TABLE_PREFIX + "-" + table.getName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L126) |
| `parse` | `tableMetadata.set` | `isDecodedData` | `Boolean.TRUE.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L127) |
| `parse` | `tableMetadata.set` | `Indexer-Content-Type` | `"application/x-webcache-table"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L130) |
| `parse` | `extractor.parseEmbedded` | `is` | `xhtml, tableMetadata, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L135) |
| `processTable` | `meta.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L203) |
| `processTable` | `extractor.parseEmbedded` | `is` | `handler, meta, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L205) |

## iped.parsers.database.MSAccessParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L67) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `3632017735942270181L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L69) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `Collections.singleton(MediaType.application("x-msaccess"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L70) |
| `ACCESS_MIME_TYPE` (static) | `String` | scalar-or-object | `"application/x-msaccess" ⇒ application/x-msaccess` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L71) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L75). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parse` | `metadata.set` | `HttpHeaders.CONTENT_TYPE` | `ACCESS_MIME_TYPE` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L93) |
| `parse` | `metadata.remove` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L94) |
| `parse` | `metadata.set` | `prop.getName()` | `prop.getValue().toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L96) |
| `parse` | `metadata.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `((PackageContent)content).getPrettyName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L163) |
| `parse` | `embeddedParser.parseEmbedded` | `blobStream` | `xhtml, meta, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L167) |
| `parse` | `embeddedParser.parseEmbedded` | `new ByteArrayInputStream((byte[])value)` | `xhtml, new Metadata(), true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L179) |

## iped.parsers.database.XBaseParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/XBaseParser.java#L42) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `Collections.singleton(MediaType.application("x-dbf"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/XBaseParser.java#L44) |
| `DBF_MIME_TYPE` (static) | `String` | scalar-or-object | `"application/x-dbf" ⇒ application/x-dbf` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/XBaseParser.java#L45) |
| `serialVersionUID` (static) | `long` | scalar-or-object | `5305942120263605439L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/XBaseParser.java#L47) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/XBaseParser.java#L52). A expressão pode depender de configuração; não é uma lista avaliada.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `parse` | `reader.getField` | `i` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/XBaseParser.java#L65) |

## Testes e fixtures da família

Fixtures são listadas por caminho; não foram executadas nesta catalogação.

- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/database/EDBParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/database/EDBParserTest.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/database/MSAccessParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/database/MSAccessParserTest.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/database/XBaseParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/database/XBaseParserTest.java#L1)
