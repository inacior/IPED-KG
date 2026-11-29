# iped-api: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.configuration.Configurable

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/configuration/Configurable.java#L21) · herda `Serializable` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getResourceLookupFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/configuration/Configurable.java#L29) → `DirectoryStream.Filter<Path>`; [getConfiguration()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/configuration/Configurable.java#L57) → `T`.

## iped.configuration.EnabledInterface

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/configuration/EnabledInterface.java#L3) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [isEnabled()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/configuration/EnabledInterface.java#L5) → `boolean`.

## iped.configuration.IConfigurationDirectory

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/configuration/IConfigurationDirectory.java#L8) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `IPED_CONF_PATH` (static) | `String` | scalar-or-object | `"iped.configPath" ⇒ iped.configPath` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/configuration/IConfigurationDirectory.java#L10) |
| `IPED_ROOT` (static) | `String` | scalar-or-object | `"iped.root" ⇒ iped.root` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/configuration/IConfigurationDirectory.java#L12) |
| `IPED_APP_ROOT` (static) | `String` | scalar-or-object | `"iped.app.root" ⇒ iped.app.root` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/configuration/IConfigurationDirectory.java#L14) |

Getters sem parâmetros (incluem propriedades computadas): [getResourceLookupFolders()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/configuration/IConfigurationDirectory.java#L18) → `List<Path>`.

## iped.configuration.ObjectManager

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/configuration/ObjectManager.java#L16) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getObjects()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/configuration/ObjectManager.java#L41) → `Set<T>`.

## iped.data.IBookmarks

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IBookmarks.java#L27) · herda `Serializable` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getIndexDir()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IBookmarks.java#L39) → `File`; [getBookmarkMap()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IBookmarks.java#L47) → `Map<Integer, String>`; [getLastId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IBookmarks.java#L53) → `int`; [getTotalItens()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IBookmarks.java#L55) → `int`; [getTotalChecked()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IBookmarks.java#L58) → `int`; [getTypedWords()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IBookmarks.java#L60) → `LinkedHashSet<String>`; [getUsedColors()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IBookmarks.java#L100) → `Set<Color>`.

## iped.data.ICaseData

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/ICaseData.java#L13) · herda `Serializable` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `TIMEZONE_INFO_KEY` (static) | `String` | scalar-or-object | `"TimeZones" ⇒ TimeZones` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/ICaseData.java#L15) |

Getters sem parâmetros (incluem propriedades computadas): [getDiscoveredEvidences()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/ICaseData.java#L36) → `int`; [getDiscoveredVolume()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/ICaseData.java#L41) → `long`; [isIpedReport()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/ICaseData.java#L84) → `boolean`.

## iped.data.IHashValue

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IHashValue.java#L14) · herda `—` · implementa `Comparable<IHashValue>, Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IHashValue.java#L19) |

Getters sem parâmetros (incluem propriedades computadas): [getBytes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IHashValue.java#L21) → `byte[]`; [hashCode()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IHashValue.java#L50) → `int`.

## iped.data.IIPEDSource

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L22) · herda `Closeable` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `INDEX_DIR` | `String` | scalar-or-object | `"index" ⇒ index` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L24) |
| `MODULE_DIR` | `String` | scalar-or-object | `"iped" ⇒ iped` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L25) |
| `SLEUTH_DB` | `String` | scalar-or-object | `"sleuth.db" ⇒ sleuth.db` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L26) |

