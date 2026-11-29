# parsers-compress: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.parsers.compress.LZFSEParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/LZFSEParser.java#L33) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/LZFSEParser.java#L38) |
| `LZFSE_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-lzfse") ⇒ application/x-lzfse` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/LZFSEParser.java#L39) |
| `MAX_MEM_SIZE` (static) | `int` | scalar-or-object | `1 << 23` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/LZFSEParser.java#L40) |

`getSupportedTypes` retorna: `Collections.singleton(LZFSE_MIME)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/LZFSEParser.java#L44). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parse` | `subMeta.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `metadata.get(TikaCoreProperties.RESOURCE_NAME_KEY)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/LZFSEParser.java#L75) |
| `parse` | `extractor.parseEmbedded` | `subitemStream` | `handler, subMeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/LZFSEParser.java#L83) |

## iped.parsers.compress.PackageParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L84) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-5331043266963888708L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L87) |
| `ZIP` (static) | `MediaType` | scalar-or-object | `MediaType.APPLICATION_ZIP` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L89) |
| `JAR` (static) | `MediaType` | scalar-or-object | `MediaType.application("java-archive") ⇒ application/java-archive` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L90) |
| `AR` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-archive") ⇒ application/x-archive` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L91) |
| `CPIO` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-cpio") ⇒ application/x-cpio` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L92) |
| `DUMP` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-tika-unix-dump") ⇒ application/x-tika-unix-dump` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L93) |
| `TAR` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-tar") ⇒ application/x-tar` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L94) |
| `SEVENZ` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-7z-compressed") ⇒ application/x-7z-compressed` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L95) |
| `ARJ` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-arj") ⇒ application/x-arj` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L96) |
| `OOXML` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-tika-ooxml") ⇒ application/x-tika-ooxml` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L97) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `MediaType.set(ZIP, JAR, AR, CPIO, DUMP, TAR, SEVENZ, ARJ, OOXML)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L99) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L129). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parse` | `metadata.set` | `CONTENT_TYPE` | `type.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L177) |
| `parse` | `metadata.add` | `TikaCoreProperties.TIKA_META_EXCEPTION_WARNING` | `e.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L214) |
| `createParent` | `entrydata.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L373) |
| `createParent` | `entrydata.set` | `IpedEmbeddeFolder` | `"true"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L374) |
| `createParent` | `entrydata.set` | `itemVirtualIdentifier` | `name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L375) |
| `createParent` | `entrydata.set` | `parentVirtualIdentifier` | `parent` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L376) |
| `createParent` | `extractor.parseEmbedded` | `new ByteArrayInputStream(new byte[0])` | `xhtml, entrydata, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L377) |
| `parseEntry` | `entrydata.set` | `TikaCoreProperties.MODIFIED` | `entry.getLastModifiedDate()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L389) |
| `parseEntry` | `entrydata.set` | `Metadata.CONTENT_LENGTH` | `Long.toString(entry.getSize())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L391) |
| `parseEntry` | `entrydata.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L394) |
| `parseEntry` | `entrydata.set` | `TikaCoreProperties.EMBEDDED_RELATIONSHIP_ID` | `name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L395) |
| `parseEntry` | `entrydata.set` | `itemVirtualIdentifier` | `name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L396) |
| `parseEntry` | `entrydata.set` | `IpedLastAccessedDate` | `((X000A_NTFS)zef).getAccessJavaTime()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L413) |
| `parseEntry` | `entrydata.set` | `TikaCoreProperties.CREATED` | `((X000A_NTFS)zef).getCreateJavaTime()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L414) |
| `parseEntry` | `entrydata.set` | `IpedLastAccessedDate` | `((X5455_ExtendedTimestamp)zef).getAccessJavaTime()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L417) |
| `parseEntry` | `entrydata.set` | `TikaCoreProperties.CREATED` | `((X5455_ExtendedTimestamp)zef).getCreateJavaTime()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L418) |
| `parseEntry` | `entrydata.set` | `parentVirtualIdentifier` | `parent` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L422) |
| `parseEntry` | `entrydata.set` | `IpedEmbeddeFolder` | `"true"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L424) |
| `parseEntry` | `extractor.parseEmbedded` | `tis` | `xhtml, entrydata, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L431) |

## iped.parsers.compress.PackageParser$<anonymous@295>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L295) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getInputStream()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L301) → `InputStream`; [getSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L306) → `Object`.

## iped.parsers.compress.PackageParser$<anonymous@314>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L314) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getInputStream()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L320) → `InputStream`; [getSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L325) → `Object`.

## iped.parsers.compress.PackageParser$BooleanWrapper

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L380) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `bool` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L381) |

## iped.parsers.compress.PackageParser$EntryInputStreamFactory

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L284) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getInputStream()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L288) → `InputStream`; [getSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L290) → `Object`.

