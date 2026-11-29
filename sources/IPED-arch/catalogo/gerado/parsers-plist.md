# parsers-plist: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.parsers.plist.AbstractPListParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L55) · herda `—` · implementa `Parser`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L57) |
| `SUMMARY_SUFFIX` (static) | `String` | scalar-or-object | `": " ⇒ :` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L59) |
| `MAX_BASE64_LENGTH_TO_PRINT` (static) | `int` | scalar-or-object | `40` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L61) |
| `PLIST_META_PREFIX` (static) | `String` | scalar-or-object | `"plist:" ⇒ plist:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L63) |
| `PLIST_DATES_META` (static) | `String` | scalar-or-object | `PLIST_META_PREFIX + "dates" ⇒ plist:dates` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L64) |
| `PLIST_POSSIBLE_DATES_META` (static) | `String` | scalar-or-object | `PLIST_META_PREFIX + "possibleDates" ⇒ plist:possibleDates` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L65) |

Getters sem parâmetros (incluem propriedades computadas): [getLogger()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L154) → `Logger`.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parse` | `metadata.set` | `Metadata.CONTENT_TYPE` | `subtype.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L109) |
| `extractDataAsSubItem` | `entryMetadata.add` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L166) |
| `extractDataAsSubItem` | `state.embeddedDocumentExtractor.parseEmbedded` | `tis` | `state.xhtml, entryMetadata, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L170) |
| `processDate` | `state.metadata.add` | `plist:dates` | `DateUtil.dateToString(date)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L306) |
| `processPossibleDate` | `state.metadata.add` | `plist:possibleDates` | `DateUtil.dateToString(possibleDate)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L328) |

## iped.parsers.plist.AbstractPListParser$<anonymous@113>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L113) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.plist.AbstractPListParser$State

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L67) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `xhtml` | `XHTMLContentHandler` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L68) |
| `metadata` | `Metadata` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L69) |
| `embeddedDocumentExtractor` | `EmbeddedDocumentExtractor` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L70) |
| `context` | `ParseContext` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L71) |
| `extra` | `T` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L72) |

## iped.parsers.plist.NSKeyedArchiverParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L43) · herda `AbstractPListParser<NSKeyedArchiverParser.Extra>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-2634688360813722393L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L45) |
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(NSKeyedArchiverParser.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L47) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `Collections.singleton(PListDetector.NSKEYEDARCHIVER_PLIST)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L49) |
| `JS_UID_ID_PREFIX` (static) | `String` | scalar-or-object | `"uid-" ⇒ uid-` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L50) |
| `ARCHIVER_KEY` (static) | `String` | scalar-or-object | `"$archiver" ⇒ $archiver` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L52) |
| `VERSION_KEY` (static) | `String` | scalar-or-object | `"$version" ⇒ $version` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L53) |
| `TOP_KEY` (static) | `String` | scalar-or-object | `"$top" ⇒ $top` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L54) |
| `OBJECTS_KEY` (static) | `String` | scalar-or-object | `"$objects" ⇒ $objects` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L55) |
| `NULL` (static) | `String` | scalar-or-object | `"$null" ⇒ $null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L57) |
| `CLASS` (static) | `String` | scalar-or-object | `"$class" ⇒ $class` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L58) |
| `CLASSNAME` (static) | `String` | scalar-or-object | `"$classname" ⇒ $classname` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L59) |
| `NS_TIME` (static) | `String` | scalar-or-object | `"NS.time" ⇒ NS.time` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L60) |
| `NS_OBJECTS` (static) | `String` | scalar-or-object | `"NS.objects" ⇒ NS.objects` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L61) |
| `NS_KEYS` (static) | `String` | scalar-or-object | `"NS.keys" ⇒ NS.keys` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L62) |
| `APPLE_LOCATION` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-apple-location") ⇒ application/x-apple-location` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L64) |
| `PLIST_LOC_META_PREFIX` (static) | `String` | scalar-or-object | `PLIST_META_PREFIX + "loc:"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L66) |
| `CL_LOCATION` (static) | `String` | scalar-or-object | `"CLLocation" ⇒ CLLocation` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L68) |
| `CL_LOCATION_PREFIX` (static) | `String` | scalar-or-object | `"kCLLocationCodingKey" ⇒ kCLLocationCodingKey` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L69) |
| `CL_LOCATION_RAW_PREFIX` (static) | `String` | scalar-or-object | `CL_LOCATION_PREFIX + "Raw" ⇒ kCLLocationCodingKeyRaw` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L70) |
| `CL_LOCATION_LONGITUDE` (static) | `String` | scalar-or-object | `CL_LOCATION_PREFIX + "CoordinateLongitude" ⇒ kCLLocationCodingKeyCoordinateLongitude` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L71) |
| `CL_LOCATION_LATITUDE` (static) | `String` | scalar-or-object | `CL_LOCATION_PREFIX + "CoordinateLatitude" ⇒ kCLLocationCodingKeyCoordinateLatitude` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L72) |
| `CL_LOCATION_ALTITUDE` (static) | `String` | scalar-or-object | `CL_LOCATION_PREFIX + "Altitude" ⇒ kCLLocationCodingKeyAltitude` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L73) |
| `CL_LOCATION_TIMESTAMP` (static) | `String` | scalar-or-object | `CL_LOCATION_PREFIX + "Timestamp" ⇒ kCLLocationCodingKeyTimestamp` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L74) |
| `jsContent` (static) | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L76) |

Getters sem parâmetros (incluem propriedades computadas): [getJSContent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L89) → `String`; [getLogger()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L101) → `Logger`.

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L98). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `processKALocation` | `metadata.add` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L318) |
| `processKALocation` | `metadata.add` | `TikaCoreProperties.TITLE` | `name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L319) |
| `processKALocation` | `metadata.add` | `Indexer-Content-Type` | `APPLE_LOCATION.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L320) |
| `processKALocation` | `metadata.set` | `size` | `""` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L321) |
| `processKALocation` | `metadata.set` | `Metadata.LATITUDE` | `obj.get(CL_LOCATION_LATITUDE).toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L323) |
| `processKALocation` | `metadata.set` | `Metadata.LONGITUDE` | `obj.get(CL_LOCATION_LONGITUDE).toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L324) |
| `processKALocation` | `metadata.set` | `Metadata.ALTITUDE` | `obj.get(CL_LOCATION_ALTITUDE).toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L326) |
| `processKALocation` | `metadata.set` | `PLIST_LOC_META_PREFIX + metadataKey` | `valueStr` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L366) |
| `processKALocation` | `state.embeddedDocumentExtractor.parseEmbedded` | `new EmptyInputStream()` | `state.xhtml, metadata, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L370) |

## iped.parsers.plist.NSKeyedArchiverParser$Extra

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L78) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `objects` | `NSArray` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L79) |
| `alreadyVisitedUIDs` | `Set<Integer>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L80) |
| `currentUID` | `UID` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L81) |

