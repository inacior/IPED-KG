# parsers-registry: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.parsers.registry.RegRipperParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L46) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L51) |
| `FULL_REPORT_SUFFIX` (static) | `String` | scalar-or-object | `"_Full_Report" ⇒ _Full_Report` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L53) |
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(RegRipperParser.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L55) |
| `timeBiasStartTag` (static) | `String` | scalar-or-object | `"Bias -&gt; " ⇒ Bias -&gt;` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L57) |
| `timeBiasEndTag` (static) | `String` | scalar-or-object | `" (" ⇒ (` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L58) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L60) |
| `cmd` (static) | `String[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L61) |
| `TOOL_NAME` (static) | `String` | scalar-or-object | `"rip" ⇒ rip` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L62) |
| `tested` (static) | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L63) |
| `charset` (static) | `Charset` | scalar-or-object | `Charset.forName("UTF-8")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L64) |
| `rawParser` | `RawStringParser` | scalar-or-object | `new RawStringParser()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L66) |
| `TOOL_PATH_PROP` (static) | `String` | scalar-or-object | `TOOL_NAME + ".path" ⇒ rip.path` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L68) |
| `TOOL_PATH` | `String` | scalar-or-object | `System.getProperty(TOOL_PATH_PROP, "")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L69) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L74); `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L113). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `runCmdAndCreateReport` | `reportMetadata.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `reportName` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L242) |
| `runCmdAndCreateReport` | `reportMetadata.set` | `Indexer-Content-Type` | `"application/x-windows-registry-report"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L243) |
| `runCmdAndCreateReport` | `reportMetadata.set` | `isDecodedData` | `Boolean.TRUE.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L244) |
| `runCmdAndCreateReport` | `extractor.parseEmbedded` | `is` | `handler, reportMetadata, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L259) |

## iped.parsers.registry.RegRipperParser$<anonymous@300>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L300) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.registry.RegRipperParser$ContainerVolatile

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L346) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `progress` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L347) |

## iped.parsers.registry.RegistryParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegistryParser.java#L34) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegistryParser.java#L36) |
| `REGISTRY_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-windows-registry") ⇒ application/x-windows-registry` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegistryParser.java#L38) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `Collections.singleton(REGISTRY_MIME)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegistryParser.java#L40) |
| `defaultRegistryKeyParser` | `RegistryKeyParser` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegistryParser.java#L42) |
| `extractItems` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegistryParser.java#L44) |
| `keepInCaseData` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegistryParser.java#L45) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegistryParser.java#L49). A expressão pode depender de configuração; não é uma lista avaliada.

## iped.parsers.registry.SystemRegistries

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/SystemRegistries.java#L12) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `system` | `HashMap<String, RegistryFile>` | map | `new HashMap<String, RegistryFile>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/SystemRegistries.java#L13) |
| `software` | `HashMap<String, RegistryFile>` | map | `new HashMap<String, RegistryFile>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/SystemRegistries.java#L14) |
| `sam` | `HashMap<String, RegistryFile>` | map | `new HashMap<String, RegistryFile>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/SystemRegistries.java#L15) |
| `security` | `HashMap<String, RegistryFile>` | map | `new HashMap<String, RegistryFile>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/SystemRegistries.java#L16) |
| `ntUserDat` | `HashMap<String, RegistryFile>` | map | `new HashMap<String, RegistryFile>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/SystemRegistries.java#L18) |