## iped.parsers.compress.PackageParser$SevenZWrapper

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L439) · herda `ArchiveInputStream` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `file` | `SevenZFile` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L440) |

Getters sem parâmetros (incluem propriedades computadas): [getNextEntry()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L461) → `ArchiveEntry`.

## iped.parsers.compress.RARParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L59) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `6157727985054451501L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L61) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `Collections.singleton(MediaType.application("x-rar-compressed"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L62) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L67). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parseSubitem` | `entrydata.set` | `IpedEmbeddeFolder` | `"true"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L149) |
| `parseSubitem` | `entrydata.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `header.getFileNameString().replace("\\", "/")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L151) |
| `parseSubitem` | `entrydata.set` | `TikaCoreProperties.CREATED` | `header.getCTime()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L152) |
| `parseSubitem` | `entrydata.set` | `TikaCoreProperties.MODIFIED` | `header.getMTime()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L153) |
| `parseSubitem` | `entrydata.set` | `IpedLastAccessedDate` | `header.getATime()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L154) |
| `parseSubitem` | `entrydata.set` | `itemVirtualIdentifier` | `header.getFileNameString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L155) |
| `parseSubitem` | `entrydata.set` | `parentVirtualIdentifier` | `parent` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L156) |
| `parseSubitem` | `extractor.parseEmbedded` | `subFile` | `handler, entrydata, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L159) |

## iped.parsers.compress.SevenZipParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L59) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L64) |
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(SevenZipParser.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L66) |
| `ISO9660` (static) | `String` | scalar-or-object | `"x-iso9660-image" ⇒ x-iso9660-image` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L68) |
| `UDF` (static) | `String` | scalar-or-object | `"x-udf-image" ⇒ x-udf-image` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L69) |
| `RAR` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-rar-compressed") ⇒ application/x-rar-compressed` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L70) |
| `inited` (static) | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L72) |
| `supportedTypes` (static) | `Set<MediaType>` | collection | `getTypes()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L74) |

Getters sem parâmetros (incluem propriedades computadas): [getTypes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L76) → `Set<MediaType>`.

`getSupportedTypes` retorna: `supportedTypes` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L118). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parseSubitem` | `entrydata.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `subitemPath` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L365) |
| `parseSubitem` | `entrydata.set` | `itemVirtualIdentifier` | `item.getPath()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L366) |
| `parseSubitem` | `entrydata.set` | `parentVirtualIdentifier` | `parentPath` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L367) |
| `parseSubitem` | `entrydata.set` | `TikaCoreProperties.CREATED` | `item.getCreationTime()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L368) |
| `parseSubitem` | `entrydata.set` | `TikaCoreProperties.MODIFIED` | `item.getLastWriteTime()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L369) |
| `parseSubitem` | `entrydata.set` | `IpedLastAccessedDate` | `item.getLastAccessTime()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L370) |
| `parseSubitem` | `entrydata.set` | `IpedEmbeddeFolder` | `"true"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L372) |
| `parseSubitem` | `extractor.parseEmbedded` | `is` | `handler, entrydata, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L375) |
| `parseMissingSubFolder` | `entrydata.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `subitemPath` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L390) |
| `parseMissingSubFolder` | `entrydata.set` | `itemVirtualIdentifier` | `path` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L391) |
| `parseMissingSubFolder` | `entrydata.set` | `parentVirtualIdentifier` | `parentPath` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L392) |
| `parseMissingSubFolder` | `entrydata.set` | `IpedEmbeddeFolder` | `"true"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L393) |
| `parseMissingSubFolder` | `extractor.parseEmbedded` | `is` | `handler, entrydata, true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L395) |

## iped.parsers.compress.SevenZipParser$MyExtractCallback

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L244) · herda `—` · implementa `IArchiveExtractCallback`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `simpleInArchive` | `ISimpleInArchive` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L246) |
| `tmp` | `TemporaryResources` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L247) |
| `fileMap` | `TreeMap<String, SubFile>` | map | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L248) |
| `item` | `ISimpleInArchiveItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L249) |
| `handler` | `ContentHandler` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L250) |
| `extractor` | `EmbeddedDocumentExtractor` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L251) |
| `tmpBuf` | `byte[]` | array | `new byte[32 * 1024 * 1024]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L253) |
| `bufPos` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L254) |
| `tmpFile` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L255) |
| `extractFiles` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L256) |

## iped.parsers.compress.SevenZipParser$MyExtractCallback$<anonymous@280>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L280) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.compress.SevenZipParser$SubFile

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L234) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `file` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L235) |
| `item` | `ISimpleInArchiveItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L236) |

## Testes e fixtures da família

Fixtures são listadas por caminho; não foram executadas nesta catalogação.

- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/compress/PackageParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/compress/PackageParserTest.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/compress/RARParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/compress/RARParserTest.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/compress/SevenZipParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/compress/SevenZipParserTest.java#L1)
