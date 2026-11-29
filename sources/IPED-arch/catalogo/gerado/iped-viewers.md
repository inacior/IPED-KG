# iped-viewers: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.viewers.ATextViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L32) · herda `AbstractViewer` · implementa `KeyListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `font` (static) | `Font` | scalar-or-object | `new Font(Font.MONOSPACED, Font.PLAIN, 11)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L34) |
| `MAX_LINES` (static) | `int` | scalar-or-object | `100000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L39) |
| `MAX_LINE_SIZE` (static) | `int` | scalar-or-object | `100` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L44) |
| `HIGHLIGHT_START_TAG` (static) | `String` | scalar-or-object | `"<font color=\"black\" bgcolor=\"yellow\">" ⇒ <font color="black" bgcolor="yellow">` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L46) |
| `HIGHLIGHT_END_TAG` (static) | `String` | scalar-or-object | `"</font>" ⇒ </font>` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L48) |
| `TEXT_ENCODING` (static) | `String` | scalar-or-object | `"UTF-32BE" ⇒ UTF-32BE` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L50) |
| `CHAR_BYTE_COUNT` (static) | `int` | scalar-or-object | `4` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L52) |
| `textTable` | `JTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L54) |
| `textViewerModel` | `TextViewerModel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L55) |
| `viewerScroll` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L56) |
| `textParser` | `ITextParser` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L57) |
| `tmp` | `TemporaryResources` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L58) |
| `hitsTable` | `HitsTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L59) |
| `hitsModel` | `AbstractTableModel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L60) |
| `keyBefore` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L249) |

Getters sem parâmetros (incluem propriedades computadas): [getHitsModel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L102) → `AbstractTableModel`; [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L106) → `String`.

## iped.viewers.ATextViewer$<anonymous@65>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L65) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-5129153322350459095L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L66) |

## iped.viewers.ATextViewer$TextViewerModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L151) · herda `AbstractTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L153) |

Getters sem parâmetros (incluem propriedades computadas): [getColumnCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L155) → `int`; [getRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ATextViewer.java#L160) → `int`.

## iped.viewers.AudioViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/AudioViewer.java#L33) · herda `AbstractViewer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `transcriptionAttr` (static) | `String` | scalar-or-object | `ExtraProperties.TRANSCRIPT_ATTR ⇒ audio:transcription` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/AudioViewer.java#L34) |
| `transcriptionConfidenceAttr` (static) | `String` | scalar-or-object | `ExtraProperties.CONFIDENCE_ATTR ⇒ audio:transcriptConfidence` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/AudioViewer.java#L35) |
| `audioDurationAttr` (static) | `String` | scalar-or-object | `ExtraProperties.AUDIO_META_PREFIX + "xmpDM:duration" ⇒ audio:xmpDM:duration` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/AudioViewer.java#L36) |
| `jfxPanel` | `JFXPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/AudioViewer.java#L38) |
| `htmlViewer` | `HtmlLinkViewer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/AudioViewer.java#L39) |
| `playImgBase64` | `String` | scalar-or-object | `"" ⇒` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/AudioViewer.java#L40) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/AudioViewer.java#L65) → `String`.

## iped.viewers.AudioViewer$<anonymous@47>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/AudioViewer.java#L47) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.AudioViewer$<anonymous@95>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/AudioViewer.java#L95) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.ByteArraySeekData

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3011) · herda `ByteArrayEditableData` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `len` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3013) |
| `memoBytes` | `Map<Long, int[]>` | map | `new HashMap<Long, int[]>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3014) |
| `readBuf` | `byte[]` | array | `new byte[1 << 12]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3015) |
| `fifo` | `LinkedList<Long>` | collection | `new LinkedList<Long>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3016) |
| `MAX_MEMO` (static) | `int` | scalar-or-object | `2000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3017) |
| `file` | `SeekableInputStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3019) |

Getters sem parâmetros (incluem propriedades computadas): [isEmpty()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3038) → `boolean`; [getDataSize()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3043) → `long`.

## iped.viewers.CADViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/CADViewer.java#L28) · herda `AbstractViewer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(CADViewer.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/CADViewer.java#L30) |
| `CAFFVIEWER_PATH` (static) | `String` | scalar-or-object | `"tools/caffviewer/caffviewer.jar" ⇒ tools/caffviewer/caffviewer.jar` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/CADViewer.java#L32) |
| `openExternalViewerButton` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/CADViewer.java#L34) |
| `basePath` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/CADViewer.java#L36) |
| `temp` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/CADViewer.java#L38) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/CADViewer.java#L57) → `String`.

## iped.viewers.CADViewer$<anonymous@78>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/CADViewer.java#L78) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.CursorComponent

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3473) · herda `JComponent` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3478) |
| `codeArea` | `CodeArea` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3479) |
| `charMappingCharset` | `Charset` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3480) |
| `charMapping` | `char[]` | array | `new char[256]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3481) |
| `unprintableCharactersMapping` | `Map<Character, Character>` | map | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3482) |
| `blinkRate` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3484) |
| `blinkTimer` | `javax.swing.Timer` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3485) |
| `cursorVisible` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3486) |

Getters sem parâmetros (incluem propriedades computadas): [getBlinkRate()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3513) → `int`.

## iped.viewers.CursorComponent$Blink

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3504) · herda `—` · implementa `ActionListener`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.EmailViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L73) · herda `HtmlLinkViewer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `collator` (static) | `Collator` | scalar-or-object | `getCollator()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L75) |
| `mch` | `MailContentHandler` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L77) |
| `parser` | `MimeStreamParser` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L78) |
| `lastItem` | `IItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L80) |

Getters sem parâmetros (incluem propriedades computadas): [getCollator()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L82) → `Collator`; [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L100) → `String`.

## iped.viewers.EmailViewer$AttachInfo

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L173) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `name` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L174) |
| `mime` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L174) |
| `tmpFile` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L175) |
| `item` | `IItemReader` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L176) |

## iped.viewers.EmailViewer$AttachmentOpen

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L149) · herda `FileHandler` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.EmailViewer$Body

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L185) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `file` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L186) |
| `charset` | `String` | scalar-or-object | `"windows-1252" ⇒ windows-1252` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L187) |
| `multipartDesc` | `BodyDescriptor` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L188) |
| `isHtml` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L189) |

## iped.viewers.EmailViewer$MailContentHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L199) · herda `—` · implementa `ContentHandler`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `strictParsing` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L201) |
| `metadata` | `Metadata` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L203) |
| `inPart` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L204) |
| `previewFile` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L206) |
| `bodyList` | `LinkedList<Body>` | collection | `new LinkedList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L207) |
| `multiParts` | `LinkedList<BodyDescriptor>` | collection | `new LinkedList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L208) |
| `tmpFilesList` | `ArrayList<File>` | collection | `new ArrayList<File>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L209) |
| `attachName` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L211) |
| `contentID` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L211) |
| `isAttach` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L212) |
| `attachments` | `Map<String, AttachInfo>` | map | `new LinkedHashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L213) |
| `dateFormat` | `DateFormat` | scalar-or-object | `new SimpleDateFormat(Messages.getString("EmailViewer.DateFormat"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L215) |
| `isOutlookMacMail` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L217) |

Getters sem parâmetros (incluem propriedades computadas): [getCharset()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L259) → `String`; [isAlternative()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L464) → `boolean`; [isMixedInAlternative()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L468) → `boolean`.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `field` | `metadata.add` | `Message.MESSAGE_FROM` | `from` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L570) |
| `field` | `metadata.add` | `TikaCoreProperties.CREATOR` | `from` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L571) |
| `field` | `metadata.add` | `Message.MESSAGE_FROM` | `from` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L582) |
| `field` | `metadata.add` | `TikaCoreProperties.CREATOR` | `from` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L583) |
| `field` | `metadata.add` | `Message-Subject` | `subject` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L587) |
| `field` | `metadata.set` | `TikaCoreProperties.CREATED` | `dateField.getDate()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L601) |
| `processAddressList` | `metadata.add` | `metadataField` | `decodeIfUtf8(getDisplayString(addressList.get(i)))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L715) |
| `processAddressList` | `metadata.add` | `metadataField` | `decodeIfUtf8(eachTo.trim())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L720) |

