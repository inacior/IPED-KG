# iped-carvers: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.carvers.api.CarvedItemListener

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarvedItemListener.java#L5) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.carvers.api.Carver

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Carver.java#L7) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getCarverTypes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Carver.java#L24) → `CarverType[]`.

## iped.carvers.api.CarverConfiguration

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverConfiguration.java#L9) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getCarverTypes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverConfiguration.java#L11) → `CarverType[]`; [getPopulatedTree()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverConfiguration.java#L26) → `AhoCorasick`; [getRegisteredCarvers()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverConfiguration.java#L29) → `HashMap<CarverType, Carver>`; [isToIgnoreCorrupted()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverConfiguration.java#L33) → `boolean`.

## iped.carvers.api.CarverConfigurationException

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverConfigurationException.java#L3) · herda `Exception` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverConfigurationException.java#L4) |

## iped.carvers.api.CarverType

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L12) · herda `—` · implementa `Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L16) |
| `name` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L18) |
| `carverClass` | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L19) |
| `carverScript` | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L20) |
| `mimeType` | `MediaType` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L21) |
| `bigendian` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L23) |
| `sizePos` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L24) |
| `sizeBytes` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L24) |
| `signatures` | `ArrayList<Signature>` | collection | `new ArrayList<Signature>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L25) |
| `minLength` | `Long` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L26) |
| `maxLength` | `Long` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L26) |
| `stopOnNextHeader` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L27) |
| `hasFooter` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L28) |
| `hasLengthRef` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L29) |

Getters sem parâmetros (incluem propriedades computadas): [hashCode()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L36) → `int`; [getMimeType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L114) → `MediaType`; [getMinLength()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L122) → `Long`; [getMaxLength()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L134) → `Long`; [isStopOnNextHeader()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L146) → `boolean`; [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L154) → `String`; [getCarverClass()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L162) → `String`; [getCarverScript()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L170) → `String`; [isBigendian()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L178) → `boolean`; [getSizePos()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L186) → `int`; [getSizeBytes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L194) → `int`; [getSignatures()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L202) → `ArrayList<Signature>`; [hasFooter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L210) → `boolean`; [hasLengthRef()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/CarverType.java#L214) → `boolean`.

## iped.carvers.api.Hit

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Hit.java#L3) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `sig` | `Signature` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Hit.java#L5) |
| `off` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Hit.java#L6) |

Getters sem parâmetros (incluem propriedades computadas): [getOffset()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Hit.java#L13) → `long`; [getSignature()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Hit.java#L17) → `Signature`.

## iped.carvers.api.InvalidCarvedObjectException

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/InvalidCarvedObjectException.java#L3) · herda `Exception` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/InvalidCarvedObjectException.java#L5) |

## iped.carvers.api.Signature

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L5) · herda `—` · implementa `Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L9) |
| `carverType` | `CarverType` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L11) |
| `seqs` | `byte[][]` | array | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L12) |
| `seqEndPos` | `int[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L13) |
| `signatureType` | `SignatureType` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L14) |
| `sigString` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L15) |
| `length` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L16) |

Getters sem parâmetros (incluem propriedades computadas): [getSignatureType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L24) → `SignatureType`; [getCarverType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L28) → `CarverType`; [isFooter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L32) → `boolean`; [isHeader()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L36) → `boolean`; [getLength()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L40) → `int`; [getSigString()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L48) → `String`.

## iped.carvers.api.Signature$SignatureType

`ENUM` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L44) · herda `—` · implementa `Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `HEADER` (enum) (static) | `SignatureType` | scalar-or-object | `new SignatureType()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L45) |
| `FOOTER` (enum) (static) | `SignatureType` | scalar-or-object | `new SignatureType()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L45) |
| `ESCAPEFOOTER` (enum) (static) | `SignatureType` | scalar-or-object | `new SignatureType()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L45) |
| `LENGTHREF` (enum) (static) | `SignatureType` | scalar-or-object | `new SignatureType()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L45) |
| `CONTROL` (enum) (static) | `SignatureType` | scalar-or-object | `new SignatureType()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-api/src/main/java/iped/carvers/api/Signature.java#L45) |

## iped.carvers.custom.DERCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/DERCarver.java#L20) · herda `AbstractCarver` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.carvers.custom.EMLCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/EMLCarver.java#L10) · herda `DefaultCarver` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `lastFooter` | `Hit` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/EMLCarver.java#L11) |

