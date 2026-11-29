# parsers-vcard: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.parsers.vcard.VCardParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L51) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-7436203736342471550L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L53) |
| `VCARD_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.text("x-vcard") ⇒ text/x-vcard` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L55) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `Collections.singleton(VCARD_MIME)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L57) |
| `MAX_BUFFER_SIZE` (static) | `int` | scalar-or-object | `1 << 24` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L62) |
| `TEMPLATE_CFG` (static) | `Configuration` | scalar-or-object | `new Configuration(Configuration.VERSION_2_3_23)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L64) |
| `TEMPLATE` (static) | `Template` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L65) |
| `HTML_STYLE` (static) | `String` | scalar-or-object | `"<style>\n.tab {display: inline-block; border-collapse: collapse; border: 1px solid black;}\n.cel {border-colapse: colapse; border: 1px solid black; font-family: Arial, sans-serif;}\n</style>\n" ⇒ <style> .tab {display: inline-block; border-collapse: collapse; border: 1px solid black;} .cel {border-colapse: colapse; border: 1px solid black; font-family: Arial, sans-serif;} </style>` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L521) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L78). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `extractMetadata` | `metadata.add` | `userName` | `name.trim()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L126) |
| `extractMetadata` | `metadata.set` | `userBirthday` | `vcard.getBirthday().getDate()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L129) |
| `extractMetadata` | `metadata.set` | `userBirthday` | `vcard.getAnniversary().getDate()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L131) |
| `extractMetadata` | `metadata.add` | `phoneNumber` | `t.getText()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L135) |
| `extractMetadata` | `metadata.add` | `emailAddress` | `e.getValue()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L139) |
| `extractMetadata` | `metadata.add` | `userAddress` | `getAddressString(a)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L143) |
| `extractMetadata` | `metadata.add` | `userOrganization` | `o.getValues().toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L147) |
| `extractMetadata` | `metadata.add` | `userNotes` | `n.getValue()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L151) |
| `extractMetadata` | `metadata.add` | `userUrls` | `n.getValue()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L154) |
| `extractMetadata` | `metadata.set` | `thumbnailBase64` | `Base64.getEncoder().encodeToString(p.getData())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L159) |

## iped.parsers.vcard.VCardParser$HtmlGenerator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L197) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `out` | `PrintWriter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L198) |
| `inTable` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L199) |
| `inRow` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L200) |
| `inCell` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L201) |
| `propertiesParsed` | `Set<VCardProperty>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L202) |

## Testes e fixtures da família

Fixtures são listadas por caminho; não foram executadas nesta catalogação.

- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/vcard/VCardParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/vcard/VCardParserTest.java#L1)
