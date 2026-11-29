# parsers-util: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.parsers.util.BeanMetadataExtraction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L44) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(BeanMetadataExtraction.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L46) |
| `prefix` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L48) |
| `mimeType` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L49) |
| `nameProperty` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L50) |
| `expandChildBeansLevel` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L51) |
| `isLocalTime` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L52) |
| `identifiedTimeZone` | `TimeZone` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L53) |
| `elparser` | `ExpressionParser` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L55) |
| `beanClassesToExtract` | `ArrayList<Class>` | collection | `new ArrayList<Class>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L57) |
| `excludeProperties` | `HashMap<Class, List<String>>` | map | `new HashMap<Class, List<String>>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L58) |
| `nameProperties` | `HashMap<Class, String>` | map | `new HashMap<Class, String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L59) |
| `referencedQuery` | `HashMap<Class, String>` | map | `new HashMap<Class, String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L60) |
| `collectionPropertiesToMergeMap` | `HashMap<Class, Set<String>>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L62) |
| `propertyNameMapping` | `HashMap<Class, HashMap<String, String>>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L63) |
| `transformationMapping` | `HashMap<Class, ArrayList<String[]>>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L64) |
| `level` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L66) |
| `parseContext` | `ParseContext` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L67) |

Getters sem parâmetros (incluem propriedades computadas): [getNameProperty()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L367) → `String`; [isLocalTime()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L421) → `boolean`.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `extractEmbedded` | `entryMetadata.set` | `Indexer-Content-Type` | `mimeType` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L124) |
| `extractEmbedded` | `entryMetadata.set` | `HttpHeaders.CONTENT_TYPE` | `mimeType` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L125) |
| `extractEmbedded` | `entryMetadata.set` | `isDecodedData` | `Boolean.TRUE.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L126) |
| `extractEmbedded` | `entryMetadata.set` | `size` | `""` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L127) |
| `extractEmbedded` | `entryMetadata.set` | `bean:className` | `bean.getClass().getCanonicalName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L128) |
| `extractEmbedded` | `entryMetadata.add` | `linkedItems` | `parseQuery(resolvedReferencedQuery, bean)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L156) |
| `extractEmbedded` | `entryMetadata.add` | `strings[0]` | `parseQuery(strings[1], bean)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L164) |
| `extractEmbedded` | `entryMetadata.add` | `TikaCoreProperties.TITLE` | `name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L194) |
| `extractEmbedded` | `entryMetadata.add` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L195) |
| `extractEmbedded` | `entryMetadata.add` | `TikaCoreProperties.TITLE` | `metadataName` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L235) |
| `extractEmbedded` | `entryMetadata.add` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `metadataName` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L236) |
| `extractEmbedded` | `entryMetadata.set` | `IpedEmbeddeFolder` | `"true"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L254) |
| `extractEmbedded` | `entryMetadata.set` | `parentVirtualIdentifier` | `Integer.toString(parentSeq)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L257) |
| `extractEmbedded` | `entryMetadata.set` | `itemVirtualIdentifier` | `Integer.toString(seq)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L258) |
| `extractEmbedded` | `extractor.parseEmbedded` | `new EmptyInputStream()` | `handler, entryMetadata, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L259) |
| `fillMetadataForNonBeanValue` | `entryMetadata.add` | `metadataName` | `DateUtil.dateToString((Date)value)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L291) |
| `fillMetadataForNonBeanValue` | `entryMetadata.add` | `metadataName` | `value.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L293) |

## iped.parsers.util.BeanMetadataExtraction$ChildParams

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L102) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `value` | `Object` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L103) |
| `pd` | `PropertyDescriptor` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L104) |

## iped.parsers.util.CharCountContentHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/CharCountContentHandler.java#L31) · herda `EmbeddedContentHandler` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `charCount` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/CharCountContentHandler.java#L33) |

Getters sem parâmetros (incluem propriedades computadas): [getCharCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/CharCountContentHandler.java#L45) → `int`.

## iped.parsers.util.ChildPornHashLookup

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ChildPornHashLookup.java#L9) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `lookupProviders` (static) | `ArrayList<LookupProvider>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ChildPornHashLookup.java#L11) |

## iped.parsers.util.ChildPornHashLookup$LookupProvider

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ChildPornHashLookup.java#L77) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.util.ComputeThumb

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ComputeThumb.java#L5) · herda `—` · implementa `Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ComputeThumb.java#L10) |

## iped.parsers.util.ConversationConstants

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ConversationConstants.java#L3) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `DIRECTION_INCOMING` (static) | `String` | scalar-or-object | `"Incoming" ⇒ Incoming` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ConversationConstants.java#L5) |
| `DIRECTION_OUTGOING` (static) | `String` | scalar-or-object | `"Outgoing" ⇒ Outgoing` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ConversationConstants.java#L6) |

## iped.parsers.util.CorruptedCarvedException

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/CorruptedCarvedException.java#L5) · herda `TikaException` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/CorruptedCarvedException.java#L10) |

## iped.parsers.util.DelegatingConnection

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L40) · herda `—` · implementa `Connection`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `delegate` | `Connection` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L42) |