## iped.viewers.FilterComboBox

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3136) · herda `JComboBox<String>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3141) |
| `entries` | `List<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3142) |

Getters sem parâmetros (incluem propriedades computadas): [getEntries()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3144) → `List<String>`.

## iped.viewers.FilterComboBox$<anonymous@3156>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3156) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.FilterComboBox$<anonymous@3156>$<anonymous@3160>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3160) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HVPComboField

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2663) · herda `JComboBox<String>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2667) |
| `base` | `int` | scalar-or-object | `10` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2668) |
| `textAllowed` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2669) |
| `textfield` | `JTextField` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2670) |

Getters sem parâmetros (incluem propriedades computadas): [getBase()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2713) → `int`; [getText()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2733) → `String`; [isValidNumber()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2745) → `boolean`; [isValidHexString()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2760) → `boolean`.

## iped.viewers.HVPComboField$<anonymous@2678>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2678) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HVPSettings

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3204) · herda `—` · implementa `Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3209) |
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(HVPSettings.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3211) |
| `mode` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3213) |
| `codeType` | `int` | scalar-or-object | `3` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3214) |
| `positionCodeType` | `int` | scalar-or-object | `2` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3215) |
| `backGround` | `int` | scalar-or-object | `2` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3216) |
| `font` | `String` | scalar-or-object | `Font.MONOSPACED` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3217) |
| `formatoNumero` | `int` | scalar-or-object | `3` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3218) |
| `cursor` | `int` | scalar-or-object | `6` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3219) |
| `hexCharactersCase` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3221) |
| `showHeader` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3222) |
| `showLineNumbers` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3223) |
| `wrapLineMode` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3224) |
| `showUnprintableCharacters` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3225) |
| `showLineNumberBackground` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3226) |
| `showSelectionBar` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3227) |
| `showPositionBar` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3228) |
| `fontSize` | `int` | scalar-or-object | `13` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3230) |
| `cursorBlink` | `int` | scalar-or-object | `450` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3231) |
| `lineSize` | `int` | scalar-or-object | `16` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3232) |
| `ColorFontMain` | `Color` | scalar-or-object | `Color.BLACK` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3234) |
| `ColorFontAlt` | `Color` | scalar-or-object | `Color.BLACK` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3235) |
| `ColorBackgroundMain` | `Color` | scalar-or-object | `new Color(246, 248, 253)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3236) |
| `ColorBackgroundAlt` | `Color` | scalar-or-object | `new Color(230, 232, 237)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3237) |
| `ColorSelectionMainText` | `Color` | scalar-or-object | `Color.WHITE` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3238) |
| `ColorSelectionMainBackground` | `Color` | scalar-or-object | `Color.BLUE` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3239) |
| `ColorSelectionMirrorText` | `Color` | scalar-or-object | `Color.WHITE` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3240) |
| `ColorSelectionMirrorBackground` | `Color` | scalar-or-object | `new Color(149, 149, 149)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3241) |
| `ColorFoundMatchText` | `Color` | scalar-or-object | `Color.BLACK` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3242) |
| `ColorFoundMatchBackground` | `Color` | scalar-or-object | `Color.YELLOW` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3243) |
| `ColorCurrentMatchText` | `Color` | scalar-or-object | `Color.BLACK` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3244) |
| `ColorCurrentMatchBackground` | `Color` | scalar-or-object | `Color.GREEN` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3245) |
| `ColorCursor` | `Color` | scalar-or-object | `Color.BLACK` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3246) |
| `ColorHeaderText` | `Color` | scalar-or-object | `new Color(28, 31, 37)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3248) |
| `ColorHeaderBackground` | `Color` | scalar-or-object | `new Color(188, 191, 197)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3249) |

## iped.viewers.HVPTextField

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2849) · herda `JTextField` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2853) |
| `base` | `int` | scalar-or-object | `10` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2854) |
| `textAllowed` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2855) |

Getters sem parâmetros (incluem propriedades computadas): [getBase()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2887) → `int`; [isValidNumber()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2907) → `boolean`; [isValidHexString()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2922) → `boolean`.

## iped.viewers.HexViewerPlus

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L124) · herda `AbstractViewer` · implementa `KeyListener, MouseListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `defaultSettingsPath` (static) | `String` | scalar-or-object | `System.getProperty("user.home") + File.separator + ".iped" + File.separator + "iped.hvp"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L126) |
| `codeArea` | `CodeArea` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L128) |
| `charsetComboBox` | `FilterComboBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L129) |
| `bottomPanel1` | `JPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L131) |
| `bottomPanel2` | `JPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L131) |
| `bottomPanelLeft` | `JPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L131) |
| `bottomPanelRight` | `JPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L131) |
| `posicao` | `JTextField` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L132) |
| `selecao_inicial` | `JTextField` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L133) |
| `selecao_final` | `JTextField` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L134) |
| `formatoNumero` | `String` | scalar-or-object | `"%x" ⇒ %x` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L135) |
| `ultimaBase` | `int` | scalar-or-object | `16` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L136) |
| `appName` | `String` | scalar-or-object | `Messages.getString("HexViewerPlus.appName")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L138) |
| `extensao` | `String` | scalar-or-object | `".hvp" ⇒ .hvp` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L139) |
| `extensoes` | `String[]` | array | `{extensao}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L140) |
| `descricaoExtensoes` | `String` | scalar-or-object | `Messages.getString("HexViewerPlus.HvpFileSettings") + " (*" + extensao + ")"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L141) |
| `data` | `ByteArraySeekData` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L143) |
| `hits` | `Hits` | scalar-or-object | `new Hits()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L144) |
| `painter` | `HighlightCodeAreaPainter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L145) |
| `hexSearcher` | `HexSearcher` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L147) |
| `jPopupMenu` | `JPopupMenu` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L149) |
| `menuItemPesquisar` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L150) |
| `menuItemGo` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L150) |
| `menuItemSelecionar` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L150) |
| `menuItemOpcoes` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L150) |
| `menuItemCopyCode` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L150) |
| `menuItemCopyText` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L150) |
| `menuItemGoResult` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L150) |
| `menuItemGoNextHit` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L150) |
| `menuItemGoPreviousHit` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L150) |
| `menuItemSelecionarTudo` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L150) |
| `dialogPesquisar` | `JDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L151) |
| `dialogSelecionar` | `JDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L151) |
| `dialogOpcoes` | `JDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L151) |
| `dialogIrParaResultado` | `JDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L151) |
| `dialogIrParaEndereco` | `JDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L151) |
| `lblTotal` | `JLabel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L152) |
| `modeComboBox` | `JComboBox<String>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L154) |
| `codeTypeComboBox` | `JComboBox<String>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L155) |
| `positionCodeTypeComboBox` | `JComboBox<String>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L156) |
| `backGroundComboBox` | `JComboBox<String>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L157) |
| `fontComboBox` | `JComboBox<String>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L158) |
| `formatoNumeroComboBox` | `JComboBox<String>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L159) |
| `cursorComboBox` | `JComboBox<String>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L160) |
| `hexCharactersCaseCheckBox` | `JCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L162) |
| `showHeaderCheckBox` | `JCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L163) |
| `showLineNumbersCheckBox` | `JCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L164) |
| `wrapLineModeCheckBox` | `JCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L165) |
| `showUnprintableCharactersCheckBox` | `JCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L166) |
| `showPositionBarCheckBox` | `JCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L167) |
| `showSelectionBarCheckBox` | `JCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L168) |
| `showLineNumberBackgroundCheckBox` | `JCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L169) |
| `btnColorFontMain` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L171) |
| `btnColorFontAlt` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L172) |
| `btnColorBackgroundMain` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L173) |
| `btnColorBackgroundAlt` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L174) |
| `btnColorSelectionMainText` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L175) |
| `btnColorSelectionMainBackground` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L176) |
| `btnColorSelectionMirrorText` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L177) |
| `btnColorSelectionMirrorBackground` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L178) |
| `btnColorFoundMatchText` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L179) |
| `btnColorFoundMatchBackground` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L180) |
| `btnColorCurrentMatchText` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L181) |
| `btnColorCurrentMatchBackground` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L182) |
| `btnColorCursor` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L183) |
| `btnColorHeaderText` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L184) |
| `btnColorHeaderBackground` | `RoundButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L185) |
| `fontSizeSpinner` | `JSpinner` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L187) |
| `cursorBlinkSpinner` | `JSpinner` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L188) |
| `lineSizeSpinner` | `JSpinner` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L189) |
| `jtfTextoHex` | `HVPComboField` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L191) |
| `fcbCharset` | `FilterComboBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L193) |
| `defaultSettings` | `HVPSettings` | scalar-or-object | `new HVPSettings()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L195) |
| `menuListener` | `ActionListener` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L197) |
| `contentAux` | `IStreamSource` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L199) |
| `resultSearch` | `JLabel` | scalar-or-object | `new JLabel("")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L201) |
| `fontSize` | `int` | scalar-or-object | `defaultSettings.fontSize` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L203) |
| `font` | `String` | scalar-or-object | `defaultSettings.font` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L204) |
| `cursorExample` | `CursorComponent` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L206) |
| `max_hits` | `int` | scalar-or-object | `1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L208) |
| `max_terms` | `int` | scalar-or-object | `10000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L209) |
| `keyBefore` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L554) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L466) → `String`; [getHitsSupported()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L486) → `int`.