Getters sem parâmetros (incluem propriedades computadas): [getAnalyzer()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L31) → `Analyzer`; [getLeafReader()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L33) → `LeafReader`; [getAtomicReader()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L35) → `LeafReader`; [getCaseDir()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L37) → `File`; [getLeafCategories()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L39) → `List<String>`; [getExtraAttributes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L43) → `Set<String>`; [getIndex()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L47) → `File`; [getKeywords()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L53) → `Set<String>`; [getLastId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L55) → `int`; [getBookmarks()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L63) → `IBookmarks`; [getModuleDir()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L65) → `File`; [getMultiBookmarks()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L67) → `IMultiBookmarks`; [getReader()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L69) → `IndexReader`; [getSearcher()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L71) → `IndexSearcher`; [getSourceId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L73) → `int`; [getTotalItems()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L75) → `int`; [getEvidenceUUIDs()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IIPEDSource.java#L77) → `Set<String>`.

## iped.data.IItem

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L32) · herda `IItemReader` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getAccessDate()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L69) → `Date`; [getBufferedInputStream()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L76) → `BufferedInputStream`; [getCategories()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L83) → `String`; [getCategorySet()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L89) → `HashSet<String>`; [getCreationDate()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L94) → `Date`; [getIdInDataSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L97) → `String`; [getInputStreamFactory()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L99) → `ISeekableInputStreamFactory`; [getExtraAttributeMap()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L119) → `Map<String, Object>`; [getFileOffset()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L126) → `long`; [getHashValue()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L128) → `IHashValue`; [getLabels()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L134) → `List<String>`; [getParentIds()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L140) → `List<Integer>`; [getParentIdsString()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L146) → `String`; [getParsedTextCache()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L153) → `String`; [getTextReader()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L156) → `Reader`; [getChangeDate()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L158) → `Date`; [getSeekableByteChannel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L160) → `SeekableByteChannel`; [getSeekableInputStream()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L166) → `SeekableInputStream`; [getTempFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L176) → `File`; [getTikaStream()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L184) → `TikaInputStream`; [hasTmpFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L186) → `boolean`; [isParsed()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L191) → `boolean`; [isQueueEnd()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L196) → `boolean`; [isToAddToCase()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L202) → `boolean`; [isToExtract()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L208) → `boolean`; [isToIgnore()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L215) → `boolean`; [isToSumVolume()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L217) → `boolean`.

## iped.data.IItemId

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemId.java#L12) · herda `Comparable<IItemId>` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemId.java#L14) → `int`; [getSourceId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemId.java#L16) → `int`.

## iped.data.IItemReader

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L21) · herda `IStreamSource` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L26) → `int`; [getParentId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L32) → `Integer`; [getSubitemId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L37) → `Integer`; [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L42) → `String`; [getExt()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L48) → `String`; [getType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L53) → `String`; [getMediaType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L59) → `MediaType`; [getCategorySet()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L61) → `HashSet<String>`; [getPath()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L66) → `String`; [getLength()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L71) → `Long`; [getHash()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L77) → `String`; [isDeleted()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L83) → `boolean`; [isCarved()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L89) → `boolean`; [isSubItem()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L94) → `boolean`; [isDir()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L100) → `boolean`; [isRoot()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L105) → `boolean`; [isTimedOut()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L110) → `boolean`; [hasChildren()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L116) → `boolean`; [getTempFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L123) → `File`; [getIdInDataSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L125) → `String`; [getInputStreamFactory()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L127) → `ISeekableInputStreamFactory`; [getViewFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L134) → `File`; [hasPreview()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L136) → `boolean`; [getPreviewBaseFolder()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L138) → `File`; [getPreviewExt()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L140) → `String`; [getPreviewSeekeableInputStream()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L142) → `SeekableInputStream`; [getThumb()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L144) → `byte[]`; [getBufferedInputStream()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L146) → `BufferedInputStream`; [getImageInputStream()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L148) → `ImageInputStream`; [getModDate()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L153) → `Date`; [getCreationDate()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L155) → `Date`; [getAccessDate()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L157) → `Date`; [getChangeDate()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L159) → `Date`; [getExtraAttributeMap()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L163) → `Map<String, Object>`; [getDataSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L165) → `IDataSource`; [getMetadata()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L170) → `Metadata`.

## iped.data.IMultiBookmarks

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IMultiBookmarks.java#L26) · herda `Serializable` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getBookmarkSet()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IMultiBookmarks.java#L51) → `Set<String>`; [getSingleBookmarks()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IMultiBookmarks.java#L55) → `Collection<IBookmarks>`; [getTotalChecked()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IMultiBookmarks.java#L57) → `int`; [getTypedWords()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IMultiBookmarks.java#L59) → `LinkedHashSet<String>`; [getUsedColors()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IMultiBookmarks.java#L106) → `Set<Color>`.

## iped.data.SelectionListener

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/SelectionListener.java#L8) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.datasource.IDataSource

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/datasource/IDataSource.java#L14) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/datasource/IDataSource.java#L16) → `String`; [getSourceFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/datasource/IDataSource.java#L18) → `File`; [getUUID()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/datasource/IDataSource.java#L20) → `String`.

## iped.exception.IPEDException

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/exception/IPEDException.java#L3) · herda `RuntimeException` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/exception/IPEDException.java#L8) |

## iped.exception.ParseException

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/exception/ParseException.java#L12) · herda `Exception` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/exception/ParseException.java#L17) |

## iped.exception.QueryNodeException

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/exception/QueryNodeException.java#L12) · herda `Exception` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/exception/QueryNodeException.java#L14) |