Getters sem parâmetros (incluem propriedades computadas): [getNtUserDats()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/SystemRegistries.java#L82) → `Set<String>`.

## iped.parsers.registry.keys.AresKeyParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L26) · herda `HtmlKeyParser` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parse` | `kmeta.set` | `TikaCoreProperties.MODIFIED` | `kn.getLastWrittenAsDate()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L87) |
| `parse` | `kmeta.set` | `Indexer-Content-Type` | `"text/html"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L88) |
| `parse` | `kmeta.set` | `isDecodedData` | `Boolean.TRUE.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L89) |
| `parse` | `kmeta.set` | `hasChildren` | `"true"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L92) |
| `parse` | `kmeta.set` | `TikaCoreProperties.TITLE` | `"ROOT"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L95) |
| `parse` | `kmeta.set` | `TikaCoreProperties.TITLE` | `title` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L97) |
| `parse` | `extractor.parseEmbedded` | `keyStream` | `handler, kmeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L101) |

## iped.parsers.registry.keys.CertificateKeyParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/CertificateKeyParser.java#L25) · herda `HtmlKeyParser` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parseCertificateKey` | `kmeta.set` | `TikaCoreProperties.MODIFIED` | `kn.getLastWrittenAsDate()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/CertificateKeyParser.java#L76) |
| `parseCertificateKey` | `kmeta.set` | `HttpHeaders.CONTENT_TYPE` | `MediaType.application("pkix-cert").toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/CertificateKeyParser.java#L77) |
| `parseCertificateKey` | `kmeta.set` | `Indexer-Content-Type` | `MediaType.application("pkix-cert").toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/CertificateKeyParser.java#L78) |
| `parseCertificateKey` | `kmeta.add` | `TikaCoreProperties.TITLE` | `cert.getSubjectX500Principal().getName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/CertificateKeyParser.java#L80) |
| `parseCertificateKey` | `kmeta.set` | `isDecodedData` | `Boolean.TRUE.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/CertificateKeyParser.java#L81) |
| `parseCertificateKey` | `extractor.parseEmbedded` | `new ByteArrayInputStream(data)` | `handler, kmeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/CertificateKeyParser.java#L84) |

## iped.parsers.registry.keys.HtmlKeyParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L31) · herda `—` · implementa `RegistryKeyParser`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `valueNameDecoders` | `KeyPathPatternMap<String>` | scalar-or-object | `new KeyPathPatternMap<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L33) |
| `valueDataDecoders` | `KeyPathPatternMap<List<String>>` | scalar-or-object | `new KeyPathPatternMap<List<String>>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L34) |
| `FUNCTION_MARKER` (static) | `String` | scalar-or-object | `"function\\#2=" ⇒ function\#2=` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L36) |
| `hasDecoders` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L38) |
| `dateFormat` (static) | `ThreadLocal<DateFormat>` | scalar-or-object | `new ThreadLocal<DateFormat>(){ protected DateFormat initialValue() { return new SimpleDateFormat("dd/MM/yyyy HH:mm:ss"); } }` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L214) |

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parse` | `kmeta.set` | `TikaCoreProperties.MODIFIED` | `kn.getLastWrittenAsDate()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L50) |
| `parse` | `kmeta.set` | `Indexer-Content-Type` | `"text/html"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L51) |
| `parse` | `kmeta.set` | `isDecodedData` | `Boolean.TRUE.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L52) |
| `parse` | `kmeta.set` | `hasChildren` | `"true"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L54) |
| `parse` | `kmeta.set` | `TikaCoreProperties.TITLE` | `"ROOT"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L57) |
| `parse` | `kmeta.set` | `TikaCoreProperties.TITLE` | `title` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L59) |
| `parse` | `extractor.parseEmbedded` | `keyStream` | `handler, kmeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L63) |

## iped.parsers.registry.keys.HtmlKeyParser$<anonymous@214>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L214) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.registry.keys.KeyPathPatternMap

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/KeyPathPatternMap.java#L8) · herda `HashMap<String, V>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/KeyPathPatternMap.java#L13) |

## iped.parsers.registry.keys.MRUKeyParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/MRUKeyParser.java#L32) · herda `HtmlKeyParser` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parse` | `extractor.parseEmbedded` | `keyValueStream` | `handler, kmeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/MRUKeyParser.java#L57) |
| `generateMRUHtml` | `kmeta.add` | `TikaCoreProperties.TITLE` | `keyValue.getValueName() + "--" + fullPath.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/MRUKeyParser.java#L131) |
| `generateMRUHtml` | `kmeta.set` | `TikaCoreProperties.MODIFIED` | `dataUltimaModificacao` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/MRUKeyParser.java#L132) |
| `generateMRUHtml` | `kmeta.set` | `isDecodedData` | `Boolean.TRUE.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/MRUKeyParser.java#L133) |

## iped.parsers.registry.keys.RegistryKeyParser

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/RegistryKeyParser.java#L11) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.registry.keys.RegistryKeyParserFilter

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/RegistryKeyParserFilter.java#L3) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.registry.keys.RegistryKeyParserManager

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/RegistryKeyParserManager.java#L24) · herda `—` · implementa `RegistryKeyParserFilter`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `BASE_FOLDER` (static) | `String` | scalar-or-object | `"iped.parsers.registry.RegistryParser" ⇒ iped.parsers.registry.RegistryParser` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/RegistryKeyParserManager.java#L26) |
| `registroKeyParserManager` (static) | `RegistryKeyParserManager` | scalar-or-object | `new RegistryKeyParserManager()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/RegistryKeyParserManager.java#L29) |
| `map` | `KeyPathPatternMap<RegistryKeyParser>` | scalar-or-object | `new KeyPathPatternMap<RegistryKeyParser>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/RegistryKeyParserManager.java#L31) |
| `defaultRegistryKeyParser` | `RegistryKeyParser` | scalar-or-object | `new HtmlKeyParser()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/RegistryKeyParserManager.java#L32) |
| `engine` | `ScriptEngine` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/RegistryKeyParserManager.java#L33) |
| `inv` | `Invocable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/RegistryKeyParserManager.java#L34) |