## iped.viewers.HexViewerPlus$<anonymous@1000>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1000) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1006>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1006) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1012>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1012) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1018>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1018) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1027>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1027) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1033>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1033) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1039>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1039) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1046>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1046) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1053>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1053) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1066>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1066) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1079>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1079) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1089>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1089) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1102>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1102) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1115>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1115) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1125>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1125) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1135>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1135) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1148>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1148) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1161>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1161) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1174>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1174) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1187>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1187) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1199>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1199) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1211>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1211) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1223>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1223) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1235>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1235) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1242>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1242) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1251>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1251) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1282>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1282) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1313>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1313) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1667>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1667) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1671) |

## iped.viewers.HexViewerPlus$<anonymous@1873>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1873) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1896>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1896) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1919>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1919) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1945>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1945) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1951>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1951) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1990>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1990) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@1997>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L1997) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2082>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2082) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2086) |

## iped.viewers.HexViewerPlus$<anonymous@2127>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2127) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2134>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2134) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2182>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2182) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2186) |

## iped.viewers.HexViewerPlus$<anonymous@2217>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2217) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2232>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2232) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2247>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2247) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2303>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2303) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2312>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2312) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2319>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2319) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2370>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2370) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2374) |

## iped.viewers.HexViewerPlus$<anonymous@237>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L237) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2437>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2437) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2446>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2446) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2455>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2455) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@247>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L247) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2510>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2510) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2517>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2517) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@257>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L257) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@2602>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2602) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2606) |

## iped.viewers.HexViewerPlus$<anonymous@275>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L275) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@297>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L297) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@371>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L371) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@418>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L418) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-2163271443358544934L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L419) |

## iped.viewers.HexViewerPlus$<anonymous@645>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L645) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@746>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L746) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@876>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L876) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@884>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L884) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@892>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L892) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@900>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L900) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@908>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L908) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@917>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L917) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@924>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L924) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@931>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L931) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@939>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L939) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$<anonymous@948>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L948) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$CustomTextField

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L449) · herda `JTextField` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `8242772209066411493L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L450) |

## iped.viewers.HexViewerPlus$HexSearcher

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L211) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HexViewerPlus$Hits

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2615) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `currentHit` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2617) |
| `totalHits` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2618) |

## iped.viewers.HtmlLinkViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L44) · herda `HtmlViewer` · implementa `SelectionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(HtmlLinkViewer.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L46) |
| `PREVIEW_WITH_LINKS_MIME` (static) | `String` | scalar-or-object | `"application/x-preview-with-links" ⇒ application/x-preview-with-links` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L48) |
| `PREVIEW_WITH_LINKS_HEADER` (static) | `String` | scalar-or-object | `"<!--Preview With Links-->" ⇒ <!--Preview With Links-->` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L50) |
| `UFED_HTML_REPORT_MIME` (static) | `String` | scalar-or-object | `"application/x-ufed-html-report" ⇒ application/x-ufed-html-report` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L52) |
| `attachSearcher` | `AttachmentSearcher` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L54) |
| `mediaHashesInView` | `HashSet<String>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L56) |
| `cheking` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L58) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L123) → `String`; [getMaxHtmlSize()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L128) → `int`.

## iped.viewers.HtmlLinkViewer$<anonymous@186>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L186) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HtmlLinkViewer$<anonymous@65>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L65) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HtmlLinkViewer$<anonymous@65>$<anonymous@68>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L68) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HtmlLinkViewer$<anonymous@65>$<anonymous@83>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L83) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HtmlLinkViewer$<anonymous@65>$<anonymous@93>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L93) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HtmlLinkViewer$AttachmentHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L141) · herda `FileHandler` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HtmlLinkViewer$AttachmentHandler$<anonymous@157>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlLinkViewer.java#L157) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HtmlViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L40) · herda `AbstractViewer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(HtmlViewer.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L42) |
| `jfxPanel` | `JFXPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L44) |
| `MAX_SIZE` (static) | `int` | scalar-or-object | `10000000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L45) |
| `hitStyle` (static) | `String` | scalar-or-object | `"color:#2F3603; background-color:#FDFE2D" ⇒ color:#2F3603; background-color:#FDFE2D` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L47) |
| `selStyle` (static) | `String` | scalar-or-object | `"color:#2F0201; background-color:#F79131" ⇒ color:#2F0201; background-color:#F79131` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L48) |
| `LARGE_FILE_MSG` (static) | `String` | scalar-or-object | `"<html><body>" + Messages.getString("HtmlViewer.TooBigToOpen") + "<br><br><a href=\"\" onclick=\"app.openExternal()\">" + Messages.getString("HtmlViewer.OpenExternally") + "</a></body></html>"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L50) |
| `idToScroll` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L56) |
| `nameToScroll` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L57) |
| `htmlViewer` | `WebView` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L59) |
| `webEngine` | `WebEngine` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L60) |
| `enableJavascript` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L61) |
| `fileHandler` | `FileHandler` | scalar-or-object | `new FileHandler()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L62) |
| `tmpFile` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L64) |
| `fileName` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L65) |
| `highlightTerms` | `Set<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L66) |
| `scrollToPositionDone` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L67) |
| `doc` | `Document` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L69) |
| `queryTerms` | `String[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L70) |
| `isNavigableTree` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L71) |
| `currTerm` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L72) |
| `currExec` | `Object` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L73) |
| `isRunning` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L74) |
| `lock` | `Object` | scalar-or-object | `new Object()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L75) |
| `hits` | `ArrayList<Object>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L407) |

