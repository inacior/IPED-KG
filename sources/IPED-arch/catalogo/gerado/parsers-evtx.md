# parsers-evtx: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.parsers.evtx.EvtxParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L44) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(EvtxParser.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L45) |
| `serialVersionUID` (static) | `long` | scalar-or-object | `9091294620647570196L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L47) |
| `EVTX_MIME_TYPE` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-elf-file") ⇒ application/x-elf-file` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L49) |
| `EVTX_RECORD_MIME_TYPE` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-elf-record") ⇒ application/x-elf-record` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L50) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `Collections.singleton(EVTX_MIME_TYPE)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L52) |
| `EVTX_METADATA_PREFIX` (static) | `String` | scalar-or-object | `"WinEvt:" ⇒ WinEvt:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L54) |
| `RECCOUNT_PROP` (static) | `Property` | scalar-or-object | `Property.internalInteger(EVTX_METADATA_PREFIX + "recordCount") ⇒ WinEvt:recordCount` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L56) |
| `RECID_PROP` (static) | `Property` | scalar-or-object | `Property.internalIntegerSequence(EVTX_METADATA_PREFIX + "eventRecordID") ⇒ WinEvt:eventRecordID` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L57) |
| `maxEventPerItem` | `int` | scalar-or-object | `50` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L59) |
| `groupBy` | `String[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L60) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L64). A expressão pode depender de configuração; não é uma lista avaliada.

## iped.parsers.evtx.EvtxParser$<anonymous@222>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L222) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L90) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `subKey` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L91) |
| `recs` | `ArrayList<EvtxRecord>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L92) |
| `context` | `ParseContext` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L93) |
| `handler` | `ContentHandler` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L94) |
| `maxProviderId` | `IntRef` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L95) |
| `totalRecordCount` | `IntRef` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L96) |

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `run` | `providerMetadata.set` | `Indexer-Content-Type` | `EVTX_RECORD_MIME_TYPE.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L134) |
| `run` | `providerMetadata.set` | `HttpHeaders.CONTENT_TYPE` | `"text/plain"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L135) |
| `run` | `providerMetadata.set` | `IpedEmbeddeFolder` | `"true"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L136) |
| `run` | `providerMetadata.set` | `parentVirtualIdentifier` | `Integer.toString(-1)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L137) |
| `run` | `providerMetadata.set` | `TikaCoreProperties.TITLE` | `currentProvider.substring(currentProvider.lastIndexOf(":") + 1)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L138) |
| `run` | `providerMetadata.set` | `itemVirtualIdentifier` | `providerVid` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L139) |
| `run` | `providerMetadata.set` | `WinEvt:ProviderGUID` | `providerGUID` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L140) |
| `run` | `extractor.parseEmbedded` | `new EmptyInputStream()` | `handler, providerMetadata, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L141) |
| `run` | `recordMetadata.set` | `Indexer-Content-Type` | `EVTX_RECORD_MIME_TYPE.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L156) |
| `run` | `recordMetadata.set` | `HttpHeaders.CONTENT_TYPE` | `"text/plain"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L157) |
| `run` | `recordMetadata.set` | `parentVirtualIdentifier` | `providerVid` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L158) |
| `run` | `recordMetadata.set` | `TikaCoreProperties.TITLE` | `groupTitle` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L159) |
| `run` | `recordMetadata.add` | `eventKey` | `date` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L170) |
| `run` | `recordMetadata.add` | `WinEvt:eventRecordID` | `(int)evtxRecord.getEventRecordId()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L171) |
| `run` | `recordMetadata.add` | `WinEvt:ProviderGUID` | `providerGUID` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L172) |
| `run` | `recordMetadata.add` | `metaKey` | `data.getValue()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L181) |
| `run` | `recordMetadata.set` | `WinEvt:recordCount` | `groupRecordCount` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L187) |
| `run` | `extractor.parseEmbedded` | `chatStream` | `handler, recordMetadata, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L192) |

## iped.parsers.evtx.EvtxParser$GroupPageCountMap

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L83) · herda `HashMap<String, Integer>` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.evtx.EvtxParser$IntRef

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L86) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `val` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L87) |