Getters sem parâmetros (incluem propriedades computadas): [getDelegate()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L48) → `Connection`; [getAutoCommit()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L113) → `boolean`; [getCatalog()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L118) → `String`; [getClientInfo()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L123) → `Properties`; [getHoldability()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L133) → `int`; [getMetaData()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L138) → `DatabaseMetaData`; [getTransactionIsolation()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L143) → `int`; [getTypeMap()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L148) → `Map<String, Class<?>>`; [getWarnings()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L153) → `SQLWarning`; [isClosed()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L158) → `boolean`; [isReadOnly()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L163) → `boolean`; [getSchema()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L306) → `String`; [getNetworkTimeout()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/DelegatingConnection.java#L321) → `int`.

## iped.parsers.util.EmbeddedItem

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/EmbeddedItem.java#L3) · herda `EmbeddedParent` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.util.EmbeddedParent

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/EmbeddedParent.java#L3) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `obj` | `Object` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/EmbeddedParent.java#L6) |

Getters sem parâmetros (incluem propriedades computadas): [getObj()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/EmbeddedParent.java#L8) → `Object`.

## iped.parsers.util.EsedbManager

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/EsedbManager.java#L24) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `esedbLibrary` (static) | `EsedbLibrary` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/EsedbManager.java#L25) |
| `loadFailed` (static) | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/EsedbManager.java#L26) |
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(EsedbManager.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/EsedbManager.java#L28) |

Getters sem parâmetros (incluem propriedades computadas): [getEsedbLibrary()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/EsedbManager.java#L63) → `EsedbLibrary`.

## iped.parsers.util.ExportFolder

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ExportFolder.java#L3) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getExportPath()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ExportFolder.java#L5) → `String`.

## iped.parsers.util.HashUtils

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/HashUtils.java#L10) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `zeroLengthHashes` (static) | `HashSet<String>` | collection | `new HashSet<>(Arrays.asList("d41d8cd98f00b204e9800998ecf8427e", "da39a3ee5e6b4b0d3255bfef95601890afd80709", "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855", "cf83e1357eefb8bdf1542850d66d8007d620e4050b5715dc83f4a921d36ce9ce47d0d13c5d85f2b0ff8318d2877eec2f63b931bd47417a81a538327af927da3e", "31d6cfe0d16ae931b73c59d7e0c089c0"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/HashUtils.java#L12) |

## iped.parsers.util.ISO6709Converter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ISO6709Converter.java#L5) · herda `ISO6709Extractor` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ISO6709Converter.java#L10) |

## iped.parsers.util.ISO6709Extractor

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ISO6709Extractor.java#L30) · herda `—` · implementa `Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ISO6709Extractor.java#L31) |
| `ISO6709_PATTERN` (static) | `Pattern` | scalar-or-object | `Pattern.compile("\\A([-+])(\\d{2,6})(\\.\\d+)?([-+])(\\d{3,7})(\\.\\d+)?")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ISO6709Extractor.java#L34) |

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `extract` | `m.set` | `Metadata.LATITUDE` | `lat` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ISO6709Extractor.java#L46) |
| `extract` | `m.set` | `Metadata.LONGITUDE` | `lng` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ISO6709Extractor.java#L47) |

## iped.parsers.util.IgnoreContentHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/IgnoreContentHandler.java#L32) · herda `—` · implementa `ContentHandler`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.util.IgnoreCorruptedCarved

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/IgnoreCorruptedCarved.java#L10) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.util.IndentityHtmlParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/IndentityHtmlParser.java#L23) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `HTML_SCHEMA` (static) | `Schema` | scalar-or-object | `new HTMLSchema()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/IndentityHtmlParser.java#L28) |

## iped.parsers.util.IndentityHtmlParser$XHTMLDowngradeHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/IndentityHtmlParser.java#L64) · herda `ContentHandlerDecorator` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `IGNORE_ELEMENTS` (static) | `Set<String>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/IndentityHtmlParser.java#L65) |

## iped.parsers.util.ItemInfo

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L32) · herda `—` · implementa `Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L37) |
| `child` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L39) |
| `id` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L39) |
| `bookmarks` | `Collection<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L40) |
| `categories` | `Collection<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L41) |
| `path` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L42) |
| `hash` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L42) |
| `carved` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L43) |
| `known` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L44) |

Getters sem parâmetros (incluem propriedades computadas): [getId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L62) → `int`; [getPath()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L70) → `String`; [getChild()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L82) → `int`; [getBookmarks()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L90) → `Collection<String>`; [getCategories()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L94) → `Collection<String>`; [isCarved()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L98) → `boolean`; [isKnown()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L102) → `boolean`; [getHash()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ItemInfo.java#L114) → `String`.

## iped.parsers.util.LRUCache

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/LRUCache.java#L6) · herda `LinkedHashMap<K, V>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1991785631453545826L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/LRUCache.java#L7) |
| `maxSize` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/LRUCache.java#L8) |

## iped.parsers.util.LimitedContentHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/LimitedContentHandler.java#L30) · herda `DefaultHandler` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `tag` | `Serializable` | scalar-or-object | `UUID.randomUUID()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/LimitedContentHandler.java#L35) |
| `writeLimit` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/LimitedContentHandler.java#L40) |
| `writeCount` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/LimitedContentHandler.java#L45) |
| `writer` | `StringBuilder` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/LimitedContentHandler.java#L47) |
| `pattern` (static) | `Pattern` | scalar-or-object | `Pattern.compile("[\\xA0\\x00\\s]+")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/LimitedContentHandler.java#L69) |

## iped.parsers.util.LimitedContentHandler$WriteLimitReachedException

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/LimitedContentHandler.java#L129) · herda `SAXException` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-1850581945459429943L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/LimitedContentHandler.java#L132) |
| `tag` | `Serializable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/LimitedContentHandler.java#L135) |

## iped.parsers.util.Messages

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Messages.java#L10) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `BUNDLE_NAME` (static) | `String` | scalar-or-object | `"iped-parsers-messages" ⇒ iped-parsers-messages` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Messages.java#L12) |
| `RESOURCE_BUNDLE` (static) | `ResourceBundle` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Messages.java#L14) |

## iped.parsers.util.MetadataUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L44) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `typesMap` (static) | `Map<String, Class<?>>` | map | `Collections.synchronizedMap(new TreeMap<String, Class<?>>(StringUtil.getIgnoreCaseComparator()))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L46) |
| `generalKeys` (static) | `Set<String>` | collection | `getGeneralKeys()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L48) |
| `commonKeys` (static) | `Set<String>` | collection | `getCommonKeys()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L50) |
| `compositeProps` (static) | `Map<String, Property>` | map | `getCompositeProps()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L52) |
| `keysToIgnore` (static) | `Set<String>` | collection | `getIgnoreKeys()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L54) |
| `ignorePreviewMetas` (static) | `Set<String>` | collection | `getIgnorePreviewMetas()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L56) |
| `renameMap` (static) | `Map<String, String>` | map | `getRenameMap()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L58) |
| `renameOrRemoveMap` (static) | `Map<String, String>` | map | `getRenameOrRemoveMap()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L60) |
| `singleValueKeys` (static) | `Set<String>` | collection | `getSingleValKeys()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L62) |
| `metaCaseMap` (static) | `Map<String, String>` | map | `getMetaCaseMap()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L64) |
| `BASIC_MAIL_HEADERS` (static) | `Set<String>` | collection | `getBasicHeaders()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L66) |
| `RAW_MAIL_HEADERS` (static) | `Set<String>` | collection | `getRawMailHeaders()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L68) |
| `emailPattern` (static) | `Pattern` | scalar-or-object | `Pattern.compile("[0-9a-zA-Z\\+\\.\\_\\%\\-\\#\\!]+\\@[0-9a-zA-Z\\-\\.]+")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L70) |
| `customMetadataPrefixes` (static) | `Set<String>` | collection | `Collections.newSetFromMap(new ConcurrentHashMap<>())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L72) |

Getters sem parâmetros (incluem propriedades computadas): [getMetadataTypes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L74) → `Map<String, Class<?>>`; [getBasicHeaders()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L92) → `Set<String>`; [getRawMailHeaders()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L100) → `Set<String>`; [getMetaCaseMap()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L127) → `Map<String, String>`; [getSingleValKeys()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L161) → `Set<String>`; [getRenameMap()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L173) → `Map<String, String>`; [getRenameOrRemoveMap()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L187) → `Map<String, String>`; [getIgnorePreviewMetas()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L195) → `Set<String>`; [getGeneralKeys()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L205) → `Set<String>`; [getCompositeProps()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L264) → `Map<String, Property>`; [getCommonKeys()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L297) → `Set<String>`; [getIgnoreKeys()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L350) → `Set<String>`.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `addCustomMetadataPrefix` | `customMetadataPrefixes.add` | `metaPrefix` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L89) |
| `fillRecipientAddress` | `metadata.add` | `Message.MESSAGE_RECIPIENT_ADDRESS` | `matcher.group()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L122) |
| `getIgnoreKeys` | `ignoredMetadata.add` | `File Name` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L352) |
| `getIgnoreKeys` | `ignoredMetadata.add` | `File Modified Date` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L353) |
| `getIgnoreKeys` | `ignoredMetadata.add` | `File Size` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L354) |
| `getIgnoreKeys` | `ignoredMetadata.add` | `itemVirtualIdentifier` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L355) |
| `getIgnoreKeys` | `ignoredMetadata.add` | `parentVirtualIdentifier` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L356) |
| `getIgnoreKeys` | `ignoredMetadata.add` | `hasChildren` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L357) |
| `removeIgnorable` | `metadata.remove` | `key` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L364) |
| `removeIgnorable` | `metadata.remove` | `key` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L370) |
| `removeIgnorable` | `metadata.remove` | `key` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L381) |
| `removeIgnorable` | `metadata.add` | `key` | `val` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L383) |
| `normalizeMetadata` | `metadata.remove` | `null` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L391) |
| `normalizeMetadata` | `metadata.set` | `thumbnailBase64` | `""` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L415) |
| `removeDuplicateKeys` | `metadata.remove` | `p.getName()` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L435) |
| `removeDuplicateKeys` | `metadata.remove` | `exif:PageCount` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L442) |
| `normalizeGPSMeta` | `metadata.add` | `common:geo:locations` | `lat + ";" + lon` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L471) |
| `normalizeGPSMeta` | `metadata.remove` | `Metadata.LATITUDE.getName()` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L474) |
| `normalizeGPSMeta` | `metadata.remove` | `Metadata.LONGITUDE.getName()` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L475) |
| `normalizeGPSMeta` | `metadata.remove` | `ufed:Latitude` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L476) |
| `normalizeGPSMeta` | `metadata.remove` | `ufed:Longitude` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L477) |
| `normalizeGPSMeta` | `metadata.remove` | `ufed:Associated Location Latitude` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L478) |
| `normalizeGPSMeta` | `metadata.remove` | `ufed:Associated Location Longitude` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L479) |
| `normalizeGPSMeta` | `metadata.remove` | `Metadata.ALTITUDE.getName()` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L481) |
| `removeDuplicateValues` | `metadata.remove` | `key` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L497) |
| `removeDuplicateValues` | `metadata.add` | `key` | `val` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L499) |
| `normalizeCase` | `metadata.remove` | `key` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L518) |
| `normalizeCase` | `metadata.add` | `first` | `val` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L520) |
| `normalizeKeys2` | `metadata.remove` | `key` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L538) |
| `normalizeKeys2` | `metadata.add` | `newKey` | `val` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L540) |
| `normalizeKeys2` | `metadata.remove` | `key` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L554) |
| `normalizeMSGMetadata` | `metadata.set` | `Message-Subject` | `subject` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L566) |
| `normalizeMSGMetadata` | `metadata.set` | `Communication:Date` | `metadata.get(TikaCoreProperties.CREATED)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L569) |
| `normalizeMSGMetadata` | `metadata.set` | `Message.MESSAGE_FROM` | `value` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L580) |
| `normalizeMSGMetadata` | `metadata.remove` | `subject` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L583) |
| `normalizeMSGMetadata` | `metadata.remove` | `Message.MESSAGE_RAW_HEADER_PREFIX + meta` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L585) |
| `normalizeMSGMetadata` | `metadata.remove` | `Message.MESSAGE_FROM_NAME.getName()` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L589) |
| `normalizeMSGMetadata` | `metadata.remove` | `Message.MESSAGE_FROM_EMAIL.getName()` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L590) |
| `normalizeRecipients` | `metadata.remove` | `destMeta` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L606) |
| `normalizeRecipients` | `metadata.remove` | `recipMetaName.getName()` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L608) |
| `normalizeRecipients` | `metadata.remove` | `recipMetaDisplayName.getName()` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L609) |
| `normalizeRecipients` | `metadata.remove` | `recipMetaEmail.getName()` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L610) |
| `normalizeRecipients` | `metadata.add` | `destMeta` | `value` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L622) |
| `prefixBasicMetadata` | `metadata.remove` | `key` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L631) |
| `prefixBasicMetadata` | `metadata.add` | `ExtraProperties.GENERIC_META_PREFIX + key` | `val` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L633) |
| `includePrefix` | `metadata.remove` | `key` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L656) |
| `includePrefix` | `metadata.add` | `prefix + key` | `val` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L658) |
| `prefixCommonMetadata` | `metadata.remove` | `key` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L666) |
| `prefixCommonMetadata` | `metadata.add` | `ExtraProperties.COMMON_META_PREFIX + key` | `val` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L668) |
| `cleanHtmlMeta` | `metadata.remove` | `key` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L778) |
| `cleanHtmlMeta` | `metadata.add` | `newKey` | `val` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L780) |
| `clone` | `clone.add` | `key` | `val` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L809) |
| `renameKeys` | `metadata.remove` | `oldName` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L819) |
| `renameKeys` | `metadata.add` | `newName` | `val` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L822) |
| `renameKeys` | `metadata.remove` | `oldName` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L829) |
| `renameKeys` | `metadata.add` | `newName` | `val` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L835) |
| `removeExtraValsFromSingleValueKeys` | `metadata.set` | `key` | `values[values.length - 1]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L847) |
| `fixImageDimension` | `metadata.set` | `key` | `value` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L895) |