## iped.exception.ZipBombException

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/exception/ZipBombException.java#L5) · herda `IOException` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `MAX_COMPRESSION` (static) | `int` | scalar-or-object | `100` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/exception/ZipBombException.java#L7) |
| `ZIPBOMB_MIN_SIZE` (static) | `int` | scalar-or-object | `1024 * 1024 * 1024` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/exception/ZipBombException.java#L8) |
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/exception/ZipBombException.java#L13) |

## iped.io.ISeekableInputStreamFactory

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/io/ISeekableInputStreamFactory.java#L6) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getDataSourceURI()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/io/ISeekableInputStreamFactory.java#L10) → `URI`.

## iped.io.IStreamSource

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/io/IStreamSource.java#L7) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getSeekableInputStream()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/io/IStreamSource.java#L9) → `SeekableInputStream`; [getSeekableByteChannel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/io/IStreamSource.java#L11) → `SeekableByteChannel`; [getTempFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/io/IStreamSource.java#L13) → `File`.

## iped.io.SeekableInputStream

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/io/SeekableInputStream.java#L6) · herda `InputStream` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `markedPos` | `long` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/io/SeekableInputStream.java#L8) |

## iped.io.URLUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/io/URLUtil.java#L6) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.localization.LocaleResolver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/localization/LocaleResolver.java#L5) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOCALE_SYS_PROP` (static) | `String` | scalar-or-object | `"iped-locale" ⇒ iped-locale` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/localization/LocaleResolver.java#L7) |

