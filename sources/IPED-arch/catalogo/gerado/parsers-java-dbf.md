# parsers-java-dbf: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## com.linuxense.javadbf.DBFBase

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFBase.java#L15) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `characterSetName` | `String` | scalar-or-object | `"8859_1" ⇒ 8859_1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFBase.java#L17) |
| `END_OF_DATA` | `int` | scalar-or-object | `26` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFBase.java#L18) |

Getters sem parâmetros (incluem propriedades computadas): [getCharactersetName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFBase.java#L26) → `String`.

## com.linuxense.javadbf.DBFException

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFException.java#L16) · herda `IOException` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFException.java#L18) |

## com.linuxense.javadbf.DBFField

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L25) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `FIELD_TYPE_C` (static) | `byte` | scalar-or-object | `(byte)'C'` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L27) |
| `FIELD_TYPE_L` (static) | `byte` | scalar-or-object | `(byte)'L'` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L28) |
| `FIELD_TYPE_N` (static) | `byte` | scalar-or-object | `(byte)'N'` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L29) |
| `FIELD_TYPE_F` (static) | `byte` | scalar-or-object | `(byte)'F'` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L30) |
| `FIELD_TYPE_D` (static) | `byte` | scalar-or-object | `(byte)'D'` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L31) |
| `FIELD_TYPE_M` (static) | `byte` | scalar-or-object | `(byte)'M'` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L32) |
| `fieldName` | `byte[]` | array | `new byte[11]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L35) |
| `dataType` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L36) |
| `reserv1` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L37) |
| `fieldLength` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L38) |
| `decimalCount` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L39) |
| `reserv2` | `short` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L40) |
| `workAreaId` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L41) |
| `reserv3` | `short` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L42) |
| `setFieldsFlag` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L43) |
| `reserv4` | `byte[]` | array | `new byte[7]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L44) |
| `indexFieldFlag` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L45) |
| `nameNullIndex` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L49) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L135) → `String`; [getDataType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L145) → `byte`; [getFieldLength()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L155) → `int`; [getDecimalCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFField.java#L169) → `int`.

## com.linuxense.javadbf.DBFHeader

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L23) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `SIG_DBASE_III` (static) | `byte` | scalar-or-object | `(byte)3` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L25) |
| `signature` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L28) |
| `year` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L29) |
| `month` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L30) |
| `day` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L31) |
| `numberOfRecords` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L32) |
| `headerLength` | `short` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L33) |
| `recordLength` | `short` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L34) |
| `reserv1` | `short` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L35) |
| `incompleteTransaction` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L36) |
| `encryptionFlag` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L37) |
| `freeRecordThread` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L38) |
| `reserv2` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L39) |
| `reserv3` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L40) |
| `mdxFlag` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L41) |
| `languageDriver` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L42) |
| `reserv4` | `short` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L43) |
| `fieldArray` | `DBFField[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L44) |
| `terminator1` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFHeader.java#L45) |

## com.linuxense.javadbf.DBFReader

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFReader.java#L69) · herda `DBFBase` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `dataInputStream` | `DataInputStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFReader.java#L71) |
| `header` | `DBFHeader` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFReader.java#L72) |
| `isClosed` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFReader.java#L75) |

Getters sem parâmetros (incluem propriedades computadas): [getRecordCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFReader.java#L127) → `int`; [getFieldCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFReader.java#L152) → `int`.

## com.linuxense.javadbf.DBFWriter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFWriter.java#L36) · herda `DBFBase` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `header` | `DBFHeader` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFWriter.java#L39) |
| `v_records` | `Vector<Object>` | collection | `new Vector<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFWriter.java#L40) |
| `recordCount` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFWriter.java#L41) |
| `raf` | `RandomAccessFile` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFWriter.java#L42) |
| `appendMode` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/DBFWriter.java#L43) |

## com.linuxense.javadbf.Utils

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/Utils.java#L22) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ALIGN_LEFT` (static) | `int` | scalar-or-object | `10` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/Utils.java#L24) |
| `ALIGN_RIGHT` (static) | `int` | scalar-or-object | `12` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/java-dbf/src/main/java/com/linuxense/javadbf/Utils.java#L25) |

