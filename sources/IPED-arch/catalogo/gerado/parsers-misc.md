# parsers-misc: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.parsers.misc.ACCTFROM

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L470) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `BANKID` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L471) |
| `BRANCHID` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L472) |
| `ACCTID` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L473) |
| `ACCTTYPE` | `Integer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L474) |

Getters sem parâmetros (incluem propriedades computadas): [getACCTTYPEString()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L490) → `String`.

## iped.parsers.misc.ACCTSTMT

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L447) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ACCTFROM` | `Vector<ACCTFROM>` | collection | `new Vector<ACCTFROM>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L449) |
| `STMTRS` | `Vector<STMTRS>` | collection | `new Vector<STMTRS>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L450) |

## iped.parsers.misc.GenericOLEParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/GenericOLEParser.java#L35) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/GenericOLEParser.java#L40) |
| `SUPPORTED_MIMES` (static) | `Set<MediaType>` | collection | `MediaType.set("application/x-tika-msoffice")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/GenericOLEParser.java#L41) |
| `MAX_SIZE_TO_LOAD` (static) | `int` | scalar-or-object | `1 << 27` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/GenericOLEParser.java#L43) |
| `rawParser` | `RawStringParser` | scalar-or-object | `new RawStringParser()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/GenericOLEParser.java#L45) |

`getSupportedTypes` retorna: `SUPPORTED_MIMES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/GenericOLEParser.java#L49). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `recurseDir` | `metadata.add` | `TikaCoreProperties.TITLE` | `de.getName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/GenericOLEParser.java#L99) |
| `recurseDir` | `metadata.add` | `"property_" + prop` | `p.getValue().toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/GenericOLEParser.java#L117) |
| `recurseDir` | `extractor.parseEmbedded` | `dis` | `handler, metadata, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/GenericOLEParser.java#L127) |

## iped.parsers.misc.MultipleParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L42) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L47) |
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(MultipleParser.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L49) |
| `parsers` | `List<Parser>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L51) |
| `supportedTypes` | `Set<MediaType>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L53) |
| `stopAfterSomeParserWorks` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L55) |
| `parserName` | `String` | scalar-or-object | `MultipleParser.class.getSimpleName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L58) |

Getters sem parâmetros (incluem propriedades computadas): [getParserName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L61) → `String`.

`getSupportedTypes` retorna: `supportedTypes` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L67). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `getNewMetadata` | `newMetadata.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `metadata.get(TikaCoreProperties.RESOURCE_NAME_KEY)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L157) |
| `getNewMetadata` | `newMetadata.set` | `Metadata.CONTENT_LENGTH` | `metadata.get(Metadata.CONTENT_LENGTH)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L158) |
| `getNewMetadata` | `newMetadata.set` | `Metadata.CONTENT_TYPE` | `metadata.get(Metadata.CONTENT_TYPE)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L159) |
| `getNewMetadata` | `newMetadata.set` | `Indexer-Content-Type` | `metadata.get(StandardParser.INDEXER_CONTENT_TYPE)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L160) |
| `mergeMetadata` | `metadata.add` | `name` | `newVal` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L170) |

## iped.parsers.misc.OFC

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L415) · herda `—` · implementa `Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L419) |
| `DTD` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L421) |
| `CPAGE` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L422) |
| `ACCTSTMT` | `Vector<ACCTSTMT>` | collection | `new Vector<ACCTSTMT>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L423) |

## iped.parsers.misc.OFCParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L64) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L66) |
| `SUPPORTED_MIMES` (static) | `Set<MediaType>` | collection | `MediaType.set("application/x-ofc")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L67) |
| `dateStringDefault` (static) | `String` | scalar-or-object | `"yyyy/MM/dd hh:mm:ss" ⇒ yyyy/MM/dd hh:mm:ss` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L69) |

`getSupportedTypes` retorna: `SUPPORTED_MIMES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L73). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parse` | `meta.set` | `Indexer-Content-Type` | `MediaType.parse("application/vnd.ms-excel").toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L379) |
| `parse` | `meta.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `getBaseName(file.getName()) + ".xls"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L380) |
| `parse` | `meta.set` | `TikaCoreProperties.TITLE` | `getBaseName(file.getName()) + " XLS Parserd"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L381) |
| `parse` | `meta.set` | `size` | `""` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L382) |
| `parse` | `meta.set` | `isDecodedData` | `Boolean.TRUE.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L383) |
| `parse` | `extractor.parseEmbedded` | `is1` | `handler, meta, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L399) |

## iped.parsers.misc.OFXParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L84) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L86) |
| `SUPPORTED_MIMES` (static) | `Set<MediaType>` | collection | `MediaType.set("application/x-ofx-v1", "application/x-ofx-v2")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L87) |
| `dateStringDefault` (static) | `String` | scalar-or-object | `"yyyy/MM/dd hh:mm:ss" ⇒ yyyy/MM/dd hh:mm:ss` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L89) |

`getSupportedTypes` retorna: `SUPPORTED_MIMES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L93). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parse` | `meta.set` | `Indexer-Content-Type` | `MediaType.parse("application/vnd.ms-excel").toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L1171) |
| `parse` | `meta.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `name + ".xls"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L1175) |
| `parse` | `meta.set` | `TikaCoreProperties.TITLE` | `name + " XLS Parsed"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L1176) |
| `parse` | `meta.set` | `size` | `""` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L1178) |
| `parse` | `meta.set` | `isDecodedData` | `Boolean.TRUE.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L1179) |
| `parse` | `extractor.parseEmbedded` | `is1` | `handler, meta, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L1199) |