Getters sem parâmetros (incluem propriedades computadas): [getMaxHtmlSize()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L86) → `int`; [isSearchSupported()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L177) → `boolean`; [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L525) → `String`.

## iped.viewers.HtmlViewer$<anonymous@105>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L105) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HtmlViewer$<anonymous@130>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L130) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HtmlViewer$<anonymous@216>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L216) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HtmlViewer$<anonymous@216>$<anonymous@220>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L220) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HtmlViewer$<anonymous@286>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L286) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HtmlViewer$<anonymous@541>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L541) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HtmlViewer$FileHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L182) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.HtmlViewer$FileHandler$<anonymous@191>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HtmlViewer.java#L191) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.IcePDFViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L35) · herda `AbstractViewer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(IcePDFViewer.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L37) |
| `pdfController` | `SwingController` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L39) |
| `viewerPanel` | `JPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L40) |
| `labelMsg` | `JLabel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L41) |
| `fitMode` | `int` | scalar-or-object | `DocumentViewController.PAGE_FIT_WINDOW_WIDTH` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L43) |
| `viewMode` | `int` | scalar-or-object | `DocumentViewControllerImpl.ONE_COLUMN_VIEW` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L44) |
| `lock` | `Object` | scalar-or-object | `new Object()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L46) |
| `lastContent` | `IStreamSource` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L47) |
| `hitPages` | `ArrayList<Integer>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L267) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L54) → `String`; [isDocumentValid()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L249) → `boolean`; [getToolbarSupported()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L333) → `int`.

## iped.viewers.IcePDFViewer$<anonymous@202>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L202) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.IcePDFViewer$<anonymous@86>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/IcePDFViewer.java#L86) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.ImageFileView

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3293) · herda `FileView` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `imageArray` (static) | `byte[]` | array | `{(byte)137, (byte)80, (byte)78, (byte)71, (byte)13, (byte)10, (byte)26, (byte)10, (byte)0, (byte)0, (byte)0, (byte)13, (byte)73, (byte)72, (byte)68, (byte)82, (byte)0, (byte)0, (byte)0, (byte)16, (byte)0, (byte)0, (byte)0, (byte)16, (byte)8, (byte)2, (byte)0, (byte)0, (byte)0, (byte)144, (byte)145, (byte)104, (byte)54, (byte)0, (byte)0, (byte)0, (byte)9, (byte)112, (byte)72, (byte)89, (byte)115, (byte)0, (byte)0, (byte)14, (byte)196, (byte)0, (byte)0, (byte)14, (byte)196, (byte)1, (byte)149, (byte)43, (byte)14, (byte)27, (byte)0, (byte)0, (byte)0, (byte)224, (byte)73, (byte)68, (byte)65, (byte … [completo em campos.json]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3295) |
| `hvpIcon` (static) | `ImageIcon` | scalar-or-object | `new ImageIcon(imageArray)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3314) |
| `hvp` (static) | `String` | scalar-or-object | `"hvp" ⇒ hvp` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3315) |

## iped.viewers.ImageViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L68) · herda `AbstractViewer` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ImageViewer.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L70) |
| `imagePanel` | `ImageViewPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L72) |
| `toolBar` | `JToolBar` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L73) |
| `sliderBrightness` | `JSlider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L74) |
| `externalImageConverter` | `ExternalImageConverter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L76) |
| `HIGHLIGHT_LOCATION` (static) | `String` | scalar-or-object | `ImageViewer.class.getName() + "HighlightLocation:"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L78) |
| `ACTION_COMMAND_SELECT_AGE_PREFIX` (static) | `String` | scalar-or-object | `"selectAge:" ⇒ selectAge:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L80) |
| `AGE_OPTION_CHILD` (static) | `String` | scalar-or-object | `"Child" ⇒ Child` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L82) |
| `AGE_OPTION_TEENAGER` (static) | `String` | scalar-or-object | `"Teenager" ⇒ Teenager` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L83) |
| `AGE_OPTION_ADULT` (static) | `String` | scalar-or-object | `"Adult" ⇒ Adult` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L84) |
| `AGE_OPTION_MIDDLE_AGE` (static) | `String` | scalar-or-object | `"MiddleAge" ⇒ MiddleAge` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L85) |
| `AGE_OPTION_AGED` (static) | `String` | scalar-or-object | `"Aged" ⇒ Aged` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L86) |
| `actionRotLeft` (static) | `String` | scalar-or-object | `"rotate-left" ⇒ rotate-left` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L88) |
| `actionRotRight` (static) | `String` | scalar-or-object | `"rotate-right" ⇒ rotate-right` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L89) |
| `actionZoomIn` (static) | `String` | scalar-or-object | `"zoom-in" ⇒ zoom-in` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L90) |
| `actionZoomOut` (static) | `String` | scalar-or-object | `"zoom-out" ⇒ zoom-out` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L91) |
| `actionFitWidth` (static) | `String` | scalar-or-object | `"fit-width" ⇒ fit-width` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L92) |
| `actionFitWindow` (static) | `String` | scalar-or-object | `"fit-window" ⇒ fit-window` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L93) |
| `actionGrayScale` (static) | `String` | scalar-or-object | `"gray-scale" ⇒ gray-scale` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L94) |
| `actionBlur` (static) | `String` | scalar-or-object | `"blur-image" ⇒ blur-image` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L95) |
| `actionHighlightFaces` (static) | `String` | scalar-or-object | `"highlight-faces" ⇒ highlight-faces` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L96) |
| `maxDim` (static) | `int` | scalar-or-object | `2400` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L99) |
| `maxBlurDim` (static) | `int` | scalar-or-object | `512` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L100) |
| `blurIntensity` (static) | `double` | scalar-or-object | `0.02F` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L101) |
| `rectColorMainFacesInTerms` (static) | `Color` | scalar-or-object | `new Color(255, 0, 0, 200)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L103) |
| `rectColorMainFacesOthers` (static) | `Color` | scalar-or-object | `new Color(0, 255, 0, 200)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L104) |
| `rectColorBack` (static) | `Color` | scalar-or-object | `new Color(255, 255, 255, 50)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L105) |
| `ageOptions` (static) | `String[]` | array | `{AGE_OPTION_CHILD, AGE_OPTION_TEENAGER, AGE_OPTION_ADULT, AGE_OPTION_MIDDLE_AGE, AGE_OPTION_AGED}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L107) |
| `selectedAges` (static) | `Set<String>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L108) |
| `ageRectangleColors` (static) | `Map<String, Color>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L109) |
| `image` | `BufferedImage` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L118) |
| `originalImage` | `BufferedImage` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L119) |
| `rotation` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L120) |
| `applyBlurFilter` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L121) |
| `applyGrayScale` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L122) |
| `applyHighlightFaces` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L123) |
| `facesLocations` | `List<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L124) |
| `faceAgeLabels` | `List<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L125) |
| `originalDimension` | `Dimension` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L126) |
| `blurButton` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L128) |
| `grayButton` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L128) |
| `highlightFacesButton` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L128) |
| `ageSelectionButton` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L128) |
| `videoComment` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L130) |
| `enableAgeEstimationCombo` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L132) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L149) → `String`; [getHitsSupported()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L386) → `int`; [getToolbarSupported()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L397) → `int`.

## iped.viewers.ImageViewer$<anonymous@339>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L339) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.ImageViewer$<anonymous@348>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L348) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.ImageViewer$<anonymous@421>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L421) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.ImageViewer$<anonymous@431>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L431) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `8147197693022129080L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L432) |