## iped.parsers.util.OCROutputFolder

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/OCROutputFolder.java#L6) · herda `—` · implementa `Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/OCROutputFolder.java#L11) |
| `staticPath` (static) | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/OCROutputFolder.java#L13) |
| `path` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/OCROutputFolder.java#L15) |

Getters sem parâmetros (incluem propriedades computadas): [getPath()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/OCROutputFolder.java#L25) → `File`.

## iped.parsers.util.OmitEmptyArraysTypeAdapterFactory

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/OmitEmptyArraysTypeAdapterFactory.java#L14) · herda `—` · implementa `TypeAdapterFactory`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.util.OmitEmptyArraysTypeAdapterFactory$<anonymous@26>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/OmitEmptyArraysTypeAdapterFactory.java#L26) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.util.P2PUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/P2PUtil.java#L14) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.util.PDFToImage

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L55) · herda `—` · implementa `Closeable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(PDFToImage.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L56) |
| `RESOLUTION_SCALE_RATIO` (static) | `float` | scalar-or-object | `72.0F` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L58) |
| `PDFBOX` (static) | `String` | scalar-or-object | `"pdfbox" ⇒ pdfbox` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L59) |
| `ICEPDF` (static) | `String` | scalar-or-object | `"icepdf" ⇒ icepdf` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L60) |
| `EXT` (static) | `String` | scalar-or-object | `"png" ⇒ png` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L61) |
| `PDFLIB_PROP` (static) | `String` | scalar-or-object | `"pdfToImg.pdfLib" ⇒ pdfToImg.pdfLib` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L63) |
| `RESOLUTION_PROP` (static) | `String` | scalar-or-object | `"pdfToImg.resolution" ⇒ pdfToImg.resolution` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L64) |
| `EXTERNAL_CONV_PROP` (static) | `String` | scalar-or-object | `"pdfToImg.externalConv" ⇒ pdfToImg.externalConv` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L65) |
| `EXTERNAL_CONV_MAXMEM_PROP` (static) | `String` | scalar-or-object | `"pdfToImg.maxMem" ⇒ pdfToImg.maxMem` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L66) |
| `PDFLIB` | `String` | scalar-or-object | `System.getProperty(PDFLIB_PROP, PDFBOX)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L68) |
| `RESOLUTION` | `int` | scalar-or-object | `Integer.valueOf(System.getProperty(RESOLUTION_PROP, "250"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L69) |
| `externalConversion` | `boolean` | scalar-or-object | `Boolean.valueOf(System.getProperty(EXTERNAL_CONV_PROP, "false"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L70) |
| `externalConvMaxMem` | `String` | scalar-or-object | `System.getProperty(EXTERNAL_CONV_MAXMEM_PROP, "512M")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L71) |
| `numPages` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L73) |
| `IMAGETYPE` | `int` | scalar-or-object | `BufferedImage.TYPE_BYTE_GRAY` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L74) |
| `input` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L76) |
| `document` | `PDDocument` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L78) |
| `pdfRenderer` | `PDFRenderer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L79) |
| `iceDoc` | `Document` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L81) |
| `rotation` | `float` | scalar-or-object | `0.0F` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L82) |