## iped.parsers.misc.PDFTextParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L71) · herda `PDFParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(PDFTextParser.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L73) |
| `checked` (static) | `AtomicBoolean` | scalar-or-object | `new AtomicBoolean()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L75) |
| `MAX_CHARS_TO_OCR` (static) | `String` | scalar-or-object | `"pdfparser.maxCharsToOcr" ⇒ pdfparser.maxCharsToOcr` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L77) |
| `SORT_PDF_CHARS` (static) | `String` | scalar-or-object | `"pdfparser.sortPdfChars" ⇒ pdfparser.sortPdfChars` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L78) |
| `PROCESS_INLINE_IMAGES` (static) | `String` | scalar-or-object | `"pdfparser.processInlineImages" ⇒ pdfparser.processInlineImages` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L79) |
| `CREATE_THUMB` (static) | `String` | scalar-or-object | `"pdfparser.createThumb" ⇒ pdfparser.createThumb` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L80) |
| `THUMB_SIZE` (static) | `String` | scalar-or-object | `"pdfparser.thumbSize" ⇒ pdfparser.thumbSize` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L81) |
| `maxCharsToOcr` | `int` | scalar-or-object | `Integer.valueOf(System.getProperty(MAX_CHARS_TO_OCR, "100"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L83) |
| `sortPDFChars` | `boolean` | scalar-or-object | `Boolean.valueOf(System.getProperty(SORT_PDF_CHARS, "false"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L84) |
| `processEmbeddedImages` | `boolean` | scalar-or-object | `Boolean.valueOf(System.getProperty(PROCESS_INLINE_IMAGES, "false"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L85) |
| `useIcePDFParsing` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L87) |
| `maxMainMemoryBytes` | `int` | scalar-or-object | `100000000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L88) |
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L90) |
| `PDF_TYPE` (static) | `MediaType` | scalar-or-object | `MediaType.application("pdf") ⇒ application/pdf` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L92) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `Collections.singleton(PDF_TYPE)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L94) |
| `SortedPDFParser` | `PDFParser` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L95) |
| `PDFParser` | `PDFParser` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L95) |
| `ocrParser` | `OCRParser` | scalar-or-object | `new OCRParser()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L96) |
| `defaultConfig` | `PDFParserConfig` | scalar-or-object | `new PDFParserConfig()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L97) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L129). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parse` | `metadata.set` | `HttpHeaders.CONTENT_TYPE` | `"application/pdf"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L137) |
| `parse` | `metadata.set` | `Office.CHARACTER_COUNT` | `charCount` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L204) |
| `parse` | `metadata.set` | `thumbnailBase64` | `Base64.getEncoder().encodeToString(thumb)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L234) |
| `icePDFParse` | `metadata.add` | `TikaCoreProperties.SUBJECT` | `value` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L284) |
| `icePDFParse` | `metadata.add` | `TikaCoreProperties.TITLE` | `value` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L287) |
| `icePDFParse` | `metadata.add` | `TikaCoreProperties.CREATOR` | `value` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L290) |
| `icePDFParse` | `metadata.add` | `TikaCoreProperties.CREATOR` | `value` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L293) |
| `icePDFParse` | `metadata.add` | `TikaCoreProperties.CREATOR_TOOL` | `value` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L296) |
| `icePDFParse` | `metadata.add` | `Office.KEYWORDS` | `value` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L299) |
| `icePDFParse` | `metadata.add` | `TikaCoreProperties.CREATED` | `date.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L302) |
| `icePDFParse` | `metadata.add` | `TikaCoreProperties.MODIFIED` | `date.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L305) |

## iped.parsers.misc.STMTRS

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L529) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `DTSTART` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L530) |
| `DTEND` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L531) |
| `LEDGER` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L532) |
| `STMTTRN` | `Vector<STMTTRN>` | collection | `new Vector<STMTTRN>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L533) |

## iped.parsers.misc.STMTTRN

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L553) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `TRNTYPE` | `Integer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L554) |
| `DTPOSTED` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L555) |
| `TRNAMT` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L556) |
| `FITID` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L557) |
| `CLTID` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L558) |
| `SRVRTID` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L559) |
| `CHKNUM` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L560) |
| `SIC` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L561) |
| `PAYEEID` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L562) |
| `NAME` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L563) |
| `PAYEE` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L564) |
| `ACCTTO` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L565) |
| `MEMO` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L566) |

Getters sem parâmetros (incluem propriedades computadas): [getTRNTYPEString()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L568) → `String`.

## iped.parsers.misc.XMLParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/XMLParser.java#L48) · herda `DcXMLParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/XMLParser.java#L50) |
| `htmlParser` | `HtmlParser` | scalar-or-object | `new HtmlParser()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/XMLParser.java#L51) |
| `rawParser` | `RawStringParser` | scalar-or-object | `new RawStringParser()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/XMLParser.java#L52) |

## Testes e fixtures da família

Fixtures são listadas por caminho; não foram executadas nesta catalogação.

- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/misc/GenericOLEParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/misc/GenericOLEParserTest.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/misc/MultipleParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/misc/MultipleParserTest.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/misc/PDFTextParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/misc/PDFTextParserTest.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/misc/XMLParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/misc/XMLParserTest.java#L1)