## iped.parsers.evtx.EvtxParser$ProviderIDMap

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L80) · herda `HashMap<String, String>` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.evtx.model.BinXmlToken

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L5) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LIBFWEVT_XML_TOKEN_END_OF_FILE` (static) | `byte` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L6) |
| `LIBFWEVT_XML_TOKEN_OPEN_START_ELEMENT_TAG` (static) | `byte` | scalar-or-object | `1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L7) |
| `LIBFWEVT_XML_TOKEN_CLOSE_START_ELEMENT_TAG` (static) | `byte` | scalar-or-object | `2` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L8) |
| `LIBFWEVT_XML_TOKEN_CLOSE_EMPTY_ELEMENT_TAG` (static) | `byte` | scalar-or-object | `3` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L9) |
| `LIBFWEVT_XML_TOKEN_END_ELEMENT_TAG` (static) | `byte` | scalar-or-object | `4` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L10) |
| `LIBFWEVT_XML_TOKEN_VALUE` (static) | `byte` | scalar-or-object | `5` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L11) |
| `LIBFWEVT_XML_TOKEN_ATTRIBUTE` (static) | `byte` | scalar-or-object | `6` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L12) |
| `LIBFWEVT_XML_TOKEN_CDATA_SECTION` (static) | `byte` | scalar-or-object | `7` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L13) |
| `LIBFWEVT_XML_TOKEN_CHARACTER_REFERENCE` (static) | `byte` | scalar-or-object | `8` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L14) |
| `LIBFWEVT_XML_TOKEN_ENTITY_REFERENCE` (static) | `byte` | scalar-or-object | `9` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L15) |
| `LIBFWEVT_XML_TOKEN_PI_TARGET` (static) | `byte` | scalar-or-object | `10` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L16) |
| `LIBFWEVT_XML_TOKEN_PI_DATA` (static) | `byte` | scalar-or-object | `11` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L17) |
| `LIBFWEVT_XML_TOKEN_TEMPLATE_INSTANCE` (static) | `byte` | scalar-or-object | `12` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L18) |
| `LIBFWEVT_XML_TOKEN_NORMAL_SUBSTITUTION` (static) | `byte` | scalar-or-object | `13` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L19) |
| `LIBFWEVT_XML_TOKEN_OPTIONAL_SUBSTITUTION` (static) | `byte` | scalar-or-object | `14` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L20) |
| `LIBFWEVT_XML_TOKEN_FRAGMENT_HEADER` (static) | `byte` | scalar-or-object | `15` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L21) |
| `type` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L23) |

Getters sem parâmetros (incluem propriedades computadas): [getType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinXmlToken.java#L29) → `byte`.

## iped.parsers.evtx.model.BinaryXML

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/BinaryXML.java#L3) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.evtx.model.EvtxAttribute

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxAttribute.java#L7) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `name` | `EvtxName` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxAttribute.java#L9) |
| `size` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxAttribute.java#L10) |
| `value` | `Object` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxAttribute.java#L11) |
| `evtxElement` | `EvtxElement` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxAttribute.java#L12) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxAttribute.java#L56) → `String`; [getValue()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxAttribute.java#L60) → `Object`; [getValueAsString()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxAttribute.java#L64) → `String`.

## iped.parsers.evtx.model.EvtxAttributes

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxAttributes.java#L8) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `evtxFile` | `EvtxFile` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxAttributes.java#L10) |
| `size` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxAttributes.java#L11) |
| `type` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxAttributes.java#L12) |
| `attributes` | `ArrayList<EvtxAttribute>` | collection | `new ArrayList<EvtxAttribute>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxAttributes.java#L13) |

## iped.parsers.evtx.model.EvtxBinXml

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxBinXml.java#L12) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(EvtxBinXml.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxBinXml.java#L14) |
| `evtxFile` | `EvtxFile` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxBinXml.java#L16) |
| `bb` | `ByteBuffer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxBinXml.java#L17) |
| `fragments` | `ArrayList<EvtxXmlFragment>` | collection | `new ArrayList<EvtxXmlFragment>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxBinXml.java#L18) |
| `elements` | `ArrayList<EvtxElement>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxBinXml.java#L19) |
| `record` | `EvtxRecord` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxBinXml.java#L20) |

Getters sem parâmetros (incluem propriedades computadas): [getElements()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxBinXml.java#L58) → `ArrayList<EvtxElement>`.

## iped.parsers.evtx.model.EvtxCDATASegment

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxCDATASegment.java#L5) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.evtx.model.EvtxCharacterReference

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxCharacterReference.java#L5) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.evtx.model.EvtxChunk

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxChunk.java#L9) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `src` | `byte[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxChunk.java#L10) |
| `headerSize` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxChunk.java#L11) |
| `firstEventRecordId` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxChunk.java#L12) |
| `firstEventRecordNum` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxChunk.java#L13) |
| `lastEventRecordId` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxChunk.java#L14) |
| `lastEventRecordNum` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxChunk.java#L15) |
| `lastEventRecordOffset` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxChunk.java#L16) |
| `CHUNK_HEADER_SIZE` | `int` | scalar-or-object | `512` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxChunk.java#L18) |
| `evtxFile` | `EvtxFile` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxChunk.java#L19) |

## iped.parsers.evtx.model.EvtxElement

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L9) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `mode` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L10) |
| `depId` | `short` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L11) |
| `dataSize` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L12) |
| `nameOffset` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L13) |
| `name` | `EvtxName` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L14) |
| `evtxFile` | `EvtxFile` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L15) |
| `attributes` | `EvtxAttributes` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L16) |
| `children` | `ArrayList<Object>` | collection | `new ArrayList<Object>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L18) |
| `childElements` | `ArrayList<EvtxElement>` | collection | `new ArrayList<EvtxElement>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L19) |
| `parent` | `EvtxElement` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L20) |
| `templateInstance` | `TemplateInstance` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L21) |

