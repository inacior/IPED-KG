# iped-utils: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.utils.ByteArrayImageInputStream

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ByteArrayImageInputStream.java#L5) · herda `ImageInputStreamImpl` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `data` | `byte[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ByteArrayImageInputStream.java#L6) |

Getters sem parâmetros (incluem propriedades computadas): [isCached()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ByteArrayImageInputStream.java#L38) → `boolean`; [isCachedMemory()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ByteArrayImageInputStream.java#L43) → `boolean`.

## iped.utils.DateUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/DateUtil.java#L16) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `UTC` (static) | `TimeZone` | scalar-or-object | `TimeZone.getTimeZone("UTC")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/DateUtil.java#L18) |
| `MIDDAY` (static) | `TimeZone` | scalar-or-object | `TimeZone.getTimeZone("GMT-12:00")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/DateUtil.java#L20) |
| `datePattern` (static) | `Pattern` | scalar-or-object | `Pattern.compile("\\d{4}([-:]\\d{2}){2}[T ](\\d{2}:){2}\\d{2}")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/DateUtil.java#L22) |
| `INSTANCE` (static) | `DateUtil` | scalar-or-object | `new DateUtil()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/DateUtil.java#L24) |
| `iso8601InputFormats` | `List<DateFormat>` | collection | `loadDateFormats()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/DateUtil.java#L39) |
| `threadLocal` (static) | `ThreadLocal<DateFormat>` | scalar-or-object | `new ThreadLocal<DateFormat>(){ @Override protected DateFormat initialValue() { SimpleDateFormat df = new SimpleDateFormat("yyyy-MM-dd\'T\'HH:mm:ss\'Z\'"); df.setTimeZone(UTC); return df; } }` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/DateUtil.java#L103) |

## iped.utils.DateUtil$<anonymous@103>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/DateUtil.java#L103) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.utils.EmojiUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/EmojiUtil.java#L20) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `base64ImagesPerCode` (static) | `Map<String, String>` | map | `new HashMap<String, String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/EmojiUtil.java#L21) |
| `specialCharsReplacement` (static) | `Map<Integer, Character>` | map | `new HashMap<Integer, Character>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/EmojiUtil.java#L22) |

## iped.utils.EmptyInputStream

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/EmptyInputStream.java#L7) · herda `SeekableInputStream` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.utils.ExternalImageConverter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L27) · herda `—` · implementa `Closeable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ExternalImageConverter.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L28) |
| `prefix` (static) | `String` | scalar-or-object | `"extImgConv." ⇒ extImgConv.` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L30) |
| `enabledProp` (static) | `String` | scalar-or-object | `prefix + "enabled" ⇒ extImgConv.enabled` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L32) |
| `useGMProp` (static) | `String` | scalar-or-object | `prefix + "useGM" ⇒ extImgConv.useGM` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L33) |
| `winToolPathPrefixProp` (static) | `String` | scalar-or-object | `prefix + "winToolPathPrefix" ⇒ extImgConv.winToolPathPrefix` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L34) |
| `lowDensityProp` (static) | `String` | scalar-or-object | `prefix + "lowDensity" ⇒ extImgConv.lowDensity` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L35) |
| `highDensityProp` (static) | `String` | scalar-or-object | `prefix + "highDensity" ⇒ extImgConv.highDensity` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L36) |
| `magickAreaLimitProp` (static) | `String` | scalar-or-object | `prefix + "magickAreaLimit" ⇒ extImgConv.magickAreaLimit` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L37) |
| `minTimeoutProp` (static) | `String` | scalar-or-object | `prefix + "minTimeout" ⇒ extImgConv.minTimeout` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L38) |
| `timeoutPerMBProp` (static) | `String` | scalar-or-object | `prefix + "timeoutPerMB" ⇒ extImgConv.timeoutPerMB` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L39) |
| `tmpDirProp` (static) | `String` | scalar-or-object | `prefix + "tmpDir" ⇒ extImgConv.tmpDir` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L40) |
| `SAMPLE_GEOMETRY` (static) | `String` | scalar-or-object | `"SAMPLE_GEOMETRY" ⇒ SAMPLE_GEOMETRY` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L42) |
| `RESIZE_GEOMETRY` (static) | `String` | scalar-or-object | `"RESIZE_GEOMETRY" ⇒ RESIZE_GEOMETRY` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L43) |
| `THREAD` (static) | `String` | scalar-or-object | `"thread" ⇒ thread` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L44) |
| `NUM_THREADS` (static) | `String` | scalar-or-object | `"numThreads" ⇒ numThreads` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L45) |
| `IM_TEMP_PATH` (static) | `String` | scalar-or-object | `"MAGICK_TEMPORARY_PATH" ⇒ MAGICK_TEMPORARY_PATH` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L46) |
| `GM_TEMP_PATH` (static) | `String` | scalar-or-object | `"MAGICK_TMPDIR" ⇒ MAGICK_TMPDIR` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L47) |
| `MAGICK_AREA_LIMIT` (static) | `String` | scalar-or-object | `"MAGICK_AREA_LIMIT" ⇒ MAGICK_AREA_LIMIT` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L48) |
| `MAGICK_CONFIGURE_PATH` (static) | `String` | scalar-or-object | `"MAGICK_CONFIGURE_PATH" ⇒ MAGICK_CONFIGURE_PATH` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L49) |
| `DENSITY` (static) | `String` | scalar-or-object | `"DENSITY" ⇒ DENSITY` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L50) |
| `INPUT` (static) | `String` | scalar-or-object | `"INPUT" ⇒ INPUT` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L51) |
| `commandAdjusted` (static) | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L53) |
| `sampleFactor` (static) | `int` | scalar-or-object | `2` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L55) |
| `CMD` (static) | `String[]` | array | `{"magick", "convert", "-limit", THREAD, NUM_THREADS, "-density", DENSITY, "-sample", SAMPLE_GEOMETRY, "-resize", RESIZE_GEOMETRY, INPUT, "png:-"}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L57) |
| `winToolPathPrefix` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L60) |
| `toolPath` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L61) |
| `enabled` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L62) |
| `useGM` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L63) |
| `lowDensity` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L64) |
| `highDensity` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L65) |
| `magickAreaLimit` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L66) |
| `minTimeout` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L67) |
| `timeoutPerMB` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L68) |
| `tmpDir` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L69) |
| `numThreads` | `int` | scalar-or-object | `1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L71) |
| `executorService` | `ExecutorService` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L73) |
| `ownsExecutor` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L74) |

