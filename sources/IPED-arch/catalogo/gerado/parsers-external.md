# parsers-external: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.parsers.external.CompositeExternalParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/CompositeExternalParser.java#L33) · herda `CompositeParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `6962436916649024024L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/CompositeExternalParser.java#L34) |

## iped.parsers.external.ExternalParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L66) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L68) |
| `EXTERNAL_PARSERS_ROOT` (static) | `String` | scalar-or-object | `"iped.extParsers.root" ⇒ iped.extParsers.root` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L70) |
| `serialVersionUID` (static) | `long` | scalar-or-object | `-1079128990650687037L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L102) |
| `INPUT_FILE_TOKEN` (static) | `String` | scalar-or-object | `"${INPUT}" ⇒ ${INPUT}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L108) |
| `OUTPUT_FILE_TOKEN` (static) | `String` | scalar-or-object | `"${OUTPUT}" ⇒ ${OUTPUT}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L113) |
| `supportedTypes` | `Set<MediaType>` | collection | `Collections.emptySet()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L118) |
| `metadataPatterns` | `Map<Pattern, String>` | map | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L123) |
| `command` | `String[]` | array | `new String[]{"cat"}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L130) |
| `ignoredLineConsumer` | `LineConsumer` | scalar-or-object | `LineConsumer.NULL` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L135) |
| `parserName` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L140) |
| `toolPath` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L142) |
| `rootFolder` (static) | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L144) |
| `charset` | `String` | scalar-or-object | `"UTF-8" ⇒ UTF-8` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L146) |
| `outputHtml` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L148) |
| `linesToIgnore` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L150) |
| `htmlParser` | `HtmlParser` | scalar-or-object | `new HtmlParser()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L152) |

Getters sem parâmetros (incluem propriedades computadas): [getSupportedTypes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L158) → `Set<MediaType>`; [getCommand()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L166) → `String[]`; [getIgnoredLineConsumer()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L186) → `LineConsumer`; [getMetadataExtractionPatterns()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L200) → `Map<Pattern, String>`; [getRootFolder()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L234) → `String`; [getParserName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L594) → `String`; [getToolPath()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L602) → `String`; [getCharset()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L610) → `String`; [isOutputHtml()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L618) → `boolean`; [getLinesToIgnore()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L626) → `int`.

`getSupportedTypes` retorna: `getSupportedTypes()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L155); `supportedTypes` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L159). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `extractMetadata` | `metadata.add` | `metadataPatterns.get(p)` | `m.group(1)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L516) |
| `extractMetadata` | `metadata.add` | `m.group(1)` | `m.group(2)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L518) |

## iped.parsers.external.ExternalParser$<anonymous@359>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L359) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.external.ExternalParser$<anonymous@448>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L448) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.external.ExternalParser$<anonymous@486>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L486) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.external.ExternalParser$<anonymous@534>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L534) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.external.ExternalParser$LineConsumer

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L77) · herda `Serializable` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `NULL` | `LineConsumer` | scalar-or-object | `new LineConsumer(){ private static final long serialVersionUID = 1L; @Override public void consume(String line) { } }` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L89) |

## iped.parsers.external.ExternalParser$LineConsumer$<anonymous@89>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L89) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L93) |

## iped.parsers.external.ExternalParsersConfigReader

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReader.java#L57) · herda `—` · implementa `ExternalParsersConfigReaderMetKeys`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ExternalParsersConfigReader.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReader.java#L59) |
| `cmdCheckResultCache` (static) | `Map<String, Boolean>` | map | `new ConcurrentHashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReader.java#L61) |
| `lock` (static) | `Object` | scalar-or-object | `new Object()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReader.java#L63) |

## iped.parsers.external.ExternalParsersConfigReaderMetKeys

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L22) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `EXTERNAL_PARSERS_TAG` | `String` | scalar-or-object | `"external-parsers" ⇒ external-parsers` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L24) |
| `PARSER_TAG` | `String` | scalar-or-object | `"parser" ⇒ parser` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L26) |
| `COMMAND_TAG` | `String` | scalar-or-object | `"command" ⇒ command` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L28) |
| `CHECK_TAG` | `String` | scalar-or-object | `"check" ⇒ check` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L30) |
| `ERROR_CODES_TAG` | `String` | scalar-or-object | `"error-codes" ⇒ error-codes` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L32) |
| `MIMETYPES_TAG` | `String` | scalar-or-object | `"mime-types" ⇒ mime-types` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L34) |
| `MIMETYPE_TAG` | `String` | scalar-or-object | `"mime-type" ⇒ mime-type` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L36) |
| `METADATA_TAG` | `String` | scalar-or-object | `"metadata" ⇒ metadata` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L38) |
| `METADATA_MATCH_TAG` | `String` | scalar-or-object | `"match" ⇒ match` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L40) |
| `METADATA_KEY_ATTR` | `String` | scalar-or-object | `"key" ⇒ key` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L42) |
| `PARSER_NAME_TAG` | `String` | scalar-or-object | `"name" ⇒ name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L44) |
| `WIN_TOOL_PATH` | `String` | scalar-or-object | `"win-tool-path" ⇒ win-tool-path` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L46) |
| `OUTPUT_CHARSET` | `String` | scalar-or-object | `"output-charset" ⇒ output-charset` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L48) |
| `OUTPUT_IS_HTML` | `String` | scalar-or-object | `"outputIsHtml" ⇒ outputIsHtml` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L50) |
| `LINES_TO_IGNORE` | `String` | scalar-or-object | `"firstLinesToIgnore" ⇒ firstLinesToIgnore` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersConfigReaderMetKeys.java#L52) |

## iped.parsers.external.ExternalParsersFactory

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersFactory.java#L41) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `EXTERNAL_PARSER_PROP` (static) | `String` | scalar-or-object | `"tika.external.parsers" ⇒ tika.external.parsers` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParsersFactory.java#L43) |

## Testes e fixtures da família

Fixtures são listadas por caminho; não foram executadas nesta catalogação.

- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/external/ExternalParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/external/ExternalParserTest.java#L1)