## iped.parsers.plist.PListHelper

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L10) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `THIRTY_YEARS_IN_MILLIS` (static) | `long` | scalar-or-object | `TimeUnit.DAYS.toMillis(365 * 30)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L12) |
| `TWO_YEARS_IN_MILLIS` (static) | `long` | scalar-or-object | `TimeUnit.DAYS.toMillis(365 * 2)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L13) |
| `APPLE_OFFSET_TIMESTAMP` (static) | `int` | scalar-or-object | `978307200` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L15) |
| `METADATA_KEY_SEPARATOR` (static) | `String` | scalar-or-object | `":" ⇒ :` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L17) |
| `ARR` (static) | `String` | scalar-or-object | `"array" ⇒ array` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L19) |
| `DATA` (static) | `String` | scalar-or-object | `"data" ⇒ data` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L20) |
| `DATE` (static) | `String` | scalar-or-object | `"date" ⇒ date` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L21) |
| `DICT` (static) | `String` | scalar-or-object | `"dict" ⇒ dict` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L22) |
| `KEY` (static) | `String` | scalar-or-object | `"key" ⇒ key` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L23) |
| `NUMBER` (static) | `String` | scalar-or-object | `"number" ⇒ number` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L24) |
| `PLIST` (static) | `String` | scalar-or-object | `"plist" ⇒ plist` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L25) |
| `SET` (static) | `String` | scalar-or-object | `"set" ⇒ set` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L26) |
| `STRING` (static) | `String` | scalar-or-object | `"string" ⇒ string` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L27) |
| `UID` (static) | `String` | scalar-or-object | `"uid" ⇒ uid` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListHelper.java#L28) |

## iped.parsers.plist.PListParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListParser.java#L17) · herda `AbstractPListParser<Void>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `3633471688807424828L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListParser.java#L19) |
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(PListParser.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListParser.java#L21) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `Collections.unmodifiableSet(new HashSet<>(Arrays.asList(BPListDetector.BITUNES, BPListDetector.BMEMGRAPH, BPListDetector.BPLIST, BPListDetector.BWEBARCHIVE, BPListDetector.PLIST)))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListParser.java#L23) |

Getters sem parâmetros (incluem propriedades computadas): [getLogger()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListParser.java#L31) → `Logger`.

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListParser.java#L28). A expressão pode depender de configuração; não é uma lista avaliada.

## iped.parsers.plist.detector.PListDetector

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/detector/PListDetector.java#L32) · herda `—` · implementa `Detector`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/detector/PListDetector.java#L34) |
| `WA_USER_PLIST` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-whatsapp-user-plist") ⇒ application/x-whatsapp-user-plist` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/detector/PListDetector.java#L36) |
| `THREEMA_USER_PLIST` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-threema-user-plist") ⇒ application/x-threema-user-plist` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/detector/PListDetector.java#L37) |
| `NSKEYEDARCHIVER_PLIST` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-apple-nskeyedarchiver") ⇒ application/x-apple-nskeyedarchiver` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/detector/PListDetector.java#L38) |
| `CAAR_PLIST` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-plist-caar") ⇒ application/x-plist-caar` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/detector/PListDetector.java#L39) |

