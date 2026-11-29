# parsers-tor: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.parsers.tor.TorTcParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L30) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L35) |
| `TOR_TC_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-tor-tc-fragment") ⇒ application/x-tor-tc-fragment` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L36) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `Collections.singleton(TOR_TC_MIME)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L37) |
| `TORTC_PREFIX` (static) | `String` | scalar-or-object | `"TORTC:" ⇒ TORTC:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L38) |
| `TORTC_BUILD_FLAGS` (static) | `String` | scalar-or-object | `TORTC_PREFIX + "BUILD_FLAGS" ⇒ TORTC:BUILD_FLAGS` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L39) |
| `TORTC_PURPOSE` (static) | `String` | scalar-or-object | `TORTC_PREFIX + "PURPOSE" ⇒ TORTC:PURPOSE` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L40) |
| `TORTC_REND_QUERY` (static) | `String` | scalar-or-object | `TORTC_PREFIX + "REND_QUERY" ⇒ TORTC:REND_QUERY` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L41) |
| `TORTC_TIME_CREATED` (static) | `String` | scalar-or-object | `TORTC_PREFIX + "TIME_CREATED" ⇒ TORTC:TIME_CREATED` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L42) |
| `TORTC_SOCKS_USERNAME` (static) | `String` | scalar-or-object | `TORTC_PREFIX + "SOCKS_USERNAME" ⇒ TORTC:SOCKS_USERNAME` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L43) |
| `TORTC_SOCKS_PASSWORD` (static) | `String` | scalar-or-object | `TORTC_PREFIX + "SOCKS_PASSWORD" ⇒ TORTC:SOCKS_PASSWORD` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L44) |
| `TORTC_CIRCUIT_STATUS` (static) | `String` | scalar-or-object | `TORTC_PREFIX + "CircuitStatus" ⇒ TORTC:CircuitStatus` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L45) |
| `TORTC_CIRCUIT_ID` (static) | `String` | scalar-or-object | `TORTC_PREFIX + "CircuitId" ⇒ TORTC:CircuitId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L46) |
| `MAX_BUFFER_SIZE` (static) | `int` | scalar-or-object | `1 << 24` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L47) |
| `dateMetadatas` (static) | `List<String>` | collection | `Arrays.asList("TIME_CREATED")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L48) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L58). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parseMetadata` | `metadata.add` | `TORTC_PREFIX + varName` | `value` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L79) |
| `parse` | `metadata.add` | `TORTC:CircuitStatus` | `itemText.substring(0, nextSpace)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L101) |
| `parse` | `metadata.add` | `TORTC:CircuitId` | `circuitId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L109) |

## Testes e fixtures da família

Fixtures são listadas por caminho; não foram executadas nesta catalogação.

- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/tor/TorParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/tor/TorParserTest.java#L1)