Getters sem parâmetros (incluem propriedades computadas): [getTemplateInstance()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L153) → `TemplateInstance`; [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L162) → `String`; [getAttributes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxElement.java#L166) → `ArrayList<EvtxAttribute>`.

## iped.parsers.evtx.model.EvtxFile

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L17) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(EvtxFile.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L19) |
| `templateDatas` | `HashMap<Integer, TemplateData>` | map | `new HashMap<Integer, TemplateData>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L21) |
| `templateXmls` | `HashMap<Integer, EvtxXmlFragment>` | map | `new HashMap<Integer, EvtxXmlFragment>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L22) |
| `header` | `byte[]` | array | `new byte[4096]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L24) |
| `curChunk` | `byte[]` | array | `new byte[64 * 1024]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L25) |
| `chunckCount` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L26) |
| `name` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L27) |
| `dirty` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L29) |
| `totalCount` | `long` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L31) |
| `templateValues` | `ArrayList<Object>` | collection | `new ArrayList<Object>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L33) |
| `evtxRecordConsumer` | `EvtxRecordConsumer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L35) |
| `is` | `InputStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L36) |

Getters sem parâmetros (incluem propriedades computadas): [getEvtxRecordConsumer()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L95) → `EvtxRecordConsumer`; [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L119) → `String`; [getRecordCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L127) → `long`; [isDirty()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxFile.java#L131) → `boolean`.

## iped.parsers.evtx.model.EvtxInvalidChunkHeaderException

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxInvalidChunkHeaderException.java#L3) · herda `EvtxParseException` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-55008009580772538L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxInvalidChunkHeaderException.java#L5) |
| `header` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxInvalidChunkHeaderException.java#L6) |

Getters sem parâmetros (incluem propriedades computadas): [getHeader()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxInvalidChunkHeaderException.java#L13) → `String`.

## iped.parsers.evtx.model.EvtxName

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxName.java#L6) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `nameOffset` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxName.java#L7) |
| `size` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxName.java#L8) |
| `value` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxName.java#L9) |
| `evtxFile` | `EvtxFile` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxName.java#L10) |

## iped.parsers.evtx.model.EvtxNormalSubstitution

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxNormalSubstitution.java#L7) · herda `EvtxOptionalSubstitution` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.evtx.model.EvtxOptionalSubstitution

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxOptionalSubstitution.java#L7) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `template_value_index` | `short` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxOptionalSubstitution.java#L8) |
| `template_value_type` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxOptionalSubstitution.java#L9) |
| `evtxElement` | `EvtxElement` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxOptionalSubstitution.java#L10) |

Getters sem parâmetros (incluem propriedades computadas): [getValue()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxOptionalSubstitution.java#L19) → `Object`.

## iped.parsers.evtx.model.EvtxPITarget

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxPITarget.java#L5) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.evtx.model.EvtxParseException

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxParseException.java#L3) · herda `Exception` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-7256622546005632323L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxParseException.java#L5) |

## iped.parsers.evtx.model.EvtxRecord

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L11) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `bb` | `ByteBuffer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L12) |
| `id` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L13) |
| `writtenTime` | `Date` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L14) |
| `size` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L15) |
| `evtxFile` | `EvtxFile` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L16) |
| `binXml` | `EvtxBinXml` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L17) |