Getters sem parâmetros (incluem propriedades computadas): [getRegistryKeyParserManager()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/RegistryKeyParserManager.java#L145) → `RegistryKeyParserManager`; [getDefaultRegistryKeyParser()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/RegistryKeyParserManager.java#L149) → `RegistryKeyParser`; [getInv()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/RegistryKeyParserManager.java#L200) → `Invocable`.

## iped.parsers.registry.keys.RegistryKeyParserManager$<anonymous@45>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/RegistryKeyParserManager.java#L45) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.registry.keys.RegistryKeyParserManager$<anonymous@66>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/RegistryKeyParserManager.java#L66) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.registry.keys.UserAssistKeyParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/UserAssistKeyParser.java#L31) · herda `HtmlKeyParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `knownFolders` (static) | `HashMap<String, String>` | map | `new HashMap<String, String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/UserAssistKeyParser.java#L32) |

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parse` | `extractor.parseEmbedded` | `keyValueStream` | `handler, kmeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/UserAssistKeyParser.java#L87) |
| `generateUserAssistHtml` | `kmeta.add` | `TikaCoreProperties.TITLE` | `rot13Name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/UserAssistKeyParser.java#L132) |
| `generateUserAssistHtml` | `kmeta.set` | `TikaCoreProperties.MODIFIED` | `dataUltimaModificacao` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/UserAssistKeyParser.java#L133) |
| `generateUserAssistHtml` | `kmeta.set` | `isDecodedData` | `Boolean.TRUE.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/UserAssistKeyParser.java#L134) |

## iped.parsers.registry.model.BigData

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/BigData.java#L6) · herda `CellContent` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `offsets` | `int[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/BigData.java#L12) |

Getters sem parâmetros (incluem propriedades computadas): [getData()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/BigData.java#L14) → `byte[]`; [getSubCellsOffsets()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/BigData.java#L58) → `ArrayList<Integer>`.

## iped.parsers.registry.model.CellContent

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/CellContent.java#L6) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `data` | `byte[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/CellContent.java#L7) |
| `reg` | `RegistryFile` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/CellContent.java#L8) |

Getters sem parâmetros (incluem propriedades computadas): [getCellDescriptor()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/CellContent.java#L15) → `String`; [getRegistryFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/CellContent.java#L19) → `RegistryFile`; [getSubCellsOffsets()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/CellContent.java#L23) → `ArrayList<Integer>`.

## iped.parsers.registry.model.DataCell

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/DataCell.java#L6) · herda `CellContent` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getCellDescriptor()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/DataCell.java#L11) → `String`.

## iped.parsers.registry.model.HiveBin

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/HiveBin.java#L3) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `header` | `byte[]` | array | `new byte[32]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/HiveBin.java#L4) |
| `size` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/HiveBin.java#L5) |
| `offset` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/HiveBin.java#L6) |
| `data` | `byte[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/HiveBin.java#L7) |

## iped.parsers.registry.model.HiveCell

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/HiveCell.java#L3) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `size` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/HiveCell.java#L5) |
| `cellContent` | `CellContent` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/HiveCell.java#L6) |

Getters sem parâmetros (incluem propriedades computadas): [isAllocated()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/HiveCell.java#L8) → `boolean`; [getSize()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/HiveCell.java#L12) → `int`; [getCellContent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/HiveCell.java#L20) → `CellContent`.

## iped.parsers.registry.model.IndexRoot

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/IndexRoot.java#L5) · herda `CellContent` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getSubKeysListCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/IndexRoot.java#L11) → `int`; [getOffsets()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/IndexRoot.java#L16) → `int[]`.

## iped.parsers.registry.model.KeyNode

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L14) · herda `CellContent` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `values` | `KeyValue[]` | array | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L16) |

Getters sem parâmetros (incluem propriedades computadas): [getLastWrittenAsDate()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L23) → `Date`; [getLastWrittenTimestamp()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L30) → `FileTime`; [getParentOffset()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L52) → `int`; [getSubKeysCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L57) → `int`; [getValuesCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L62) → `int`; [getKeyName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L67) → `String`; [getSubKeys()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L83) → `ArrayList<KeyNode>`; [getSubKeyOffsets()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L99) → `ArrayList<Integer>`; [getPath()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L135) → `String`; [getSubCellsOffsets()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L167) → `ArrayList<Integer>`; [getValues()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L243) → `KeyValue[]`; [getValueOffsets()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L269) → `Collection<? extends Integer>`.

## iped.parsers.registry.model.KeyValue

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L13) · herda `CellContent` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `dataOffset` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L14) |
| `REG_NONE` (static) | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L16) |
| `REG_SZ` (static) | `int` | scalar-or-object | `1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L17) |
| `REG_EXPAND_SZ` (static) | `int` | scalar-or-object | `2` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L18) |
| `REG_BINARY` (static) | `int` | scalar-or-object | `3` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L19) |
| `REG_DWORD` (static) | `int` | scalar-or-object | `4` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L20) |
| `REG_DWORD_BIGENDIAN` (static) | `int` | scalar-or-object | `5` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L21) |
| `REG_LINK` (static) | `int` | scalar-or-object | `6` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L22) |
| `REG_MULTI_SZ` (static) | `int` | scalar-or-object | `7` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L23) |
| `REG_RESOURCE_LIST` (static) | `int` | scalar-or-object | `8` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L24) |
| `REG_FULL_RESOURCE_DESCRIPTOR` (static) | `int` | scalar-or-object | `9` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L25) |
| `REG_RESOURCE_REQUIREMENTS_LIST` (static) | `int` | scalar-or-object | `10` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L26) |
| `REG_QWORD` (static) | `int` | scalar-or-object | `11` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L27) |
| `dateFormat` (static) | `ThreadLocal<DateFormat>` | scalar-or-object | `new ThreadLocal<DateFormat>(){ protected DateFormat initialValue() { return new SimpleDateFormat("dd/MM/yyyy HH:mm:ss"); } }` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L178) |