## iped.carvers.custom.MOVCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/MOVCarver.java#L17) · herda `AbstractCarver` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `mp4AtomTypes` (static) | `String[]` | array | `{"ftyp", "moov", "mdat", "skip", "free", "wide", "pnot", "uuid", "meta", "pict", "PICT", "pdin", "junk"}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/MOVCarver.java#L19) |
| `atomSet` (static) | `HashSet<String>` | collection | `new HashSet<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/MOVCarver.java#L21) |
| `defaultMinLength` | `int` | scalar-or-object | `100000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/MOVCarver.java#L27) |
| `defaultMaxLength` | `int` | scalar-or-object | `500000000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/MOVCarver.java#L28) |

## iped.carvers.custom.MatroskaCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/MatroskaCarver.java#L11) · herda `DefaultCarver` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `DESCRIPTORS` (static) | `long[]` | array | `{0L, 128L, 16384L, 2097152L, 268435456L, 34359738368L, 4398046511104L, 562949953421312L, 72057594037927936L}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/MatroskaCarver.java#L12) |
| `VALUES` (static) | `long[]` | array | `{0L, 127L, 16383L, 2097151L, 268435455L, 34359738367L, 4398046511103L, 562949953421311L, 72057594037927935L}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/MatroskaCarver.java#L14) |
| `keys` (static) | `String[]` | array | `{"webm", "matroska"}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/MatroskaCarver.java#L16) |

## iped.carvers.custom.OLECarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/OLECarver.java#L13) · herda `AbstractCarver` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.carvers.custom.OpusCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/OpusCarver.java#L12) · herda `DefaultCarver` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `keyOggs` (static) | `char[]` | array | `{'O', 'g', 'g', 'S', 0}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/OpusCarver.java#L13) |
| `keyOpus` (static) | `char[]` | array | `"OpusHead".toCharArray()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/OpusCarver.java#L14) |

## iped.carvers.custom.PDFCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/PDFCarver.java#L11) · herda `DefaultCarver` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `lastFooter` | `Hit` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/PDFCarver.java#L12) |
| `startxref` (static) | `String` | scalar-or-object | `"startxref" ⇒ startxref` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/PDFCarver.java#L14) |
| `xref` (static) | `String` | scalar-or-object | `"xref" ⇒ xref` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/PDFCarver.java#L15) |

## iped.carvers.custom.ResumeDatCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/ResumeDatCarver.java#L5) · herda `TorrentCarver` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getCarvedNamePrefix()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/ResumeDatCarver.java#L21) → `String`; [getCarvedNameSuffix()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/ResumeDatCarver.java#L26) → `String`.

## iped.carvers.custom.ResumeDatEntryCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/ResumeDatEntryCarver.java#L11) · herda `AbstractCarver` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `maxNameBlockLen` (static) | `int` | scalar-or-object | `512` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/ResumeDatEntryCarver.java#L12) |
| `minNameBlockLen` (static) | `int` | scalar-or-object | `8` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/ResumeDatEntryCarver.java#L13) |
| `maxSeedtimeBlockLen` (static) | `int` | scalar-or-object | `16` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/ResumeDatEntryCarver.java#L14) |

Getters sem parâmetros (incluem propriedades computadas): [isSpecificIgnoreCorrupted()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/ResumeDatEntryCarver.java#L16) → `boolean`; [getCarvedNamePrefix()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/ResumeDatEntryCarver.java#L21) → `String`; [getCarvedNameSuffix()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/ResumeDatEntryCarver.java#L26) → `String`.

## iped.carvers.custom.SQLiteCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/SQLiteCarver.java#L16) · herda `AbstractCarver` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.carvers.custom.SevenZipCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/SevenZipCarver.java#L10) · herda `AbstractCarver` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.carvers.custom.TorTCCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/TorTCCarver.java#L11) · herda `DefaultCarver` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `MAX_BUF_SIZE` (static) | `int` | scalar-or-object | `1 << 20` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/TorTCCarver.java#L13) |

Getters sem parâmetros (incluem propriedades computadas): [isSpecificIgnoreCorrupted()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/TorTCCarver.java#L15) → `boolean`.

## iped.carvers.custom.TorrentCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/TorrentCarver.java#L15) · herda `DefaultCarver` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [isSpecificIgnoreCorrupted()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/TorrentCarver.java#L16) → `boolean`.

## iped.carvers.custom.ZIPCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/custom/ZIPCarver.java#L18) · herda `FromFarthestHeaderCarver` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.carvers.standard.AbstractCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L19) · herda `—` · implementa `Carver`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `carverTypes` | `CarverType[]` | array | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L20) |
| `headersWaitingFooters` | `ArrayDeque<Hit>` | collection | `new ArrayDeque<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L22) |
| `headersWithStopOnNext` | `LinkedList<Hit>` | collection | `new LinkedList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L35) |
| `maxWaitingHeaders` | `int` | scalar-or-object | `1000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L37) |
| `carvedItemListeners` | `ArrayList<CarvedItemListener>` | collection | `new ArrayList<CarvedItemListener>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L39) |
| `lastEscapeFooter` | `Hit` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L41) |
| `ignoreCorrupted` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L42) |

Getters sem parâmetros (incluem propriedades computadas): [getCarvedNamePrefix()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L157) → `String`; [getCarvedNameSuffix()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L165) → `String`; [getCarverTypes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L188) → `CarverType[]`; [isSpecificIgnoreCorrupted()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L305) → `boolean`.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `carveFromHeader` | `offsetFile.setMediaType` | `header.getSignature().getCarverType().getMimeType()` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L108) |
| `carveFromHeader` | `offsetFile.getMetadata().add` | `CarvedBy` | `this.getClass().getName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L113) |
| `carveFromHeader` | `offsetFile.getMetadata().add` | `CarvedOffset` | `Long.toString(offsetFile.getFileOffset())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L114) |

## iped.carvers.standard.DefaultCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/DefaultCarver.java#L9) · herda `AbstractCarver` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.carvers.standard.FromFarthestHeaderCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/FromFarthestHeaderCarver.java#L10) · herda `DefaultCarver` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.carvers.standard.JSCarver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/JSCarver.java#L20) · herda `DefaultCarver` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `engine` | `ScriptEngine` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/JSCarver.java#L21) |
| `inv` | `Invocable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/JSCarver.java#L22) |