Getters sem parâmetros (incluem propriedades computadas): [getBinXml()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L31) → `EvtxBinXml`; [getEventId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L39) → `String`; [getEventProviderName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L62) → `String`; [getEventRecordId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L93) → `long`; [getEventDateTime()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L97) → `String`; [getEventSystemComputer()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L124) → `String`; [getEventData()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L147) → `HashMap<String, String>`; [getId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L186) → `long`; [getEventProviderGUID()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L245) → `String`.

## iped.parsers.evtx.model.EvtxRecordConsumer

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecordConsumer.java#L5) · herda `Consumer<EvtxRecord>` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.evtx.model.EvtxTokenEntityReference

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxTokenEntityReference.java#L5) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.evtx.model.EvtxValue

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L6) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `size` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L7) |
| `LIBFWEVT_VALUE_TYPE_NULL` (static) | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L8) |
| `LIBFWEVT_VALUE_TYPE_STRING_UTF16` (static) | `int` | scalar-or-object | `1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L9) |
| `LIBFWEVT_VALUE_TYPE_STRING_int_STREAM` (static) | `int` | scalar-or-object | `2` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L10) |
| `LIBFWEVT_VALUE_TYPE_INTEGER_8BIT` (static) | `int` | scalar-or-object | `3` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L11) |
| `LIBFWEVT_VALUE_TYPE_UNSIGNED_INTEGER_8BIT` (static) | `int` | scalar-or-object | `4` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L12) |
| `LIBFWEVT_VALUE_TYPE_INTEGER_16BIT` (static) | `int` | scalar-or-object | `5` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L13) |
| `LIBFWEVT_VALUE_TYPE_UNSIGNED_INTEGER_16BIT` (static) | `int` | scalar-or-object | `6` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L14) |
| `LIBFWEVT_VALUE_TYPE_INTEGER_32BIT` (static) | `int` | scalar-or-object | `7` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L15) |
| `LIBFWEVT_VALUE_TYPE_UNSIGNED_INTEGER_32BIT` (static) | `int` | scalar-or-object | `8` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L16) |
| `LIBFWEVT_VALUE_TYPE_INTEGER_64BIT` (static) | `int` | scalar-or-object | `9` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L17) |
| `LIBFWEVT_VALUE_TYPE_UNSIGNED_INTEGER_64BIT` (static) | `int` | scalar-or-object | `10` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L18) |
| `LIBFWEVT_VALUE_TYPE_FLOATING_POINT_32BIT` (static) | `int` | scalar-or-object | `11` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L19) |
| `LIBFWEVT_VALUE_TYPE_FLOATING_POINT_64BIT` (static) | `int` | scalar-or-object | `12` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L20) |
| `LIBFWEVT_VALUE_TYPE_BOOLEAN` (static) | `int` | scalar-or-object | `13` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L21) |
| `LIBFWEVT_VALUE_TYPE_BINARY_DATA` (static) | `int` | scalar-or-object | `14` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L22) |
| `LIBFWEVT_VALUE_TYPE_GUID` (static) | `int` | scalar-or-object | `15` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L23) |
| `LIBFWEVT_VALUE_TYPE_SIZE` (static) | `int` | scalar-or-object | `16` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L24) |
| `LIBFWEVT_VALUE_TYPE_FILETIME` (static) | `int` | scalar-or-object | `17` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L25) |
| `LIBFWEVT_VALUE_TYPE_SYSTEMTIME` (static) | `int` | scalar-or-object | `18` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L26) |
| `LIBFWEVT_VALUE_TYPE_NT_SECURITY_IDENTIFIER` (static) | `int` | scalar-or-object | `19` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L27) |
| `LIBFWEVT_VALUE_TYPE_HEXADECIMAL_INTEGER_32BIT` (static) | `int` | scalar-or-object | `20` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L28) |
| `LIBFWEVT_VALUE_TYPE_HEXADECIMAL_INTEGER_64BIT` (static) | `int` | scalar-or-object | `21` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L29) |
| `LIBFWEVT_VALUE_TYPE_BINARY_XML` (static) | `int` | scalar-or-object | `33` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L30) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_STRING_UTF16` (static) | `int` | scalar-or-object | `129` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L31) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_STRING_int_STREAM` (static) | `int` | scalar-or-object | `130` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L32) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_INTEGER_8BIT` (static) | `int` | scalar-or-object | `131` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L33) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_UNSIGNED_INTEGER_8BIT` (static) | `int` | scalar-or-object | `132` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L34) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_INTEGER_16BIT` (static) | `int` | scalar-or-object | `133` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L35) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_UNSIGNED_INTEGER_16BIT` (static) | `int` | scalar-or-object | `134` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L36) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_INTEGER_32BIT` (static) | `int` | scalar-or-object | `135` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L37) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_UNSIGNED_INTEGER_32BIT` (static) | `int` | scalar-or-object | `136` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L38) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_INTEGER_64BIT` (static) | `int` | scalar-or-object | `137` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L39) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_UNSIGNED_INTEGER_64BIT` (static) | `int` | scalar-or-object | `138` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L40) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_FLOATING_POINT_32BIT` (static) | `int` | scalar-or-object | `139` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L41) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_FLOATING_POINT_64BIT` (static) | `int` | scalar-or-object | `140` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L42) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_GUID` (static) | `int` | scalar-or-object | `143` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L43) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_SIZE` (static) | `int` | scalar-or-object | `144` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L44) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_FILETIME` (static) | `int` | scalar-or-object | `145` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L45) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_SYSTEMTIME` (static) | `int` | scalar-or-object | `146` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L46) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_NT_SECURITY_IDENTIFIER` (static) | `int` | scalar-or-object | `147` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L47) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_HEXADECIMAL_INTEGER_32BIT` (static) | `int` | scalar-or-object | `148` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L48) |
| `LIBFWEVT_VALUE_TYPE_ARRAY_OF_HEXADECIMAL_INTEGER_64BIT` (static) | `int` | scalar-or-object | `149` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L49) |
| `type` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L50) |
| `value` | `Object` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxValue.java#L51) |

## iped.parsers.evtx.model.EvtxXmlFragment

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxXmlFragment.java#L7) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `fragObj` | `Object` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxXmlFragment.java#L9) |
| `templateInstance` | `TemplateInstance` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxXmlFragment.java#L10) |
| `parent` | `Object` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxXmlFragment.java#L11) |

Getters sem parâmetros (incluem propriedades computadas): [getElement()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxXmlFragment.java#L35) → `EvtxElement`.

## iped.parsers.evtx.model.Fragment

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/Fragment.java#L6) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `bb` | `ByteBuffer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/Fragment.java#L7) |
| `ras` | `RandomAccessFile` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/Fragment.java#L8) |