## iped.utils.ExternalImageConverter$IgnoreErrorStreamRunnable

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L364) · herda `—` · implementa `Runnable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `p` | `Process` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L365) |

## iped.utils.ExternalImageConverter$ResultCallable

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L387) · herda `—` · implementa `Callable<BufferedImage>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `p` | `Process` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L388) |

## iped.utils.ExternalImageConverter$SendInputStreamRunnable

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L407) · herda `—` · implementa `Runnable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `p` | `Process` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L408) |
| `in` | `InputStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ExternalImageConverter.java#L409) |

## iped.utils.FileContentSource

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/FileContentSource.java#L10) · herda `—` · implementa `IStreamSource`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `file` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/FileContentSource.java#L12) |

Getters sem parâmetros (incluem propriedades computadas): [getSeekableInputStream()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/FileContentSource.java#L18) → `SeekableInputStream`; [getSeekableByteChannel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/FileContentSource.java#L23) → `SeekableByteChannel`; [getTempFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/FileContentSource.java#L28) → `File`.

## iped.utils.FileInputStreamFactory

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/FileInputStreamFactory.java#L15) · herda `SeekableInputStreamFactory` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `IS_WINDOWS` (static) | `boolean` | scalar-or-object | `System.getProperty("os.name").toLowerCase().startsWith("windows")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/FileInputStreamFactory.java#L17) |

## iped.utils.HashValue

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/HashValue.java#L8) · herda `IHashValue` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/HashValue.java#L10) |
| `bytes` | `byte[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/HashValue.java#L12) |

Getters sem parâmetros (incluem propriedades computadas): [getBytes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/HashValue.java#L27) → `byte[]`.

## iped.utils.IOUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IOUtil.java#L49) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `tmpDir` (static) | `Path` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IOUtil.java#L51) |
| `DANGEROUS_EXTS` (static) | `Set<String>` | collection | `new HashSet<>(Arrays.asList("0XE", "73K", "89K", "8CK", "A6P", "A7R", "AC", "ACC", "ACR", "ACTC", "ACTION", "ACTM", "AHK", "AIR", "APK", "APP", "APPIMAGE", "APPLESCRIPT", "ARSCRIPT", "ASB", "AZW2", "BA_", "BAT", "BEAM", "BIN", "BTM", "CACTION", "CEL", "CELX", "CGI", "CMD", "COF", "COFFEE", "COM", "COMMAND", "CPL", "CSH", "CYW", "DEK", "DLD", "DMC", "DS", "DXL", "E_E", "EAR", "EBM", "EBS", "EBS2", "ECF", "EHAM", "ELF", "EPK", "ES", "ESH", "EX_", "EX4", "EX5", "EXE", "EXE1", "EXOPC", "EZS", "EZT", "FAS", "FKY", "FPI", "FRS", "FXP", "GADGET", "GPE", "GPU", "GS", "HAM", "HMS", "HPF", "HTA", "ICD", … [completo em campos.json]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IOUtil.java#L53) |
| `externalOpenConfig` (static) | `ExternalOpenEnum` | scalar-or-object | `ExternalOpenEnum.ASK_IF_EXE` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IOUtil.java#L73) |

## iped.utils.IOUtil$<anonymous@446>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IOUtil.java#L446) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.utils.IOUtil$ContainerVolatile

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IOUtil.java#L424) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `progress` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IOUtil.java#L425) |

## iped.utils.IOUtil$ExternalOpenEnum

`ENUM` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IOUtil.java#L69) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `NEVER` (enum) (static) | `ExternalOpenEnum` | scalar-or-object | `new ExternalOpenEnum()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IOUtil.java#L70) |
| `ASK_ALWAYS` (enum) (static) | `ExternalOpenEnum` | scalar-or-object | `new ExternalOpenEnum()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IOUtil.java#L70) |
| `ASK_IF_EXE` (enum) (static) | `ExternalOpenEnum` | scalar-or-object | `new ExternalOpenEnum()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IOUtil.java#L70) |
| `ALWAYS` (enum) (static) | `ExternalOpenEnum` | scalar-or-object | `new ExternalOpenEnum()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IOUtil.java#L70) |

## iped.utils.IconUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IconUtil.java#L15) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `memoIcon` (static) | `Map<String, Icon>` | map | `new HashMap<String, Icon>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IconUtil.java#L16) |
| `toolbarIconSize` (static) | `int` | scalar-or-object | `18` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/IconUtil.java#L17) |

## iped.utils.ImageUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ImageUtil.java#L51) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `orientations` (static) | `int[]` | array | `new int[]{1, 6, 3, 8}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ImageUtil.java#L52) |
| `JBIG2` (static) | `String` | scalar-or-object | `"image/x-jbig2" ⇒ image/x-jbig2` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ImageUtil.java#L54) |
| `ICO` (static) | `String` | scalar-or-object | `"image/vnd.microsoft.icon" ⇒ image/vnd.microsoft.icon` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ImageUtil.java#L55) |
| `pluginsPriorityUpdated` (static) | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ImageUtil.java#L57) |

## iped.utils.ImageUtil$BooleanWrapper

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ImageUtil.java#L148) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `value` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ImageUtil.java#L149) |

## iped.utils.LimitedInputStream

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LimitedInputStream.java#L25) · herda `FilterInputStream` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `limit` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LimitedInputStream.java#L27) |
| `total` | `long` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LimitedInputStream.java#L27) |
| `totalMarked` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LimitedInputStream.java#L28) |

## iped.utils.LimitedSeekableInputStream

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LimitedSeekableInputStream.java#L25) · herda `SeekableInputStream` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `sis` | `SeekableInputStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LimitedSeekableInputStream.java#L27) |
| `start` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LimitedSeekableInputStream.java#L28) |
| `limit` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LimitedSeekableInputStream.java#L28) |
| `total` | `long` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LimitedSeekableInputStream.java#L28) |
| `totalMarked` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LimitedSeekableInputStream.java#L29) |

## iped.utils.LocalizedFormat

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LocalizedFormat.java#L9) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `NaN` (static) | `String` | scalar-or-object | `"NaN" ⇒ NaN` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LocalizedFormat.java#L12) |
| `threadLocalNF` (static) | `ThreadLocal<NumberFormat>` | scalar-or-object | `new ThreadLocal<NumberFormat>(){ @Override protected NumberFormat initialValue() { return getNumberInstance(); } }` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LocalizedFormat.java#L14) |

Getters sem parâmetros (incluem propriedades computadas): [getNumberInstance()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LocalizedFormat.java#L35) → `NumberFormat`.

## iped.utils.LocalizedFormat$<anonymous@14>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LocalizedFormat.java#L14) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.utils.LockManager

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LockManager.java#L8) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `lockCache` | `LoadingCache<T, ReentrantLock>` | scalar-or-object | `Caffeine.newBuilder().weakValues().build((key)->new ReentrantLock())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/LockManager.java#L12) |

## iped.utils.Messages

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/Messages.java#L8) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `BUNDLE_NAME` (static) | `String` | scalar-or-object | `"iped-utils-messages" ⇒ iped-utils-messages` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/Messages.java#L10) |
| `RESOURCE_BUNDLE` (static) | `ResourceBundle` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/Messages.java#L12) |

## iped.utils.PreviewStreamSource

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/PreviewStreamSource.java#L14) · herda `—` · implementa `IStreamSource`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `item` | `IItemReader` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/PreviewStreamSource.java#L16) |
| `tempFile` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/PreviewStreamSource.java#L17) |

Getters sem parâmetros (incluem propriedades computadas): [getSeekableInputStream()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/PreviewStreamSource.java#L23) → `SeekableInputStream`; [getSeekableByteChannel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/PreviewStreamSource.java#L32) → `SeekableByteChannel`; [getTempFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/PreviewStreamSource.java#L37) → `File`.

## iped.utils.ProcessUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ProcessUtil.java#L25) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.utils.QualityIcon

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/QualityIcon.java#L16) · herda `—` · implementa `Icon`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `icon` | `Icon` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/QualityIcon.java#L17) |
| `img` | `BufferedImage` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/QualityIcon.java#L18) |
| `enabled` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/QualityIcon.java#L19) |
| `w` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/QualityIcon.java#L20) |
| `h` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/QualityIcon.java#L20) |
| `renderingHints` (static) | `RenderingHints` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/QualityIcon.java#L22) |
| `colorDisabled` (static) | `Color` | scalar-or-object | `new Color(255, 255, 255, 180)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/QualityIcon.java#L23) |

Getters sem parâmetros (incluem propriedades computadas): [getIconWidth()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/QualityIcon.java#L86) → `int`; [getIconHeight()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/QualityIcon.java#L90) → `int`.

## iped.utils.RandomFilterInputStream

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/RandomFilterInputStream.java#L28) · herda `FilterInputStream` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `compressor` (static) | `LZ4Compressor` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/RandomFilterInputStream.java#L30) |
| `BUF_SIZE` (static) | `int` | scalar-or-object | `64 * 1024` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/RandomFilterInputStream.java#L31) |
| `OVERLAP` (static) | `int` | scalar-or-object | `1024` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/RandomFilterInputStream.java#L32) |
| `maxCompressedLen` (static) | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/RandomFilterInputStream.java#L33) |
| `compressed` | `byte[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/RandomFilterInputStream.java#L35) |
| `buf` | `byte[]` | array | `new byte[BUF_SIZE]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/RandomFilterInputStream.java#L36) |
| `pos` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/RandomFilterInputStream.java#L37) |
| `count` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/RandomFilterInputStream.java#L37) |
| `compressRatioSum` | `double` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/RandomFilterInputStream.java#L39) |
| `numCompressions` | `long` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/RandomFilterInputStream.java#L40) |

Getters sem parâmetros (incluem propriedades computadas): [getCompressRatio()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/RandomFilterInputStream.java#L53) → `Double`.

## iped.utils.ReadOnlyRAFSeekableByteChannel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ReadOnlyRAFSeekableByteChannel.java#L17) · herda `—` · implementa `SeekableByteChannel`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `raf` | `RandomAccessFile` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ReadOnlyRAFSeekableByteChannel.java#L19) |

Getters sem parâmetros (incluem propriedades computadas): [isOpen()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/ReadOnlyRAFSeekableByteChannel.java#L29) → `boolean`.

## iped.utils.SeekableByteChannelImpl

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SeekableByteChannelImpl.java#L9) · herda `—` · implementa `SeekableByteChannel`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `sis` | `SeekableInputStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SeekableByteChannelImpl.java#L11) |
| `closed` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SeekableByteChannelImpl.java#L12) |

Getters sem parâmetros (incluem propriedades computadas): [isOpen()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SeekableByteChannelImpl.java#L18) → `boolean`.

## iped.utils.SeekableFileInputStream

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SeekableFileInputStream.java#L13) · herda `SeekableInputStream` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `file` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SeekableFileInputStream.java#L15) |
| `sbc` | `SeekableByteChannel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SeekableFileInputStream.java#L16) |
| `closed` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SeekableFileInputStream.java#L17) |

Getters sem parâmetros (incluem propriedades computadas): [getFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SeekableFileInputStream.java#L33) → `File`.

## iped.utils.SeekableInputStreamFactory

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SeekableInputStreamFactory.java#L9) · herda `—` · implementa `ISeekableInputStreamFactory`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `dataSource` | `URI` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SeekableInputStreamFactory.java#L11) |

Getters sem parâmetros (incluem propriedades computadas): [getDataSourceURI()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SeekableInputStreamFactory.java#L23) → `URI`.

## iped.utils.SelectImagePathWithDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SelectImagePathWithDialog.java#L10) · herda `—` · implementa `Runnable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `origImage` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SelectImagePathWithDialog.java#L12) |
| `newImage` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SelectImagePathWithDialog.java#L13) |
| `selectFolder` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SelectImagePathWithDialog.java#L14) |

## iped.utils.SelectImagePathWithDialog$ImageFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SelectImagePathWithDialog.java#L55) · herda `FileFilter` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ext` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SelectImagePathWithDialog.java#L57) |

Getters sem parâmetros (incluem propriedades computadas): [getDescription()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SelectImagePathWithDialog.java#L73) → `String`.

## iped.utils.SimpleHTMLEncoder

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SimpleHTMLEncoder.java#L22) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.utils.SimpleInputStreamFactory

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SimpleInputStreamFactory.java#L6) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getInputStream()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SimpleInputStreamFactory.java#L8) → `InputStream`.

## iped.utils.SpinnerDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SpinnerDialog.java#L18) · herda `JDialog` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SpinnerDialog.java#L23) |
| `spinner` | `JSpinner` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SpinnerDialog.java#L24) |
| `button` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SpinnerDialog.java#L25) |

Getters sem parâmetros (incluem propriedades computadas): [getSelectedValue()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SpinnerDialog.java#L73) → `int`.

## iped.utils.SpinnerDialog$<anonymous@51>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/SpinnerDialog.java#L51) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.utils.StringUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/StringUtil.java#L5) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getIgnoreCaseComparator()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/StringUtil.java#L7) → `Comparator<String>`.

## iped.utils.StringUtil$<anonymous@8>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/StringUtil.java#L8) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.utils.TimeConverter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/TimeConverter.java#L5) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.utils.UTF8Properties

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/UTF8Properties.java#L21) · herda `Properties` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-8198271272010610933L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/UTF8Properties.java#L23) |

## iped.utils.UiUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/UiUtil.java#L7) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getUIEmptyHtml()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/UiUtil.java#L31) → `String`; [getUIHtmlStyle()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/UiUtil.java#L42) → `String`.

## iped.utils.XMLUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-utils/src/main/java/iped/utils/XMLUtil.java#L6) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