## iped.viewers.ImageViewer$<anonymous@514>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ImageViewer.java#L514) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.LibreOfficeViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L87) · herda `AbstractViewer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(LibreOfficeViewer.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L89) |
| `officeApplication` | `IOfficeApplication` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L91) |
| `nat` | `NativeView` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L92) |
| `officeFrame` | `IFrame` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L93) |
| `noaPanel` | `JPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L94) |
| `nativelib` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L95) |
| `pathLO` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L95) |
| `userProfileBase` (static) | `String` | scalar-or-object | `"$SYSUSERCONFIG/.iped/libreoffice6/profile" ⇒ $SYSUSERCONFIG/.iped/libreoffice6/profile` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L97) |
| `RESTART_MSG` (static) | `String` | scalar-or-object | `Messages.getString("LibreOfficeViewer.RestartingViewer")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L98) |
| `XLS_LENGTH_TO_COPY` (static) | `int` | scalar-or-object | `20000000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L99) |
| `loading` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L287) |
| `restartCalled` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L288) |
| `lastFile` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L289) |
| `lastContentType` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L290) |
| `lastHighlightTerms` | `Set<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L291) |
| `numTries` | `AtomicInteger` | scalar-or-object | `new AtomicInteger()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L292) |
| `edtMonitor` | `Thread` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L293) |
| `startLOLock` | `Object` | scalar-or-object | `new Object()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L295) |
| `document` | `IDocument` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L296) |
| `blankDoc` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L297) |
| `tempFile` | `File` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L494) |
| `hits` | `ArrayList<Object>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L634) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L148) → `String`; [getUserProfile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L179) → `String`.

## iped.viewers.LibreOfficeViewer$<anonymous@244>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L244) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.LibreOfficeViewer$<anonymous@244>$<anonymous@255>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L255) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.LibreOfficeViewer$<anonymous@329>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L329) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.LibreOfficeViewer$<anonymous@426>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L426) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `blocked` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L427) |

## iped.viewers.LibreOfficeViewer$<anonymous@426>$<anonymous@432>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L432) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.LibreOfficeViewer$<anonymous@474>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L474) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.LibreOfficeViewer$<anonymous@854>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L854) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.LibreOfficeViewer$NotSupported32BitPlatformExcepion

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L232) · herda `RuntimeException` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/LibreOfficeViewer.java#L234) |

## iped.viewers.MetadataViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L51) · herda `AbstractViewer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `df` | `DecimalFormat` | scalar-or-object | `LocalizedFormat.getDecimalInstance("#,###.############")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L53) |
| `dateFormat` | `DateFormat` | scalar-or-object | `new SimpleDateFormat(Messages.getString("MetadataViewer.DateFormat"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L54) |
| `tabPane` | `TabPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L56) |
| `jfxPanel` | `JFXPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L57) |
| `htmlViewers` | `List<HtmlViewer>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L58) |
| `minLenToCollapse` (static) | `int` | scalar-or-object | `128` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L60) |
| `collapsedSubstringLen` (static) | `int` | scalar-or-object | `32` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L61) |
| `comparator` | `FieldComparator` | scalar-or-object | `new FieldComparator()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L72) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L118) → `String`; [isFixed()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L128) → `boolean`.

## iped.viewers.MetadataViewer$<anonymous@139>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L139) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.MetadataViewer$<anonymous@159>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L159) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.MetadataViewer$<anonymous@83>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L83) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.MetadataViewer$FieldComparator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MetadataViewer.java#L63) · herda `—` · implementa `Comparator<String>`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.MsgViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MsgViewer.java#L57) · herda `HtmlViewer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(MsgViewer.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MsgViewer.java#L59) |
| `detector` | `HtmlEncodingDetector` | scalar-or-object | `new HtmlEncodingDetector()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MsgViewer.java#L61) |
| `win1252` | `Charset` | scalar-or-object | `Charset.forName("windows-1252")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MsgViewer.java#L62) |
| `emaillPattern` | `Pattern` | scalar-or-object | `Pattern.compile("<?([0-9a-zA-Z\\+\\.\\_\\%\\-\\#\\!]+\\@[a-zA-Z0-9.-]+)>?")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MsgViewer.java#L63) |
| `imageExts` | `TreeSet<String>` | collection | `new TreeSet<>(Arrays.asList(".jpg", ".jpeg", ".png", ".bmp", ".gif"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MsgViewer.java#L64) |
| `attachs` | `ArrayList<Pair<File, String>>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MsgViewer.java#L66) |
| `dateFormat` | `DateFormat` | scalar-or-object | `new SimpleDateFormat(Messages.getString("EmailViewer.DateFormat"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MsgViewer.java#L67) |
| `tmpFile` | `File` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MsgViewer.java#L68) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MsgViewer.java#L80) → `String`.

## iped.viewers.MsgViewer$AttachmentOpen

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MsgViewer.java#L587) · herda `FileHandler` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.MsgViewer$Index

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MsgViewer.java#L606) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `index` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MsgViewer.java#L608) |

## iped.viewers.MultiViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L23) · herda `AbstractViewer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `cardViewer` | `JPanel` | scalar-or-object | `new JPanel(new CardLayout())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L25) |
| `viewerList` | `ArrayList<AbstractViewer>` | collection | `new ArrayList<AbstractViewer>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L26) |
| `currentViewer` | `AbstractViewer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L27) |
| `searchPanel` | `SearchPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L28) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L59) → `String`; [getHitsSupported()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L159) → `int`; [getToolbarSupported()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L167) → `int`; [isToolbarVisible()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L179) → `boolean`; [isSearchSupported()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L187) → `boolean`; [getCurrentViewer()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L209) → `AbstractViewer`; [getViewerList()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L233) → `List<AbstractViewer>`.

## iped.viewers.MultiViewer$<anonymous@134>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L134) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.MultiViewer$<anonymous@37>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L37) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.MultiViewer$<anonymous@43>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L43) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.MultiViewer$<anonymous@71>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/MultiViewer.java#L71) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.MyComboBoxEditor

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2623) · herda `—` · implementa `ComboBoxEditor`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `txtField` | `JTextField` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2625) |

Getters sem parâmetros (incluem propriedades computadas): [getEditorComponent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2631) → `Component`; [getItem()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L2641) → `Object`.

## iped.viewers.NoJavaFXViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/NoJavaFXViewer.java#L11) · herda `AbstractViewer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `NO_JAVAFX_MSG` (static) | `String` | scalar-or-object | `"<html>" + Messages.getString("NoJavaFXViewer.Warn") + "</html>"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/NoJavaFXViewer.java#L13) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/NoJavaFXViewer.java#L19) → `String`; [getHitsSupported()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/NoJavaFXViewer.java#L50) → `int`.

## iped.viewers.PDFBoxViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L47) · herda `AbstractViewer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `pageCounter2` | `JTextField` | scalar-or-object | `new JTextField(3)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L51) |
| `pageCounter3` | `JLabel` | scalar-or-object | `new JLabel(" / ")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L52) |
| `imgPanel` | `JPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L54) |
| `scrollPane` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L55) |
| `executor` | `ExecutorService` | scalar-or-object | `Executors.newCachedThreadPool()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L57) |
| `is` | `InputStream` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L59) |
| `document` | `PDDocument` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L61) |
| `pdfRenderer` | `PDFRenderer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L62) |
| `image` | `BufferedImage` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L64) |
| `currentContent` | `IStreamSource` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L65) |
| `currentPage` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L66) |
| `numPages` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L67) |
| `zoomFactor` | `double` | scalar-or-object | `1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L68) |
| `painting` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L70) |
| `lastScrollTime` | `long` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L157) |
| `lastScrollPos` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L158) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L83) → `String`.