## iped.parsers.evtx.template.ByteArrayFormatted

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/ByteArrayFormatted.java#L3) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `b` | `byte[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/ByteArrayFormatted.java#L4) |
| `HEX_ARRAY` (static) | `char[]` | array | `"0123456789ABCDEF".toCharArray()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/ByteArrayFormatted.java#L6) |

## iped.parsers.evtx.template.TemplateData

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L20) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `tds` | `ArrayList<Object>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L22) |
| `evtxFile` | `EvtxFile` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L23) |
| `templateInstance` | `TemplateInstance` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L24) |
| `NULL_TYPE` (static) | `byte` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L26) |
| `STRING_TYPE` (static) | `byte` | scalar-or-object | `1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L27) |
| `ANSISTRING_TYPE` (static) | `byte` | scalar-or-object | `2` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L28) |
| `INT8_TYPE` (static) | `byte` | scalar-or-object | `3` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L29) |
| `UINT8_TYPE` (static) | `byte` | scalar-or-object | `4` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L30) |
| `INT16_TYPE` (static) | `byte` | scalar-or-object | `5` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L31) |
| `UINT16_TYPE` (static) | `byte` | scalar-or-object | `6` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L32) |
| `INT32_TYPE` (static) | `byte` | scalar-or-object | `7` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L33) |
| `UINT32_TYPE` (static) | `byte` | scalar-or-object | `8` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L34) |
| `INT64_TYPE` (static) | `byte` | scalar-or-object | `9` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L35) |
| `UINT64_TYPE` (static) | `byte` | scalar-or-object | `10` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L36) |
| `REAL32_TYPE` (static) | `byte` | scalar-or-object | `11` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L37) |
| `REAL64_TYPE` (static) | `byte` | scalar-or-object | `12` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L38) |
| `BOOL_TYPE` (static) | `byte` | scalar-or-object | `13` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L39) |
| `BINARY_TYPE` (static) | `byte` | scalar-or-object | `14` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L40) |
| `GUID_TYPE` (static) | `byte` | scalar-or-object | `15` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L41) |
| `SIZET_TYPE` (static) | `byte` | scalar-or-object | `16` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L42) |
| `FILETIME_TYPE` (static) | `byte` | scalar-or-object | `17` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L43) |
| `SYSTIME_TYPE` (static) | `byte` | scalar-or-object | `18` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L44) |
| `SID_TYPE` (static) | `byte` | scalar-or-object | `19` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L45) |
| `HEXINT32_TYPE` (static) | `byte` | scalar-or-object | `20` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L46) |
| `HEXINT64_TYPE` (static) | `byte` | scalar-or-object | `21` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L47) |
| `BINXML_TYPE` (static) | `byte` | scalar-or-object | `33` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateData.java#L48) |

## iped.parsers.evtx.template.TemplateDefinition

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateDefinition.java#L8) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `id` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateDefinition.java#L10) |
| `dataOffset` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateDefinition.java#L11) |
| `size` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateDefinition.java#L12) |
| `guid` | `byte[]` | array | `new byte[16]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateDefinition.java#L13) |
| `data` | `byte[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateDefinition.java#L14) |

## iped.parsers.evtx.template.TemplateDefinitionData

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateDefinitionData.java#L7) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `valuesCount` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateDefinitionData.java#L9) |
| `vds` | `TemplateValueDescriptor[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateDefinitionData.java#L10) |

## iped.parsers.evtx.template.TemplateInstance

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateInstance.java#L10) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `tdefinition` | `TemplateDefinition` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateInstance.java#L11) |
| `tdata` | `TemplateData` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateInstance.java#L12) |
| `fragment` | `EvtxXmlFragment` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateInstance.java#L13) |

Getters sem parâmetros (incluem propriedades computadas): [getValuesCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateInstance.java#L41) → `int`; [getFragment()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateInstance.java#L55) → `EvtxXmlFragment`.

## iped.parsers.evtx.template.TemplateValueDescriptor

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateValueDescriptor.java#L3) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `size` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateValueDescriptor.java#L4) |
| `type` | `short` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/template/TemplateValueDescriptor.java#L5) |

## iped.parsers.evtx.windows.GUID

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/windows/GUID.java#L8) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `timelower` | `byte[]` | array | `new byte[4]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/windows/GUID.java#L9) |
| `timemiddle` | `byte[]` | array | `new byte[2]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/windows/GUID.java#L10) |
| `timeupper` | `byte[]` | array | `new byte[2]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/windows/GUID.java#L11) |
| `middle` | `byte[]` | array | `new byte[2]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/windows/GUID.java#L12) |
| `node` | `byte[]` | array | `new byte[6]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/windows/GUID.java#L13) |
| `guid` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/windows/GUID.java#L15) |

## iped.parsers.evtx.windows.SID

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/windows/SID.java#L3) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `b` | `byte[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/windows/SID.java#L4) |
| `sid` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/windows/SID.java#L5) |

## Testes e fixtures da família

Fixtures são listadas por caminho; não foram executadas nesta catalogação.

- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/evtx/AbstractPkgTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/evtx/AbstractPkgTest.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/evtx/EvtxParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/evtx/EvtxParserTest.java#L1)