Getters sem parâmetros (incluem propriedades computadas): [getNumPages()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L102) → `int`.

## iped.parsers.util.PDFToImage$NoResourceCache

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToImage.java#L95) · herda `DefaultResourceCache` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.util.PDFToThumb

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToThumb.java#L23) · herda `—` · implementa `Closeable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `document` | `PDDocument` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PDFToThumb.java#L26) |

## iped.parsers.util.PhoneParsingConfig

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PhoneParsingConfig.java#L6) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `PHONE_PARSERS_KEY` (static) | `String` | scalar-or-object | `"iped.phoneParsersKey" ⇒ iped.phoneParsersKey` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PhoneParsingConfig.java#L8) |
| `PHONE_PARSERS_VAL_EXTERNAL` (static) | `String` | scalar-or-object | `"iped.PhoneParsers.external" ⇒ iped.PhoneParsers.external` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PhoneParsingConfig.java#L9) |
| `ufdrSourceReaderName` (static) | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PhoneParsingConfig.java#L11) |

Getters sem parâmetros (incluem propriedades computadas): [isExternalPhoneParsersOnly()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/PhoneParsingConfig.java#L17) → `boolean`.

## iped.parsers.util.RawISOConverter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/RawISOConverter.java#L15) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.util.ToCSVContentHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ToCSVContentHandler.java#L10) · herda `ToTextContentHandler` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `inTable` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ToCSVContentHandler.java#L12) |
| `inCell` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ToCSVContentHandler.java#L12) |

## iped.parsers.util.ToXMLContentHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ToXMLContentHandler.java#L37) · herda `ToTextContentHandler` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `encoding` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ToXMLContentHandler.java#L79) |
| `inStartElement` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ToXMLContentHandler.java#L81) |
| `inStyle` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ToXMLContentHandler.java#L82) |
| `inScript` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ToXMLContentHandler.java#L83) |
| `namespaces` | `Map<String, String>` | map | `new HashMap<String, String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ToXMLContentHandler.java#L85) |
| `currentElement` | `ElementInfo` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ToXMLContentHandler.java#L87) |

## iped.parsers.util.ToXMLContentHandler$ElementInfo

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ToXMLContentHandler.java#L39) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `parent` | `ElementInfo` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ToXMLContentHandler.java#L41) |
| `namespaces` | `Map<String, String>` | map | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ToXMLContentHandler.java#L43) |

## iped.parsers.util.Util

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L34) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `MAX_PREVIEW_SIZE` (static) | `int` | scalar-or-object | `128` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L36) |
| `KNOWN_CONTENT_ENCODING` (static) | `String` | scalar-or-object | `"KNOWN-CONTENT-ENCODING" ⇒ KNOWN-CONTENT-ENCODING` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L37) |
| `autoParser` (static) | `StandardParser` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L39) |
| `tikaConfig` (static) | `TikaConfig` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L40) |

Getters sem parâmetros (incluem propriedades computadas): [getAutoParser()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L42) → `StandardParser`; [getTikaConfig()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L359) → `TikaConfig`.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `getContentPreview` | `m.set` | `Metadata.CONTENT_TYPE` | `mimeType` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L57) |
| `getContentPreview` | `m.set` | `Indexer-Content-Type` | `mimeType` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L58) |
| `getContentPreview` | `m.set` | `KNOWN-CONTENT-ENCODING` | `"UTF-8"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L83) |
| `getContentPreview` | `m.set` | `Metadata.CONTENT_ENCODING` | `"UTF-8"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L84) |

## iped.parsers.util.Util$<anonymous@214>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L214) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.util.Util$<anonymous@236>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L236) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.util.Util$ContainerVolatile

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L205) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `progress` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L206) |

## Testes e fixtures da família

Fixtures são listadas por caminho; não foram executadas nesta catalogação.

- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/util/AbstractPkgTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/util/AbstractPkgTest.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/util/BaseItemSearchContext.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/util/BaseItemSearchContext.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/util/ExternalParserConfigGenerator.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/util/ExternalParserConfigGenerator.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/util/RepoToolDownloader.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/util/RepoToolDownloader.java#L1)