Getters sem parâmetros (incluem propriedades computadas): [getLocale()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/localization/LocaleResolver.java#L9) → `Locale`; [getLocaleString()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/localization/LocaleResolver.java#L14) → `String`.

## iped.localization.LocalizedProperties

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/localization/LocalizedProperties.java#L8) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `BUNDLE_NAME` (static) | `String` | scalar-or-object | `"iped-properties" ⇒ iped-properties` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/localization/LocalizedProperties.java#L10) |
| `RESOURCE_BUNDLE` (static) | `ResourceBundle` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/localization/LocalizedProperties.java#L12) |
| `map` (static) | `Map<String, String>` | map | `new TreeMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/localization/LocalizedProperties.java#L14) |
| `invertedMap` (static) | `Map<String, String>` | map | `new TreeMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/localization/LocalizedProperties.java#L15) |

## iped.localization.Messages

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/localization/Messages.java#L20) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `BUNDLES_FOLDER` (static) | `String` | scalar-or-object | `"localization" ⇒ localization` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/localization/Messages.java#L22) |
| `BUNDLES_FOLDER_PREFIX` (static) | `String` | scalar-or-object | `"iped-app/resources/" ⇒ iped-app/resources/` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/localization/Messages.java#L23) |

## iped.localization.Messages$UTF8Control

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/localization/Messages.java#L52) · herda `Control` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.properties.BasicProps

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L6) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ID` (static) | `String` | scalar-or-object | `"id" ⇒ id` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L8) |
| `PARENTID` (static) | `String` | scalar-or-object | `"parentId" ⇒ parentId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L9) |
| `PARENTIDs` (static) | `String` | scalar-or-object | `"parentIds" ⇒ parentIds` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L10) |
| `EVIDENCE_UUID` (static) | `String` | scalar-or-object | `"evidenceUUID" ⇒ evidenceUUID` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L11) |
| `NAME` (static) | `String` | scalar-or-object | `"name" ⇒ name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L12) |
| `EXT` (static) | `String` | scalar-or-object | `"ext" ⇒ ext` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L13) |
| `TYPE` (static) | `String` | scalar-or-object | `"type" ⇒ type` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L14) |
| `LENGTH` (static) | `String` | scalar-or-object | `"size" ⇒ size` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L15) |
| `CREATED` (static) | `String` | scalar-or-object | `"created" ⇒ created` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L16) |
| `ACCESSED` (static) | `String` | scalar-or-object | `"accessed" ⇒ accessed` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L17) |
| `MODIFIED` (static) | `String` | scalar-or-object | `"modified" ⇒ modified` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L18) |
| `CHANGED` (static) | `String` | scalar-or-object | `"changed" ⇒ changed` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L19) |
| `PATH` (static) | `String` | scalar-or-object | `"path" ⇒ path` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L20) |
| `CATEGORY` (static) | `String` | scalar-or-object | `"category" ⇒ category` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L21) |
| `DELETED` (static) | `String` | scalar-or-object | `"deleted" ⇒ deleted` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L22) |
| `CONTENT` (static) | `String` | scalar-or-object | `"content" ⇒ content` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L23) |
| `HASH` (static) | `String` | scalar-or-object | `"hash" ⇒ hash` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L24) |
| `ISDIR` (static) | `String` | scalar-or-object | `"isDir" ⇒ isDir` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L25) |
| `ISROOT` (static) | `String` | scalar-or-object | `"isRoot" ⇒ isRoot` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L26) |
| `HASCHILD` (static) | `String` | scalar-or-object | `"hasChildren" ⇒ hasChildren` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L27) |
| `CARVED` (static) | `String` | scalar-or-object | `"carved" ⇒ carved` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L28) |
| `SUBITEM` (static) | `String` | scalar-or-object | `"subitem" ⇒ subitem` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L29) |
| `SUBITEMID` (static) | `String` | scalar-or-object | `"subitemId" ⇒ subitemId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L30) |
| `OFFSET` (static) | `String` | scalar-or-object | `"offset" ⇒ offset` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L31) |
| `TIMEOUT` (static) | `String` | scalar-or-object | `"timeout" ⇒ timeout` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L32) |
| `CONTENTTYPE` (static) | `String` | scalar-or-object | `"contentType" ⇒ contentType` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L33) |
| `TREENODE` (static) | `String` | scalar-or-object | `"treeNode" ⇒ treeNode` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L34) |
| `THUMB` (static) | `String` | scalar-or-object | `"thumbnail" ⇒ thumbnail` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L35) |
| `META_ADDRESS` (static) | `String` | scalar-or-object | `"metaAddress" ⇒ metaAddress` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L36) |
| `MFT_SEQUENCE` (static) | `String` | scalar-or-object | `"MFTSequence" ⇒ MFTSequence` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L37) |
| `FILESYSTEM_ID` (static) | `String` | scalar-or-object | `"fileSystemId" ⇒ fileSystemId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L38) |
| `TIMESTAMP` (static) | `String` | scalar-or-object | `"timeStamp" ⇒ timeStamp` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L39) |
| `TIME_EVENT` (static) | `String` | scalar-or-object | `"timeEvent" ⇒ timeEvent` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L40) |
| `TRACK_ID` (static) | `String` | scalar-or-object | `"trackId" ⇒ trackId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L42) |
| `PARENT_TRACK_ID` (static) | `String` | scalar-or-object | `"parentTrackId" ⇒ parentTrackId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L43) |
| `CONTAINER_TRACK_ID` (static) | `String` | scalar-or-object | `"containerTrackId" ⇒ containerTrackId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L44) |
| `SET` (static) | `Set<String>` | collection | `getBasicProps()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L46) |

Getters sem parâmetros (incluem propriedades computadas): [getBasicProps()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L48) → `Set<String>`.

## iped.properties.ExtraProperties

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L16) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `GLOBAL_ID` (static) | `String` | scalar-or-object | `"globalId" ⇒ globalId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L18) |
| `TIKA_PARSER_USED` (static) | `String` | scalar-or-object | `TikaCoreProperties.TIKA_PARSED_BY.getName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L20) |
| `DATASOURCE_READER` (static) | `String` | scalar-or-object | `"X-Reader" ⇒ X-Reader` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L22) |
| `EMBEDDED_FOLDER` (static) | `String` | scalar-or-object | `"IpedEmbeddeFolder" ⇒ IpedEmbeddeFolder` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L24) |
| `ACCESSED` (static) | `Property` | scalar-or-object | `Property.internalDate("IpedLastAccessedDate") ⇒ IpedLastAccessedDate` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L26) |
| `VISIT_DATE` (static) | `Property` | scalar-or-object | `Property.internalDate("visitDate") ⇒ visitDate` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L28) |
| `DOWNLOAD_DATE` (static) | `Property` | scalar-or-object | `Property.internalDate("downloadDate") ⇒ downloadDate` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L30) |
| `DOWNLOAD_TOTAL_BYTES` (static) | `String` | scalar-or-object | `"totalBytes" ⇒ totalBytes` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L32) |
| `DOWNLOAD_RECEIVED_BYTES` (static) | `String` | scalar-or-object | `"receivedBytes" ⇒ receivedBytes` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L34) |
| `DELETED` (static) | `String` | scalar-or-object | `"IpedDeletedEmbeddedItem" ⇒ IpedDeletedEmbeddedItem` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L36) |
| `MESSAGE_PREFIX` (static) | `String` | scalar-or-object | `"Message-" ⇒ Message-` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L38) |
| `MESSAGE_SUBJECT` (static) | `String` | scalar-or-object | `MESSAGE_PREFIX + "Subject" ⇒ Message-Subject` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L40) |
| `CONVERSATION_PREFIX` (static) | `String` | scalar-or-object | `"Conversation:" ⇒ Conversation:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L42) |
| `CONVERSATION_ID` (static) | `String` | scalar-or-object | `CONVERSATION_PREFIX + "id" ⇒ Conversation:id` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L44) |
| `CONVERSATION_ACCOUNT` (static) | `String` | scalar-or-object | `CONVERSATION_PREFIX + "Account" ⇒ Conversation:Account` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L46) |
| `CONVERSATION_NAME` (static) | `String` | scalar-or-object | `CONVERSATION_PREFIX + "Name" ⇒ Conversation:Name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L48) |
| `CONVERSATION_TYPE` (static) | `String` | scalar-or-object | `CONVERSATION_PREFIX + "Type" ⇒ Conversation:Type` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L50) |
| `CONVERSATION_IS_OWNER_ADMIN` (static) | `Property` | scalar-or-object | `Property.internalBoolean(CONVERSATION_PREFIX + "isOwnerAdmin") ⇒ Conversation:isOwnerAdmin` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L52) |
| `CONVERSATION_ADMINS` (static) | `String` | scalar-or-object | `CONVERSATION_PREFIX + "Admins" ⇒ Conversation:Admins` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L54) |
| `CONVERSATION_PARTICIPANTS` (static) | `String` | scalar-or-object | `CONVERSATION_PREFIX + "Participants" ⇒ Conversation:Participants` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L56) |
| `CONVERSATION_MESSAGES_COUNT` (static) | `Property` | scalar-or-object | `Property.internalInteger(CONVERSATION_PREFIX + "messagesCount") ⇒ Conversation:messagesCount` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L58) |
| `CONVERSATION_SUFFIX_ID` (static) | `String` | scalar-or-object | `":id" ⇒ :id` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L60) |
| `CONVERSATION_SUFFIX_NAME` (static) | `String` | scalar-or-object | `":name" ⇒ :name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L61) |
| `CONVERSATION_SUFFIX_PHONE` (static) | `String` | scalar-or-object | `":phoneNumber" ⇒ :phoneNumber` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L62) |
| `CONVERSATION_SUFFIX_USERNAME` (static) | `String` | scalar-or-object | `":username" ⇒ :username` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L63) |
| `COMMUNICATION_PREFIX` (static) | `String` | scalar-or-object | `"Communication:" ⇒ Communication:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L65) |
| `COMMUNICATION_DIRECTION` (static) | `String` | scalar-or-object | `COMMUNICATION_PREFIX + "Direction" ⇒ Communication:Direction` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L67) |
| `COMMUNICATION_FROM` (static) | `String` | scalar-or-object | `COMMUNICATION_PREFIX + "From" ⇒ Communication:From` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L69) |
| `COMMUNICATION_TO` (static) | `String` | scalar-or-object | `COMMUNICATION_PREFIX + "To" ⇒ Communication:To` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L71) |
| `COMMUNICATION_DATE` (static) | `Property` | scalar-or-object | `Property.internalDate(COMMUNICATION_PREFIX + "Date") ⇒ Communication:Date` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L73) |
| `MESSAGE_DATE` (static) | `Property` | scalar-or-object | `COMMUNICATION_DATE ⇒ Communication:Date` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L75) |
| `PARTICIPANTS` (static) | `String` | scalar-or-object | `COMMUNICATION_PREFIX + "Participants" ⇒ Communication:Participants` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L77) |
| `GROUP_ID` (static) | `String` | scalar-or-object | `"GroupID" ⇒ GroupID` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L79) |
| `IS_GROUP_MESSAGE` (static) | `String` | scalar-or-object | `"isGroupMessage" ⇒ isGroupMessage` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L81) |
| `MESSAGE_BODY` (static) | `String` | scalar-or-object | `MESSAGE_PREFIX + "Body" ⇒ Message-Body` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L83) |
| `MESSAGE_IS_ATTACHMENT` (static) | `String` | scalar-or-object | `Message.MESSAGE_PREFIX + "IsEmailAttachment"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L85) |
| `MESSAGE_ATTACHMENT_COUNT` (static) | `Property` | scalar-or-object | `Property.internalInteger(Message.MESSAGE_PREFIX + "AttachmentCount")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L87) |
| `CSAM_HASH_HITS` (static) | `String` | scalar-or-object | `"childPornHashHits" ⇒ childPornHashHits` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L89) |
| `P2P_REGISTRY_COUNT` (static) | `String` | scalar-or-object | `"p2pHistoryEntries" ⇒ p2pHistoryEntries` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L91) |
| `SHARED_HASHES` (static) | `String` | scalar-or-object | `"sharedHashes" ⇒ sharedHashes` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L93) |
| `SHARED_ITEMS` (static) | `String` | scalar-or-object | `"sharedItems" ⇒ sharedItems` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L95) |
| `LINKED_ITEMS` (static) | `String` | scalar-or-object | `"linkedItems" ⇒ linkedItems` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L97) |
| `GENERIC_META_PREFIX` (static) | `String` | scalar-or-object | `"meta:" ⇒ meta:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L99) |
| `COMMON_META_PREFIX` (static) | `String` | scalar-or-object | `"common:" ⇒ common:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L101) |
| `AUDIO_META_PREFIX` (static) | `String` | scalar-or-object | `"audio:" ⇒ audio:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L103) |
| `IMAGE_META_PREFIX` (static) | `String` | scalar-or-object | `"image:" ⇒ image:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L105) |
| `VIDEO_META_PREFIX` (static) | `String` | scalar-or-object | `"video:" ⇒ video:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L107) |
| `PDF_META_PREFIX` (static) | `String` | scalar-or-object | `"pdf:" ⇒ pdf:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L109) |
| `HTML_META_PREFIX` (static) | `String` | scalar-or-object | `"html:" ⇒ html:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L111) |
| `OFFICE_META_PREFIX` (static) | `String` | scalar-or-object | `"office:" ⇒ office:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L113) |
| `UFED_META_PREFIX` (static) | `String` | scalar-or-object | `"ufed:" ⇒ ufed:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L115) |
| `UFED_ID` (static) | `String` | scalar-or-object | `UFED_META_PREFIX + "id" ⇒ ufed:id` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L117) |
| `UFED_FILE_ID` (static) | `String` | scalar-or-object | `UFED_META_PREFIX + "file_id" ⇒ ufed:file_id` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L119) |
| `UFED_COORDINATE_ID` (static) | `String` | scalar-or-object | `UFED_META_PREFIX + "coordinate_id" ⇒ ufed:coordinate_id` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L121) |
| `UFED_JUMP_TARGETS` (static) | `String` | scalar-or-object | `UFED_META_PREFIX + "jumpTargets" ⇒ ufed:jumpTargets` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L123) |
| `UFED_SOURCE_MODELS` (static) | `String` | scalar-or-object | `UFED_META_PREFIX + "sourceModels" ⇒ ufed:sourceModels` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L125) |
| `P2P_META_PREFIX` (static) | `String` | scalar-or-object | `"p2p:" ⇒ p2p:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L127) |
| `ITEM_VIRTUAL_ID` (static) | `String` | scalar-or-object | `"itemVirtualIdentifier" ⇒ itemVirtualIdentifier` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L129) |
| `PARENT_VIRTUAL_ID` (static) | `String` | scalar-or-object | `"parentVirtualIdentifier" ⇒ parentVirtualIdentifier` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L131) |
| `LOCATIONS` (static) | `String` | scalar-or-object | `COMMON_META_PREFIX + "geo:locations" ⇒ common:geo:locations` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L133) |
| `URL` (static) | `String` | scalar-or-object | `"url" ⇒ url` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L135) |
| `LOCAL_PATH` (static) | `String` | scalar-or-object | `"localPath" ⇒ localPath` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L137) |
| `USER_PHONE` (static) | `String` | scalar-or-object | `"phoneNumber" ⇒ phoneNumber` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L139) |
| `USER_NAME` (static) | `String` | scalar-or-object | `"userName" ⇒ userName` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L141) |
| `USER_ACCOUNT` (static) | `String` | scalar-or-object | `"userAccount" ⇒ userAccount` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L143) |
| `CONTACT_OF_ACCOUNT` (static) | `String` | scalar-or-object | `"contactOfAccount" ⇒ contactOfAccount` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L145) |
| `USER_ACCOUNT_TYPE` (static) | `String` | scalar-or-object | `"accountType" ⇒ accountType` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L147) |
| `USER_EMAIL` (static) | `String` | scalar-or-object | `"emailAddress" ⇒ emailAddress` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L149) |
| `USER_ADDRESS` (static) | `String` | scalar-or-object | `"userAddress" ⇒ userAddress` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L151) |
| `USER_ORGANIZATION` (static) | `String` | scalar-or-object | `"userOrganization" ⇒ userOrganization` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L153) |
| `USER_NOTES` (static) | `String` | scalar-or-object | `"userNotes" ⇒ userNotes` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L155) |
| `USER_URLS` (static) | `String` | scalar-or-object | `"userUrls" ⇒ userUrls` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L157) |
| `USER_BIRTH` (static) | `Property` | scalar-or-object | `Property.internalDate("userBirthday") ⇒ userBirthday` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L159) |
| `THUMBNAIL_BASE64` (static) | `String` | scalar-or-object | `"thumbnailBase64" ⇒ thumbnailBase64` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L161) |
| `PARENT_VIEW_POSITION` (static) | `String` | scalar-or-object | `"parentViewPosition" ⇒ parentViewPosition` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L163) |
| `CARVEDBY_METADATA_NAME` (static) | `String` | scalar-or-object | `"CarvedBy" ⇒ CarvedBy` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L165) |
| `CARVEDOFFSET_METADATA_NAME` (static) | `Property` | scalar-or-object | `Property.internalInteger("CarvedOffset") ⇒ CarvedOffset` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L167) |
| `TRANSCRIPT_ATTR` (static) | `String` | scalar-or-object | `AUDIO_META_PREFIX + "transcription" ⇒ audio:transcription` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L169) |
| `CONFIDENCE_ATTR` (static) | `String` | scalar-or-object | `AUDIO_META_PREFIX + "transcriptConfidence" ⇒ audio:transcriptConfidence` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L171) |
| `TIME_EVENT_ORDS` (static) | `String` | scalar-or-object | `"timeEventOrds" ⇒ timeEventOrds` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L173) |
| `TIME_EVENT_GROUPS` (static) | `String` | scalar-or-object | `"timeEventGroups" ⇒ timeEventGroups` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L175) |
| `DECODED_DATA` (static) | `String` | scalar-or-object | `"isDecodedData" ⇒ isDecodedData` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L177) |
| `DOWNLOADED_DATA` (static) | `String` | scalar-or-object | `"downloadedData" ⇒ downloadedData` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L179) |
| `EXTRACTED_FILE` (static) | `String` | scalar-or-object | `"extractedFile" ⇒ extractedFile` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L181) |
| `MOD_TO_INTERNAL_TIME_DIFF` (static) | `String` | scalar-or-object | `"modToInternalTimeDiff" ⇒ modToInternalTimeDiff` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L183) |
| `FACE_COUNT` (static) | `String` | scalar-or-object | `"face_count" ⇒ face_count` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L185) |
| `FACE_LOCATIONS` (static) | `String` | scalar-or-object | `"face_locations" ⇒ face_locations` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L187) |
| `FACE_ENCODINGS` (static) | `String` | scalar-or-object | `"face_encodings" ⇒ face_encodings` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L189) |
| `FACE_AGE_LABELS` (static) | `String` | scalar-or-object | `"faceAge:labels" ⇒ faceAge:labels` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L191) |
| `HASHDB_PREFIX` (static) | `String` | scalar-or-object | `"hashDb:" ⇒ hashDb:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L193) |
| `STATUS_PROPERTY` (static) | `String` | scalar-or-object | `"status" ⇒ status` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L194) |
| `SET_PROPERTY` (static) | `String` | scalar-or-object | `"set" ⇒ set` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L195) |
| `HASHDB_STATUS` (static) | `String` | scalar-or-object | `HASHDB_PREFIX + STATUS_PROPERTY ⇒ hashDb:status` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L196) |
| `HASHDB_SET` (static) | `String` | scalar-or-object | `HASHDB_PREFIX + SET_PROPERTY ⇒ hashDb:set` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L197) |
| `ANIMATION_FRAMES_PROP` (static) | `String` | scalar-or-object | `IMAGE_META_PREFIX + "AnimationFrames" ⇒ image:AnimationFrames` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L203) |
| `COMMUNICATION_BASIC_PROPS` (static) | `List<String>` | collection | `Arrays.asList(MESSAGE_SUBJECT, MESSAGE_BODY, Message.MESSAGE_CC, Message.MESSAGE_BCC, Message.MESSAGE_RECIPIENT_ADDRESS, MESSAGE_IS_ATTACHMENT, MESSAGE_ATTACHMENT_COUNT.getName())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L205) |

## iped.properties.MediaTypes

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L9) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `METADATA_ENTRY` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-metadata-entry") ⇒ application/x-metadata-entry` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L11) |
| `CHAT_MESSAGE_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.parse("message/x-chat-message") ⇒ message/x-chat-message` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L12) |
| `UFED_EMAIL_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-ufed-email") ⇒ application/x-ufed-email` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L13) |
| `UFED_MESSAGE_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-ufed-instantmessage") ⇒ application/x-ufed-instantmessage` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L14) |
| `UFED_ATTACHMENT_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-ufed-attachment") ⇒ application/x-ufed-attachment` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L15) |
| `UFED_CALL_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-ufed-call") ⇒ application/x-ufed-call` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L16) |
| `UFED_SMS_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-ufed-sms") ⇒ application/x-ufed-sms` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L17) |
| `UFED_MMS_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-ufed-mms") ⇒ application/x-ufed-mms` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L18) |
| `UFED_CONTACT_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-ufed-contact") ⇒ application/x-ufed-contact` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L19) |
| `UFED_USER_ACCOUNT_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-ufed-useraccount") ⇒ application/x-ufed-useraccount` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L20) |
| `UFED_DEVICE_INFO` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-ufed-deviceinfo") ⇒ application/x-ufed-deviceinfo` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L21) |
| `UNALLOCATED` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-unallocated") ⇒ application/x-unallocated` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L22) |
| `OUTLOOK_MSG` (static) | `MediaType` | scalar-or-object | `MediaType.application("vnd.ms-outlook") ⇒ application/vnd.ms-outlook` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L23) |
| `DISK_IMAGE` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-disk-image") ⇒ application/x-disk-image` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L24) |
| `RAW_IMAGE` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-raw-image") ⇒ application/x-raw-image` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L25) |
| `EWF_IMAGE` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-ewf-image") ⇒ application/x-ewf-image` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L26) |
| `EWF2_IMAGE` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-ewf2-image") ⇒ application/x-ewf2-image` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L27) |
| `E01_IMAGE` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-e01-image") ⇒ application/x-e01-image` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L28) |
| `EX01_IMAGE` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-ex01-image") ⇒ application/x-ex01-image` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L29) |
| `ISO_IMAGE` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-iso9660-image") ⇒ application/x-iso9660-image` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L30) |
| `VMDK` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-vmdk") ⇒ application/x-vmdk` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L31) |
| `VMDK_DATA` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-vmdk-data") ⇒ application/x-vmdk-data` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L32) |
| `VMDK_DESCRIPTOR` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-vmdk-descriptor") ⇒ application/x-vmdk-descriptor` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L33) |
| `VHD` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-vhd") ⇒ application/x-vhd` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L34) |
| `VHDX` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-vhdx") ⇒ application/x-vhdx` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L35) |
| `VDI` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-vdi") ⇒ application/x-vdi` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L36) |
| `MS_PUBLISHER` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-mspublisher") ⇒ application/x-mspublisher` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L37) |
| `UFED_MIME_PREFIX` (static) | `String` | scalar-or-object | `"x-ufed-" ⇒ x-ufed-` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L39) |
| `mediaTypeRegistry` (static) | `MediaTypeRegistry` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L41) |