## iped.viewers.PDFBoxViewer$<anonymous@116>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L116) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.PDFBoxViewer$<anonymous@130>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L130) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.PDFBoxViewer$<anonymous@206>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L206) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.PDFBoxViewer$<anonymous@236>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L236) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.PDFBoxViewer$<anonymous@278>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L278) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.PDFBoxViewer$<anonymous@292>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L292) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.PDFBoxViewer$<anonymous@352>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L352) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.PDFBoxViewer$<anonymous@370>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L370) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.PDFBoxViewer$<anonymous@382>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L382) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.PDFBoxViewer$<anonymous@423>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L423) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.PDFBoxViewer$<anonymous@441>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L441) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.PDFBoxViewer$<anonymous@96>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L96) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/PDFBoxViewer.java#L100) |

## iped.viewers.ReferencedFileViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ReferencedFileViewer.java#L32) · herda `AbstractViewer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `REFERENCE_NOT_FOUND` (static) | `String` | scalar-or-object | `Messages.getString("ReferenceViewer.FileNotFound")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ReferencedFileViewer.java#L34) |
| `REFERENCE_NOT_SUPPORTED` (static) | `String` | scalar-or-object | `Messages.getString("ReferenceViewer.NotSupported")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ReferencedFileViewer.java#L35) |
| `typeNotSupported` | `JLabel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ReferencedFileViewer.java#L37) |
| `multiViewer` | `MultiViewer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ReferencedFileViewer.java#L39) |
| `attachSearcher` | `AttachmentSearcher` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ReferencedFileViewer.java#L40) |
| `lastItem` | `IItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ReferencedFileViewer.java#L41) |
| `tika` | `Tika` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ReferencedFileViewer.java#L42) |
| `actionIfNotLoaded` | `Runnable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ReferencedFileViewer.java#L43) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/ReferencedFileViewer.java#L54) → `String`.

## iped.viewers.RoundButton

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3380) · herda `JButton` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3385) |
| `shape` | `Shape` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3386) |
| `radius` | `int` | scalar-or-object | `12` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3387) |
| `buttonFocusColor` | `Color` | scalar-or-object | `UIManager.getColor("Button.focus")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3388) |

## iped.viewers.TiffViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L37) · herda `ImageViewer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `textCurrentPage` | `JTextField` | scalar-or-object | `new JTextField(2)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L38) |
| `labelNumPages` | `JLabel` | scalar-or-object | `new JLabel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L39) |
| `executor` | `ExecutorService` | scalar-or-object | `Executors.newFixedThreadPool(1)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L40) |
| `pageComponents` | `List<JComponent>` | collection | `new ArrayList<JComponent>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L41) |
| `is` | `InputStream` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L43) |
| `iis` | `ImageInputStream` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L44) |
| `reader` | `ImageReader` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L45) |
| `currentContent` | `IStreamSource` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L47) |
| `currentPage` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L48) |
| `numPages` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L49) |
| `orientation` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L50) |
| `highlightTerms` | `Set<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L51) |
| `actionFirstPage` (static) | `String` | scalar-or-object | `"first-page" ⇒ first-page` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L53) |
| `actionPreviousPage` (static) | `String` | scalar-or-object | `"previous-page" ⇒ previous-page` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L54) |
| `actionNextPage` (static) | `String` | scalar-or-object | `"next-page" ⇒ next-page` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L55) |
| `actionLastPage` (static) | `String` | scalar-or-object | `"last-page" ⇒ last-page` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L56) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L58) → `String`.

## iped.viewers.TiffViewer$<anonymous@148>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L148) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.TiffViewer$<anonymous@177>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L177) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.TiffViewer$<anonymous@240>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L240) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.TiffViewer$<anonymous@77>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/TiffViewer.java#L77) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.api.AbstractViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L34) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(AbstractViewer.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L36) |
| `resPath` (static) | `String` | scalar-or-object | `"/iped/viewers/res/" ⇒ /iped/viewers/res/` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L38) |
| `panel` | `JPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L40) |
| `owner` | `Window` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L42) |
| `currentHit` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L44) |
| `totalHits` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L44) |
| `isToolbarVisible` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L46) |

Getters sem parâmetros (incluem propriedades computadas): [getPanel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L66) → `JPanel`; [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L70) → `String`; [getOwner()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L72) → `Window`; [getHitsSupported()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L138) → `int`; [getToolbarSupported()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L147) → `int`; [isToolbarVisible()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L155) → `boolean`; [isSearchSupported()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L159) → `boolean`.

## iped.viewers.api.AbstractViewer$TransferableImage

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L184) · herda `—` · implementa `Transferable, ClipboardOwner`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `i` | `Image` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L186) |

Getters sem parâmetros (incluem propriedades computadas): [getTransferDataFlavors()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AbstractViewer.java#L201) → `DataFlavor[]`.

## iped.viewers.api.AttachmentSearcher

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/AttachmentSearcher.java#L9) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.api.CancelableWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/CancelableWorker.java#L23) · herda `SwingWorker<T, V>` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.api.ClearFilterListener

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ClearFilterListener.java#L3) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.api.GUIProvider

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/GUIProvider.java#L10) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getColumnsManager()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/GUIProvider.java#L14) → `IColumnsManager`; [getSelectedBookmarks()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/GUIProvider.java#L16) → `Set<String>`; [getSelectedCategories()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/GUIProvider.java#L18) → `Set<String>`.

## iped.viewers.api.IBitmapFilter

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IBitmapFilter.java#L5) · herda `IFilter` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getBitmap()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IBitmapFilter.java#L6) → `RoaringBitmap[]`; [isToFilterOut()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IBitmapFilter.java#L12) → `boolean`.

## iped.viewers.api.IColumnsManager

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IColumnsManager.java#L8) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getLoadedCols()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IColumnsManager.java#L10) → `String[]`.

## iped.viewers.api.IFileProcessor

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IFileProcessor.java#L3) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.api.IFilter

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IFilter.java#L8) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.api.IFilterChangeListener

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IFilterChangeListener.java#L3) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.api.IFilterer

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IFilterer.java#L11) · herda `ClearFilterListener` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IFilterer.java#L13) → `List<IFilter>`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IFilterer.java#L15) → `boolean`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IFilterer.java#L17) → `boolean`; [getFilterName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IFilterer.java#L19) → `String`.

## iped.viewers.api.IItemRef

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IItemRef.java#L6) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getItemRef()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IItemRef.java#L8) → `IItem`; [getItemRefId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IItemRef.java#L10) → `IItemId`.

## iped.viewers.api.IMiniaturizable

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IMiniaturizable.java#L5) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getThumb()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IMiniaturizable.java#L7) → `BufferedImage`.

## iped.viewers.api.IMultiSearchResultProvider

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IMultiSearchResultProvider.java#L10) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getResults()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IMultiSearchResultProvider.java#L11) → `IMultiSearchResult`; [getResultsTable()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IMultiSearchResultProvider.java#L16) → `JTable`; [getSortColumn()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IMultiSearchResultProvider.java#L21) → `String`; [getSortOrder()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IMultiSearchResultProvider.java#L26) → `SortOrder`; [getIPEDSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IMultiSearchResultProvider.java#L31) → `IIPEDSource`.

## iped.viewers.api.IMutableFilter

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IMutableFilter.java#L13) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `filterChangeListeners` | `ArrayList<IFilterChangeListener>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IMutableFilter.java#L14) |

