# parsers-python: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.parsers.python.ClassFilenameFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/JEPClassFinder.java#L400) · herda `—` · implementa `java.io.FilenameFilter`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.python.JEPClassFinder

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/JEPClassFinder.java#L65) · herda `—` · implementa `ClassEnquirer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `inst` (static) | `JEPClassFinder` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/JEPClassFinder.java#L67) |
| `packageToClassMap` | `Map<String, List<String>>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/JEPClassFinder.java#L70) |
| `packageToSubPackageMap` | `Map<String, List<String>>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/JEPClassFinder.java#L73) |

Getters sem parâmetros (incluem propriedades computadas): [getInstance()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/JEPClassFinder.java#L369) → `JEPClassFinder`.

## iped.parsers.python.PythonParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L35) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L40) |
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(PythonParser.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L42) |
| `PYTHON_PARSERS_FOLDER` (static) | `String` | scalar-or-object | `"PYTHON_PARSERS_FOLDER" ⇒ PYTHON_PARSERS_FOLDER` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L44) |
| `JEP_NOT_FOUND` (static) | `String` | scalar-or-object | `Messages.getString("PythonModule.JepNotFound")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L46) |
| `DISABLED` (static) | `String` | scalar-or-object | `Messages.getString("PythonModule.ModuleDisabled")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L47) |
| `SEE_MANUAL` (static) | `String` | scalar-or-object | `Messages.getString("PythonModule.SeeManual")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L48) |
| `jepPerThread` (static) | `Map<Long, Jep>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L50) |
| `instancetPerThread` (static) | `Set<String>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L51) |
| `mediaToParserMap` (static) | `Map<MediaType, PythonParser>` | map | `new ConcurrentHashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L52) |
| `mediaTypesToQueueOrder` (static) | `Map<MediaType, Integer>` | map | `new ConcurrentHashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L53) |
| `jepNotFoundPrinted` (static) | `AtomicBoolean` | scalar-or-object | `new AtomicBoolean()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L54) |
| `inited` (static) | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L55) |
| `scriptFile` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L57) |

Getters sem parâmetros (incluem propriedades computadas): [getMediaTypesToQueueOrder()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L148) → `Map<MediaType, Integer>`; [getJep()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L161) → `Jep`; [getNewJep()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L172) → `Jep`; [getClassName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L216) → `String`; [getInstanceName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L220) → `String`.

`getSupportedTypes` retorna: `mediaToParserMap.keySet()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/python/PythonParser.java#L158). A expressão pode depender de configuração; não é uma lista avaliada.

## Testes e fixtures da família

Fixtures são listadas por caminho; não foram executadas nesta catalogação.

- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/python/PythonParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/python/PythonParserTest.java#L1)