Getters sem parâmetros (incluem propriedades computadas): [getCarverTypes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/JSCarver.java#L92) → `CarverType[]`.

## org.arabidopsis.ahocorasick.AhoCorasick

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/AhoCorasick.java#L67) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `root` | `State` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/AhoCorasick.java#L68) |
| `prepared` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/AhoCorasick.java#L69) |

Getters sem parâmetros (incluem propriedades computadas): [getRoot()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/AhoCorasick.java#L151) → `State`.

## org.arabidopsis.ahocorasick.Benchmark

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/Benchmark.java#L39) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## org.arabidopsis.ahocorasick.DenseEdgeList

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/DenseEdgeList.java#L37) · herda `—` · implementa `EdgeList`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `array` | `State[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/DenseEdgeList.java#L38) |
| `wild` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/DenseEdgeList.java#L39) |

Getters sem parâmetros (incluem propriedades computadas): [isWild()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/DenseEdgeList.java#L90) → `boolean`.

## org.arabidopsis.ahocorasick.EdgeList

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/EdgeList.java#L35) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## org.arabidopsis.ahocorasick.Queue

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/Queue.java#L37) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `l1` | `ArrayList<T>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/Queue.java#L38) |
| `l2` | `ArrayList<T>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/Queue.java#L39) |

Getters sem parâmetros (incluem propriedades computadas): [isEmpty()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/Queue.java#L50) → `boolean`.

## org.arabidopsis.ahocorasick.SearchResult

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/SearchResult.java#L45) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `lastMatchedState` | `State` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/SearchResult.java#L46) |
| `bytes` | `byte[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/SearchResult.java#L47) |
| `lastIndex` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/SearchResult.java#L48) |

Getters sem parâmetros (incluem propriedades computadas): [getOutputs()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/SearchResult.java#L59) → `List<Object>`; [getLastIndex()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/SearchResult.java#L67) → `int`.

## org.arabidopsis.ahocorasick.Searcher

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/Searcher.java#L38) · herda `—` · implementa `Iterator<SearchResult>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `currentResult` | `SearchResult` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/Searcher.java#L40) |
| `tree` | `AhoCorasick` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/Searcher.java#L41) |

Getters sem parâmetros (incluem propriedades computadas): [hasNext()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/Searcher.java#L48) → `boolean`.

## org.arabidopsis.ahocorasick.SparseEdgeList

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/SparseEdgeList.java#L35) · herda `—` · implementa `EdgeList`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `head` | `Cons` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/SparseEdgeList.java#L36) |

## org.arabidopsis.ahocorasick.SparseEdgeList$Cons

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/SparseEdgeList.java#L77) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `b` | `byte` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/SparseEdgeList.java#L78) |
| `s` | `State` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/SparseEdgeList.java#L79) |
| `next` | `Cons` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/SparseEdgeList.java#L80) |

## org.arabidopsis.ahocorasick.State

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/State.java#L38) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `THRESHOLD_TO_USE_SPARSE` (static) | `int` | scalar-or-object | `Integer.MAX_VALUE` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/State.java#L44) |
| `depth` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/State.java#L46) |
| `edgeList` | `DenseEdgeList` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/State.java#L47) |
| `fail` | `State` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/State.java#L48) |
| `outputs` | `List<Object>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/State.java#L49) |

Getters sem parâmetros (incluem propriedades computadas): [getFail()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/State.java#L109) → `State`; [getOutputs()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-ahocorasick/src/main/java/org/arabidopsis/ahocorasick/State.java#L123) → `List<Object>`.