## iped.viewers.api.IProgressMonitor

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IProgressMonitor.java#L3) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.api.IQuantifiableFilter

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IQuantifiableFilter.java#L3) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getQuantityValue()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IQuantifiableFilter.java#L5) → `int`.

## iped.viewers.api.IQueryFilter

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IQueryFilter.java#L5) · herda `IFilter` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IQueryFilter.java#L6) → `Query`.

## iped.viewers.api.IQueryFilterer

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IQueryFilterer.java#L5) · herda `IFilterer` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IQueryFilterer.java#L6) → `Query`.

## iped.viewers.api.IResultSetFilter

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IResultSetFilter.java#L9) · herda `IFilter` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.api.IResultSetFilterer

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IResultSetFilterer.java#L3) · herda `IFilterer` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/IResultSetFilterer.java#L9) → `IFilter`.

## iped.viewers.api.ITextParser

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ITextParser.java#L7) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getParsedFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ITextParser.java#L9) → `FileChannel`; [getSortedHits()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ITextParser.java#L17) → `TreeMap<Long, int[]>`; [getHits()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ITextParser.java#L21) → `ArrayList<Long>`; [getViewRows()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ITextParser.java#L25) → `ArrayList<Long>`; [getProgressMonitor()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ITextParser.java#L29) → `IProgressMonitor`; [getFirstHitAutoSelected()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ITextParser.java#L33) → `boolean`.

## iped.viewers.api.Messages

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/Messages.java#L12) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `BUNDLE_NAME` (static) | `String` | scalar-or-object | `"iped-desktop-messages" ⇒ iped-desktop-messages` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/Messages.java#L14) |
| `RESOURCE_BUNDLE` (static) | `ResourceBundle` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/Messages.java#L16) |

## iped.viewers.api.ResultSetViewer

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ResultSetViewer.java#L12) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getTitle()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ResultSetViewer.java#L18) → `String`; [getID()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ResultSetViewer.java#L20) → `String`; [getPanel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ResultSetViewer.java#L22) → `JPanel`; [getGUIProvider()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ResultSetViewer.java#L30) → `GUIProvider`.

## iped.viewers.api.ResultSetViewerConfiguration

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ResultSetViewerConfiguration.java#L9) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getResultSetViewers()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/ResultSetViewerConfiguration.java#L11) → `List<ResultSetViewer>`.

## iped.viewers.api.events.RowSorterTableDataChange

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/events/RowSorterTableDataChange.java#L9) · herda `TableModelEvent` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `sortKeys` | `List<? extends SortKey>` | collection | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/events/RowSorterTableDataChange.java#L10) |