Getters sem parâmetros (incluem propriedades computadas): [getValueName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L33) → `String`; [getValueDatatype()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L39) → `int`; [getSubCellsOffsets()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L44) → `ArrayList<Integer>`; [getValueData()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L60) → `byte[]`; [getValueDataAsPosixDate()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L92) → `Date`; [getValueDataAsInt()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L101) → `int`; [getValueDataAsDate()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L115) → `Date`; [getValueBDataAsString()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L138) → `String`; [getValueDataAsString()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L184) → `String`.

## iped.parsers.registry.model.KeyValue$<anonymous@178>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L178) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.registry.model.Registry

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/Registry.java#L5) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `fileHeader` | `byte[]` | array | `new byte[4096]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/Registry.java#L6) |

## iped.parsers.registry.model.RegistryFile

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/RegistryFile.java#L26) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `file` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/RegistryFile.java#L27) |
| `rootCellOffset` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/RegistryFile.java#L29) |
| `readCells` | `HashMap<Integer, HiveCell>` | map | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/RegistryFile.java#L30) |
| `ras` | `RandomAccessFile` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/RegistryFile.java#L31) |
| `hbinSize` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/RegistryFile.java#L32) |
| `currentKeyFilter` | `RegistryKeyParserFilter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/RegistryFile.java#L33) |

Getters sem parâmetros (incluem propriedades computadas): [getFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/RegistryFile.java#L39) → `File`; [getRootCell()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/RegistryFile.java#L205) → `HiveCell`.

## iped.parsers.registry.model.RegistryFile$<anonymous@243>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/RegistryFile.java#L243) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.registry.model.RegistryFileException

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/RegistryFileException.java#L3) · herda `Exception` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/RegistryFileException.java#L8) |

## iped.parsers.registry.model.SubKeysList

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/SubKeysList.java#L5) · herda `CellContent` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getSubKeysCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/SubKeysList.java#L11) → `int`; [getOffsets()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/SubKeysList.java#L16) → `int[]`.

## Testes e fixtures da família

Fixtures são listadas por caminho; não foram executadas nesta catalogação.

- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/registry/RegRipperParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/registry/RegRipperParserTest.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/registry/RegistryParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/registry/RegistryParserTest.java#L1)