Getters sem parâmetros (incluem propriedades computadas): [getMediaTypeRegistry()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L43) → `MediaTypeRegistry`.

## iped.search.IIPEDSearcher

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/search/IIPEDSearcher.java#L14) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `MAX_SIZE_TO_SCORE` | `int` | scalar-or-object | `1000000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/search/IIPEDSearcher.java#L16) |

Getters sem parâmetros (incluem propriedades computadas): [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/search/IIPEDSearcher.java#L20) → `Query`.

## iped.search.IItemSearcher

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/search/IItemSearcher.java#L17) · herda `Closeable` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.search.IMultiSearchResult

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/search/IMultiSearchResult.java#L15) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getIPEDSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/search/IMultiSearchResult.java#L19) → `IIPEDSource`; [getIterator()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/search/IMultiSearchResult.java#L21) → `Iterable<IItemId>`; [getLength()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/search/IMultiSearchResult.java#L23) → `int`.

## iped.search.SearchResult

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/search/SearchResult.java#L3) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ids` | `int[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/search/SearchResult.java#L5) |
| `scores` | `float[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/search/SearchResult.java#L6) |

Getters sem parâmetros (incluem propriedades computadas): [getLength()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/search/SearchResult.java#L24) → `int`; [getIds()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/search/SearchResult.java#L28) → `int[]`.