Getters sem parâmetros (incluem propriedades computadas): [getSortKeys()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/api/events/RowSorterTableDataChange.java#L21) → `List<? extends SortKey>`.

## iped.viewers.bookmarks.IBookmarksController

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/bookmarks/IBookmarksController.java#L3) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `instance` (static) | `IBookmarksController[]` | array | `new IBookmarksController[1]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/bookmarks/IBookmarksController.java#L5) |

Getters sem parâmetros (incluem propriedades computadas): [isMultiSetting()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/bookmarks/IBookmarksController.java#L9) → `boolean`; [get()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/bookmarks/IBookmarksController.java#L15) → `IBookmarksController`.

## iped.viewers.components.HitsTable

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/HitsTable.java#L27) · herda `JTable` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/HitsTable.java#L29) |

## iped.viewers.components.HitsTableModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/HitsTableModel.java#L28) · herda `AbstractTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/HitsTableModel.java#L30) |
| `textViewer` | `ATextViewer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/HitsTableModel.java#L31) |
| `columnNames` | `String[]` | array | `{"", Messages.getString("HitsTableModel.ContentHits")}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/HitsTableModel.java#L33) |
| `htmlStartTag` (static) | `String` | scalar-or-object | `"<html><p style=\"width:4000px;\">" ⇒ <html><p style="width:4000px;">` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/HitsTableModel.java#L37) |
| `htmlEndTag` (static) | `String` | scalar-or-object | `"</p></html>" ⇒ </p></html>` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/HitsTableModel.java#L38) |

Getters sem parâmetros (incluem propriedades computadas): [getColumnCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/HitsTableModel.java#L45) → `int`; [getRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/HitsTableModel.java#L50) → `int`.

## iped.viewers.components.ImageViewPanel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/ImageViewPanel.java#L32) · herda `JPanel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `image` | `BufferedImage` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/ImageViewPanel.java#L37) |
| `orgImage` | `BufferedImage` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/ImageViewPanel.java#L39) |
| `serialVersionUID` (static) | `long` | scalar-or-object | `5489808946126559253L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/ImageViewPanel.java#L48) |
| `scrollPane` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/ImageViewPanel.java#L53) |
| `zoomFactor` | `double` | scalar-or-object | `1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/ImageViewPanel.java#L58) |
| `imgPanel` | `JPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/ImageViewPanel.java#L63) |
| `initialFitMode` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/ImageViewPanel.java#L68) |

Getters sem parâmetros (incluem propriedades computadas): [getImage()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/ImageViewPanel.java#L41) → `BufferedImage`.

## iped.viewers.components.ImageViewPanel$<anonymous@112>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/ImageViewPanel.java#L112) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `refPos` | `Point` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/ImageViewPanel.java#L113) |

## iped.viewers.components.ImageViewPanel$<anonymous@76>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/ImageViewPanel.java#L76) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-7607117377739877804L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/components/ImageViewPanel.java#L80) |

## iped.viewers.customFileFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3342) · herda `javax.swing.filechooser.FileFilter` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `extensions` | `String[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3344) |
| `description` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3345) |

Getters sem parâmetros (incluem propriedades computadas): [getDescription()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/HexViewerPlus.java#L3375) → `String`.

## iped.viewers.localization.Messages

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/localization/Messages.java#L8) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `BUNDLE_NAME` (static) | `String` | scalar-or-object | `"iped-viewer-messages" ⇒ iped-viewer-messages` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/localization/Messages.java#L10) |
| `RESOURCE_BUNDLE` (static) | `ResourceBundle` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/localization/Messages.java#L12) |

## iped.viewers.search.CenterTopLayoutManager

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/CenterTopLayoutManager.java#L9) · herda `—` · implementa `LayoutManager2`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `TOP` (static) | `String` | scalar-or-object | `"TOP" ⇒ TOP` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/CenterTopLayoutManager.java#L10) |
| `CENTER` (static) | `String` | scalar-or-object | `"CENTER" ⇒ CENTER` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/CenterTopLayoutManager.java#L11) |
| `xBorder` (static) | `int` | scalar-or-object | `16` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/CenterTopLayoutManager.java#L12) |
| `yBorder` (static) | `int` | scalar-or-object | `4` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/CenterTopLayoutManager.java#L13) |
| `center` | `Component` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/CenterTopLayoutManager.java#L14) |
| `top` | `Component` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/CenterTopLayoutManager.java#L14) |

## iped.viewers.search.HitsUpdater

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-api/src/main/java/iped/viewers/search/HitsUpdater.java#L3) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.search.SearchEvent

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchEvent.java#L5) · herda `EventObject` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-9126965849951582631L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchEvent.java#L6) |
| `type` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchEvent.java#L7) |
| `termChange` (static) | `int` | scalar-or-object | `1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchEvent.java#L8) |
| `prevHit` (static) | `int` | scalar-or-object | `2` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchEvent.java#L9) |
| `nextHit` (static) | `int` | scalar-or-object | `3` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchEvent.java#L10) |

Getters sem parâmetros (incluem propriedades computadas): [getType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchEvent.java#L17) → `int`.

## iped.viewers.search.SearchListener

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchListener.java#L4) · herda `EventListener` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.search.SearchPanel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L35) · herda `JPanel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `2822133907330094018L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L36) |
| `searchText` | `JTextField` | scalar-or-object | `new JTextField(30)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L37) |
| `hitsLabel` | `JLabel` | scalar-or-object | `new JLabel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L38) |
| `listeners` | `List<SearchListener>` | collection | `new ArrayList<SearchListener>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L39) |
| `but` | `Ellipse2D[]` | array | `new Ellipse2D[3]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L40) |
| `currBut` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L41) |
| `totHits` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L41) |
| `currPress` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L42) |
| `nf` | `NumberFormat` | scalar-or-object | `LocalizedFormat.getNumberInstance()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L43) |
| `colorShadow` (static) | `Color` | scalar-or-object | `new Color(128, 128, 128, 40)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L45) |
| `colorEnable` (static) | `Color` | scalar-or-object | `new Color(64, 64, 64)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L46) |
| `colorDisable` (static) | `Color` | scalar-or-object | `new Color(196, 196, 196)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L47) |
| `colorHover` (static) | `Color` | scalar-or-object | `new Color(235, 235, 235)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L48) |
| `colorPress` (static) | `Color` | scalar-or-object | `new Color(210, 210, 210)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L49) |
| `strokeIcon` (static) | `Stroke` | scalar-or-object | `new BasicStroke(1.5F, BasicStroke.CAP_SQUARE, BasicStroke.JOIN_MITER)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L50) |
| `strokeBorder` (static) | `Stroke` | scalar-or-object | `new BasicStroke(1.0F, BasicStroke.CAP_ROUND, BasicStroke.JOIN_ROUND)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L51) |

Getters sem parâmetros (incluem propriedades computadas): [getText()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L243) → `String`.

## iped.viewers.search.SearchPanel$<anonymous@109>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L109) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.search.SearchPanel$<anonymous@132>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L132) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.search.SearchPanel$<anonymous@63>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L63) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.search.SearchPanel$<anonymous@63>$<anonymous@65>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L65) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.search.SearchPanel$<anonymous@76>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L76) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.search.SearchPanel$<anonymous@93>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/search/SearchPanel.java#L93) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.util.DefaultPolicy

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/DefaultPolicy.java#L26) · herda `Policy` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `viewer` (static) | `URI` | scalar-or-object | `getHtmlViewerURI()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/DefaultPolicy.java#L28) |
| `allowedPerms` | `List<Permission>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/DefaultPolicy.java#L30) |

Getters sem parâmetros (incluem propriedades computadas): [getHtmlViewerURI()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/DefaultPolicy.java#L32) → `URI`.

## iped.viewers.util.ImageMetadataUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ImageMetadataUtil.java#L23) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `TAG_THUMBNAIL_DATA` (static) | `int` | scalar-or-object | `65536` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ImageMetadataUtil.java#L24) |
| `exifReaderUpdated` (static) | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ImageMetadataUtil.java#L25) |

## iped.viewers.util.ImageMetadataUtil$<anonymous@42>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ImageMetadataUtil.java#L42) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.util.LOExtractor

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LOExtractor.java#L23) · herda `CancelableWorker<Object, Object>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `output` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LOExtractor.java#L25) |
| `input` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LOExtractor.java#L25) |
| `progressMonitor` | `ProgressDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LOExtractor.java#L26) |
| `progress` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LOExtractor.java#L27) |
| `numSubitens` | `int` | scalar-or-object | `2876` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LOExtractor.java#L27) |
| `completed` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LOExtractor.java#L28) |

## iped.viewers.util.LOExtractor$<anonymous@48>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LOExtractor.java#L48) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.util.LibreOfficeFinder

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LibreOfficeFinder.java#L12) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(LibreOfficeFinder.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LibreOfficeFinder.java#L14) |
| `targetName` (static) | `String` | scalar-or-object | `"libreoffice6" ⇒ libreoffice6` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LibreOfficeFinder.java#L16) |
| `winPathLO` (static) | `File` | scalar-or-object | `getWinLOTarget()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LibreOfficeFinder.java#L18) |
| `libreofficeZip` (static) | `String` | scalar-or-object | `"tools/libreoffice.zip" ⇒ tools/libreoffice.zip` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LibreOfficeFinder.java#L20) |
| `baseDir` (static) | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LibreOfficeFinder.java#L22) |
| `detectedPath` (static) | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LibreOfficeFinder.java#L24) |

Getters sem parâmetros (incluem propriedades computadas): [getWinLOTarget()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LibreOfficeFinder.java#L26) → `File`.

## iped.viewers.util.LuceneSimpleHTMLEncoder

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/LuceneSimpleHTMLEncoder.java#L23) · herda `—` · implementa `Encoder`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.util.ProgressDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L38) · herda `—` · implementa `ActionListener, Runnable, IProgressMonitor`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `DEFAULT_MILLIS_TO_POPUP` (static) | `long` | scalar-or-object | `500` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L40) |
| `millisToPopup` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L42) |
| `scale` | `float` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L43) |
| `msg` | `JLabel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L44) |
| `note` | `String` | scalar-or-object | `Messages.getString("ProgressDialog.Searching")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L45) |
| `progressBar` | `JProgressBar` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L46) |
| `button` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L47) |
| `parent` | `Component` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L48) |
| `dialog` | `JDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L49) |
| `indeterminate` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L50) |
| `modal` | `Dialog.ModalityType` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L51) |
| `lock` | `Object` | scalar-or-object | `this` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L52) |
| `canceled` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L54) |
| `closed` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L54) |
| `task` | `CancelableWorker<?, ?>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L56) |
| `length` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L58) |
| `extraWidth` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L59) |

Getters sem parâmetros (incluem propriedades computadas): [isCanceled()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L176) → `boolean`; [getExtraWidth()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L223) → `int`.

## iped.viewers.util.ProgressDialog$<anonymous@156>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L156) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.util.ProgressDialog$<anonymous@165>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L165) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.util.ProgressDialog$<anonymous@181>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L181) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.util.ProgressDialog$<anonymous@211>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L211) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.util.ProgressDialog$<anonymous@83>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L83) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.util.ProgressDialog$<anonymous@99>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/ProgressDialog.java#L99) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.util.UNOLibFinder

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/UNOLibFinder.java#L14) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.viewers.util.UNOLibFinder$Drain

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/UNOLibFinder.java#L115) · herda `Thread` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `stream` | `InputStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/util/UNOLibFinder.java#L130) |

