# iped-app: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.app.bootstrap.Bootstrap

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/Bootstrap.java#L42) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `UI_REPORT_SYS_PROP` (static) | `String` | scalar-or-object | `"iped.ui.report" ⇒ iped.ui.report` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/Bootstrap.java#L44) |
| `SUB_PROCESS_TEMP_FOLDER` (static) | `String` | scalar-or-object | `"IpedSubProcessTempFolder: " ⇒ IpedSubProcessTempFolder:` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/Bootstrap.java#L45) |
| `separator` (static) | `String` | scalar-or-object | `SystemUtils.IS_OS_WINDOWS ? ";" : ":"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/Bootstrap.java#L47) |
| `subProcessTempFolder` (static) | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/Bootstrap.java#L49) |

Getters sem parâmetros (incluem propriedades computadas): [isToDecodeArgs()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/Bootstrap.java#L55) → `boolean`; [getMainClassName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/Bootstrap.java#L66) → `String`; [getRAMToHeapFactor()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/Bootstrap.java#L70) → `float`; [getCustomJVMArgs()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/Bootstrap.java#L231) → `List<String>`; [getCurrentJVMArgs()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/Bootstrap.java#L245) → `List<String>`; [getSystemProperties()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/Bootstrap.java#L267) → `List<String>`.

## iped.app.bootstrap.Bootstrap$<anonymous@187>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/Bootstrap.java#L187) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.bootstrap.Bootstrap$<anonymous@294>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/Bootstrap.java#L294) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.bootstrap.BootstrapUI

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/BootstrapUI.java#L6) · herda `Bootstrap` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [isToDecodeArgs()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/BootstrapUI.java#L12) → `boolean`; [getMainClassName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/BootstrapUI.java#L22) → `String`; [getRAMToHeapFactor()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/bootstrap/BootstrapUI.java#L27) → `float`.

## iped.app.config.LogConfiguration

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/LogConfiguration.java#L18) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logFile` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/LogConfiguration.java#L20) |
| `rootPath` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/LogConfiguration.java#L21) |
| `log` | `PrintStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/LogConfiguration.java#L22) |
| `out` | `PrintStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/LogConfiguration.java#L22) |
| `err` | `PrintStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/LogConfiguration.java#L22) |
| `df` | `SimpleDateFormat` | scalar-or-object | `new SimpleDateFormat("yyyy-MM-dd-HH-mm-ss")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/LogConfiguration.java#L23) |

Getters sem parâmetros (incluem propriedades computadas): [getLogFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/LogConfiguration.java#L62) → `File`; [getSanitizedUserName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/LogConfiguration.java#L136) → `String`; [getSystemOut()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/LogConfiguration.java#L140) → `PrintStream`.

## iped.app.config.XMLResultSetViewerConfiguration

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/XMLResultSetViewerConfiguration.java#L27) · herda `—` · implementa `ResultSetViewerConfiguration`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `doc` | `Document` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/XMLResultSetViewerConfiguration.java#L29) |
| `viewers` | `List<ResultSetViewer>` | collection | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/XMLResultSetViewerConfiguration.java#L30) |
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(XMLResultSetViewerConfiguration.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/XMLResultSetViewerConfiguration.java#L31) |

Getters sem parâmetros (incluem propriedades computadas): [getResultSetViewers()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/config/XMLResultSetViewerConfiguration.java#L42) → `List<ResultSetViewer>`.

## iped.app.graph.AddNodeWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AddNodeWorker.java#L15) · herda `SwingWorker<Void, Node>` · implementa `NodeQueryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AddNodeWorker.java#L17) |
| `ids` | `Collection<Long>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AddNodeWorker.java#L19) |
| `added` | `Collection<String>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AddNodeWorker.java#L20) |
| `nodes` | `Collection<Node>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AddNodeWorker.java#L21) |
| `found` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AddNodeWorker.java#L22) |

Getters sem parâmetros (incluem propriedades computadas): [getAddedNodes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AddNodeWorker.java#L30) → `Collection<Node>`.

## iped.app.graph.AddRelationshipWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AddRelationshipWorker.java#L16) · herda `SwingWorker<Void, Void>` · implementa `EdgeQueryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AddRelationshipWorker.java#L21) |
| `ids` | `Collection<Long>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AddRelationshipWorker.java#L22) |
| `newEdges` | `Collection<Edge>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AddRelationshipWorker.java#L23) |
| `found` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AddRelationshipWorker.java#L24) |

## iped.app.graph.AdvancedSearchDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L55) · herda `JDialog` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `6125670943354716824L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L57) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L59) |
| `dataModel` | `AdvancedSearchDataModel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L61) |
| `queryTextArea` | `JTextArea` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L63) |
| `resultsTable` | `JTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L65) |
| `statusLabel` | `JLabel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L67) |
| `open` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L69) |
| `addButton` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L71) |
| `currentWorker` | `SwingWorker<?, ?>` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L73) |

Getters sem parâmetros (incluem propriedades computadas): [isOpen()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L188) → `boolean`.

## iped.app.graph.AdvancedSearchDialog$AddToGraphAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L380) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `3964279252827602007L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L382) |

## iped.app.graph.AdvancedSearchDialog$AddToGraphAction$<anonymous@419>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L419) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.AdvancedSearchDialog$AdvancedSearchDataModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L439) · herda `AbstractTableModel` · implementa `FreeQueryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-1790129675219773709L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L441) |
| `columns` | `List<String>` | collection | `Collections.emptyList()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L443) |
| `results` | `List<Object[]>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L445) |

Getters sem parâmetros (incluem propriedades computadas): [getRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L447) → `int`; [getColumnCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L452) → `int`.

## iped.app.graph.AdvancedSearchDialog$AdvancedSearchWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L344) · herda `SwingWorker<Void, Void>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `query` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L346) |
| `start` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L347) |
| `end` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L348) |

## iped.app.graph.AdvancedSearchDialog$CancelAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L198) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `8868786294434591213L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L200) |

## iped.app.graph.AdvancedSearchDialog$ExecuteAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L209) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `8093130024947391899L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L211) |

## iped.app.graph.AdvancedSearchDialog$ExportQueryAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L223) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-6089668817373131233L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L225) |

## iped.app.graph.AdvancedSearchDialog$ExportQueryWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L246) · herda `SwingWorker<Void, Void>` · implementa `FreeQueryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `query` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L248) |
| `output` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L249) |
| `out` | `Writer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L251) |
| `columns` | `List<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AdvancedSearchDialog.java#L253) |

## iped.app.graph.AppGraphAnalytics

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L66) · herda `JPanel` · implementa `ClearFilterListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(AppGraphAnalytics.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L68) |
| `serialVersionUID` (static) | `long` | scalar-or-object | `1882865120277226931L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L70) |
| `graphModel` | `GraphModel` | scalar-or-object | `new GraphModel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L72) |
| `graph` | `Graph` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L73) |
| `graphPane` | `GraphPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L74) |
| `nodePopup` | `NodePopup` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L75) |
| `stagePopup` | `StagePopup` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L76) |
| `graphStatusBar` | `GraphStatusBar` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L77) |
| `toolBar` | `GraphToolBar` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L78) |
| `databaseLoaded` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L80) |
| `contextMenuNodeId` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L82) |
| `sidePanel` | `GraphSidePanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L84) |

Getters sem parâmetros (incluem propriedades computadas): [getNumSelected()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L264) → `int`; [getHoveredNode()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L268) → `Node`; [isDatabaseLoaded()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L426) → `boolean`; [getContextMenuNodeId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L947) → `String`; [getGraphModel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L966) → `GraphModel`.

## iped.app.graph.AppGraphAnalytics$<anonymous@135>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L135) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L137) |

## iped.app.graph.AppGraphAnalytics$AddEvidenceFileWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L471) · herda `ExpandNodeWorker` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ids` | `String[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L473) |
| `found` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L474) |

## iped.app.graph.AppGraphAnalytics$AppEdgeListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L309) · herda `—` · implementa `EdgeListener`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.AppGraphAnalytics$AppNodeListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L346) · herda `NodeAdapter` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.AppGraphAnalytics$AppStageListerner

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L272) · herda `StageAdapter` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.AppGraphAnalytics$ExpandConfigurationNodeWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L513) · herda `ExpandNodeWorker` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `labelsOrTypes` | `Collection<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L515) |
| `nodeId` | `Long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L516) |
| `isEdge` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L517) |
| `maxNodes` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L518) |

## iped.app.graph.AppGraphAnalytics$ExpandNodeWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L558) · herda `SwingWorker<Void, Node>` · implementa `NodeEdgeQueryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `nodes` | `Collection<Node>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L560) |
| `currentNode` | `Node` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L561) |
| `currentDegree` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L562) |
| `maxNeighbours` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L563) |
| `newNodes` | `Collection<Node>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L565) |
| `newEdges` | `Collection<Edge>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L566) |

## iped.app.graph.AppGraphAnalytics$FindConnectionsWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L637) · herda `SwingWorker<Void, Edge>` · implementa `EdgeQueryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ids` | `Set<Long>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L639) |
| `newEdges` | `Collection<Edge>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L640) |

## iped.app.graph.AppGraphAnalytics$FindPathsWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L680) · herda `SwingWorker<Void, Node>` · implementa `PathQueryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `nodes` | `Set<Node>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L682) |
| `currentSource` | `Node` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L684) |
| `currentTarget` | `Node` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L685) |
| `leftmost` | `Node` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L687) |
| `degreeMap` | `Map<String, Integer>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L689) |
| `newlyAdded` | `Set<String>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L690) |
| `newNodes` | `Collection<Node>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L692) |
| `newEdges` | `Collection<Edge>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L693) |

## iped.app.graph.AppGraphAnalytics$ShowMoreConnectedNode

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L430) · herda `SwingWorker<Void, Void>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `MAX_NEIGHBOURS` (static) | `int` | scalar-or-object | `ExpandConfigurationDialog.MAX_NEIGHBOURS` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L432) |
| `ids` | `List<Long>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/AppGraphAnalytics.java#L433) |

## iped.app.graph.ApplyGraphLayoutAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ApplyGraphLayoutAction.java#L9) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-14285627889421635L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ApplyGraphLayoutAction.java#L11) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ApplyGraphLayoutAction.java#L13) |
| `layout` | `HistoryEnabledLayout` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ApplyGraphLayoutAction.java#L14) |

## iped.app.graph.CheckboxListCellRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CheckboxListCellRenderer.java#L13) · herda `JCheckBox` · implementa `ListCellRenderer<CheckboxListItem>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-3554445949058733191L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CheckboxListCellRenderer.java#L15) |

## iped.app.graph.CheckboxListCellRenderer$CheckboxListItem

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CheckboxListCellRenderer.java#L47) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `id` | `Object` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CheckboxListCellRenderer.java#L49) |
| `label` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CheckboxListCellRenderer.java#L50) |
| `selected` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CheckboxListCellRenderer.java#L51) |

Getters sem parâmetros (incluem propriedades computadas): [getLabel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CheckboxListCellRenderer.java#L76) → `String`; [isSelected()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CheckboxListCellRenderer.java#L84) → `boolean`; [getId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CheckboxListCellRenderer.java#L92) → `Object`.

## iped.app.graph.CheckboxListCellRenderer$CheckboxSelectionMouseAdapter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CheckboxListCellRenderer.java#L33) · herda `MouseAdapter` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.CloseDialogAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CloseDialogAction.java#L8) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `2152169482166949002L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CloseDialogAction.java#L10) |
| `dialog` | `JDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CloseDialogAction.java#L12) |

## iped.app.graph.CompositeDelegateTableModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CompositeDelegateTableModel.java#L10) · herda `AbstractTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CompositeDelegateTableModel.java#L12) |
| `models` | `List<AbstractTableModel>` | collection | `new ArrayList<AbstractTableModel>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CompositeDelegateTableModel.java#L14) |
| `currentSource` | `AbstractTableModel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CompositeDelegateTableModel.java#L16) |

Getters sem parâmetros (incluem propriedades computadas): [getRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CompositeDelegateTableModel.java#L26) → `int`; [getColumnCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CompositeDelegateTableModel.java#L34) → `int`; [getCurrentSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/CompositeDelegateTableModel.java#L113) → `AbstractTableModel`.

## iped.app.graph.ConnectSelectedAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ConnectSelectedAction.java#L7) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `3030773521363551714L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ConnectSelectedAction.java#L9) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ConnectSelectedAction.java#L11) |

## iped.app.graph.EdgeFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L204) · herda `—` · implementa `IResultSetFilter`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `selectedEdges` | `Set<Edge>` | collection | `new HashSet()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L205) |
| `selectedEdgesIds` | `Set<IItemId>` | collection | `new HashSet()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L206) |
| `name` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L207) |
| `graph` | `Graph` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L208) |

## iped.app.graph.EntitySearchDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L41) · herda `JDialog` · implementa `KeyListener, MouseListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-1298461480306818611L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L43) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L45) |
| `searchField` | `JTextField` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L47) |
| `searchButton` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L48) |
| `table` | `JTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L49) |
| `dataModel` | `GraphSearchDataModel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L50) |

## iped.app.graph.EntitySearchDialog$AddAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L176) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-7914177162481965540L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L178) |

## iped.app.graph.EntitySearchDialog$GraphSearchDataModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L205) · herda `AbstractTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `4510338269383438230L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L207) |
| `headers` | `String[]` | array | `new String[]{Messages.getString("GraphAnalysis.Id"), Messages.getString("GraphAnalysis.Type"), Messages.getString("GraphAnalysis.Property"), Messages.getString("GraphAnalysis.Value")}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L209) |
| `results` | `List<Object[]>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L213) |

Getters sem parâmetros (incluem propriedades computadas): [getRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L215) → `int`; [getColumnCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L224) → `int`.

## iped.app.graph.EntitySearchDialog$GraphSearchWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L129) · herda `SwingWorker<Void, Void>` · implementa `NodeQueryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `text` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L131) |

## iped.app.graph.EntitySearchDialog$SearchAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L194) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `8261799049294542965L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/EntitySearchDialog.java#L196) |

## iped.app.graph.ExpandConfigurationAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationAction.java#L9) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `6277963012519118927L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationAction.java#L11) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationAction.java#L13) |

## iped.app.graph.ExpandConfigurationDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L41) · herda `JDialog` · implementa `MouseListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-4634318483160759620L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L43) |
| `MAX_NEIGHBOURS` (static) | `int` | scalar-or-object | `20` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L45) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L47) |
| `dataModel` | `ExpandConfigurationTableModel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L49) |
| `table` | `JTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L51) |
| `nodes` | `JRadioButton` | scalar-or-object | `new JRadioButton(new RadioAction())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L53) |
| `edges` | `JRadioButton` | scalar-or-object | `new JRadioButton(new RadioAction())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L54) |
| `radioGroup` | `ButtonGroup` | scalar-or-object | `new ButtonGroup()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L55) |
| `topXLabel` | `JLabel` | scalar-or-object | `new JLabel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L57) |
| `topXNodes` | `JTextField` | scalar-or-object | `new JTextField()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L58) |
| `expandButton` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L59) |

## iped.app.graph.ExpandConfigurationDialog$CancelAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L196) · herda `AbstractAction` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-1931529363924950702L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L198) |

## iped.app.graph.ExpandConfigurationDialog$ExpandAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L172) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `6908833600236751589L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L174) |

## iped.app.graph.ExpandConfigurationDialog$ExpandConfigurationTableModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L236) · herda `AbstractTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1058750719066442600L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L238) |
| `headers` | `String[]` | array | `new String[]{Messages.getString("GraphAnalysis.Type"), Messages.getString("GraphAnalysis.Quantity")}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L240) |
| `data` | `List<Object[]>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L243) |

Getters sem parâmetros (incluem propriedades computadas): [getRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L245) → `int`; [getColumnCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L250) → `int`.

## iped.app.graph.ExpandConfigurationDialog$ExpandConfigurationWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L207) · herda `SwingWorker<Void, Void>` · implementa `ConnectionQueryListener`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.ExpandConfigurationDialog$RadioAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L161) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandConfigurationDialog.java#L163) |

## iped.app.graph.ExpandSelectedAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandSelectedAction.java#L7) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `5212774496202831315L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandSelectedAction.java#L9) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExpandSelectedAction.java#L11) |

## iped.app.graph.ExportImageAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportImageAction.java#L10) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `7077031453212253610L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportImageAction.java#L12) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportImageAction.java#L14) |

## iped.app.graph.ExportLinksAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksAction.java#L14) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-7078936612400643960L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksAction.java#L16) |
| `model` | `GraphModel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksAction.java#L18) |
| `dialog` | `ExportLinksDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksAction.java#L19) |

## iped.app.graph.ExportLinksDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksDialog.java#L39) · herda `JDialog` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-2822033056249324729L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksDialog.java#L41) |
| `originListModel` | `DefaultListModel<CheckboxListItem>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksDialog.java#L43) |
| `destinyListModel` | `DefaultListModel<CheckboxListItem>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksDialog.java#L44) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksDialog.java#L46) |
| `TYPE_LIST_DIM` (static) | `Dimension` | scalar-or-object | `new Dimension(120, 150)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksDialog.java#L48) |
| `spinner` | `JSpinner` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksDialog.java#L50) |

Getters sem parâmetros (incluem propriedades computadas): [getNumOfLinks()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksDialog.java#L195) → `int`.

## iped.app.graph.ExportLinksDialog$LoadLabelsWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksDialog.java#L229) · herda `SwingWorker<Void, Void>` · implementa `LabelQueryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `labels` | `List<String>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksDialog.java#L231) |

## iped.app.graph.ExportLinksWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksWorker.java#L26) · herda `SwingWorker<Void, Void>` · implementa `LinkQueryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ExportLinksWorker.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksWorker.java#L28) |
| `model` | `GraphModel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksWorker.java#L30) |
| `dialog` | `ExportLinksDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksWorker.java#L31) |
| `output` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksWorker.java#L32) |
| `query` | `ExportLinksQuery` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksWorker.java#L33) |
| `out` | `Writer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksWorker.java#L35) |

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `linkFound` | `writeNode` | `node1` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksWorker.java#L49) |
| `linkFound` | `writeNode` | `node2` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ExportLinksWorker.java#L51) |

## iped.app.graph.FilterSelectedEdges

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L29) · herda `—` · implementa `IResultSetFilterer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `INSTANCE` (static) | `FilterSelectedEdges` | scalar-or-object | `new FilterSelectedEdges()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L31) |
| `selectedEdges` | `Set<Edge>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L33) |
| `graph` | `Graph` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L35) |

Getters sem parâmetros (incluem propriedades computadas): [getInstance()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L40) → `FilterSelectedEdges`; [getItemIdsOfSelectedEdges()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L142) → `Set<IItemId>`; [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L162) → `List`; [getFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L172) → `IFilter`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L184) → `boolean`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FilterSelectedEdges.java#L189) → `boolean`.

## iped.app.graph.FindPathsAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FindPathsAction.java#L7) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `3030773521363551714L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FindPathsAction.java#L9) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FindPathsAction.java#L11) |

## iped.app.graph.FitToScreenAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FitToScreenAction.java#L7) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `4159693274203606454L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FitToScreenAction.java#L9) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/FitToScreenAction.java#L11) |

## iped.app.graph.GraphElements

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphElements.java#L9) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `nodes` | `Set<Node>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphElements.java#L11) |
| `edges` | `Set<Edge>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphElements.java#L12) |
| `nodeIds` | `Set<String>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphElements.java#L13) |
| `edgeIds` | `Set<String>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphElements.java#L14) |

Getters sem parâmetros (incluem propriedades computadas): [getNodes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphElements.java#L34) → `Set<Node>`; [getEdges()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphElements.java#L38) → `Set<Edge>`; [getNodeIds()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphElements.java#L42) → `Set<String>`; [getEdgeIds()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphElements.java#L46) → `Set<String>`.

## iped.app.graph.GraphModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphModel.java#L22) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `angleInRadians` | `double` | scalar-or-object | `Math.PI / 8.0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphModel.java#L24) |
| `distanceMultiplier` | `double` | scalar-or-object | `3.0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphModel.java#L25) |
| `distanceStep` | `double` | scalar-or-object | `0.2` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphModel.java#L26) |
| `angleStep` | `double` | scalar-or-object | `Math.PI / 32.0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphModel.java#L27) |
| `knownTypes` | `List<String>` | collection | `Arrays.asList(GraphConfiguration.DOCUMENT_LABEL, GraphConfiguration.PERSON_LABEL, GraphConfiguration.ORGANIZATION_LABEL, GraphConfiguration.CAR_LABEL, GraphConfiguration.EMAIL_LABEL, GraphConfiguration.PHONE_LABEL, GraphConfiguration.DATASOURCE_LABEL, GraphConfiguration.CONTACT_GROUP_LABEL)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphModel.java#L29) |

## iped.app.graph.GraphSidePanel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L31) · herda `JPanel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-4029945712353617544L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L33) |
| `containerPanel` | `JPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L35) |
| `nodePropertiesDataModel` | `NodePropertiesDataModel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L37) |
| `propertiesTable` | `JTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L38) |
| `uiBuilt` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L40) |
| `propertiesScrollPane` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L42) |
| `graphPreviewPane` | `GraphPreviewPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L44) |

Getters sem parâmetros (incluem propriedades computadas): [getGraphPreviewPane()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L192) → `GraphPreviewPane`.

## iped.app.graph.GraphSidePanel$LoadNodeWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L90) · herda `SwingWorker<Void, Void>` · implementa `NodeQueryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `id` | `Long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L92) |

## iped.app.graph.GraphSidePanel$NodePropertiesDataModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L122) · herda `AbstractTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `8799136971764084675L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L124) |
| `headers` | `String[]` | array | `new String[]{Messages.getString("GraphAnalysis.Property"), Messages.getString("GraphAnalysis.Value")}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L126) |
| `results` | `List<Object[]>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L129) |

Getters sem parâmetros (incluem propriedades computadas): [getRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L131) → `int`; [getColumnCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphSidePanel.java#L136) → `int`.

## iped.app.graph.GraphStatusBar

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphStatusBar.java#L11) · herda `JPanel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-3433655120498837041L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphStatusBar.java#L13) |
| `statusLabel` | `JLabel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphStatusBar.java#L15) |
| `progressBar` | `JProgressBar` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphStatusBar.java#L16) |

## iped.app.graph.GraphToolBar

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphToolBar.java#L20) · herda `JToolBar` · implementa `GraphHistoryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-3959510439988621678L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphToolBar.java#L22) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphToolBar.java#L24) |
| `undoBtn` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphToolBar.java#L26) |
| `redoBtn` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphToolBar.java#L27) |
| `buttons` | `List<JButton>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphToolBar.java#L29) |

## iped.app.graph.GraphVizIpedResolver

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphVizIpedResolver.java#L15) · herda `—` · implementa `GraphVizResolver`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [isWindows()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphVizIpedResolver.java#L29) → `boolean`.

## iped.app.graph.GraphVizLayoutUniqueEdges

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/GraphVizLayoutUniqueEdges.java#L18) · herda `GraphVizLayout` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.LoadGraphDatabaseWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/LoadGraphDatabaseWorker.java#L29) · herda `SwingWorker<Void, Void>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/LoadGraphDatabaseWorker.java#L31) |
| `loaded` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/LoadGraphDatabaseWorker.java#L32) |

## iped.app.graph.LoadGraphDatabaseWorker$ImportWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/LoadGraphDatabaseWorker.java#L100) · herda `CancelableWorker<Boolean, Void>` · implementa `ImportListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `cases` | `List<IPEDSource>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/LoadGraphDatabaseWorker.java#L102) |
| `graphHome` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/LoadGraphDatabaseWorker.java#L103) |
| `progress` | `ProgressDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/LoadGraphDatabaseWorker.java#L104) |

## iped.app.graph.NodePopup

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/NodePopup.java#L12) · herda `JPopupMenu` · implementa `PopupMenuListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1421878293257791515L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/NodePopup.java#L14) |
| `expandItem` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/NodePopup.java#L16) |
| `expandConfigurationItem` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/NodePopup.java#L17) |
| `connectItem` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/NodePopup.java#L18) |
| `findPathsItem` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/NodePopup.java#L19) |
| `removeItem` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/NodePopup.java#L20) |
| `showItem` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/NodePopup.java#L21) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/NodePopup.java#L23) |

## iped.app.graph.OpenAdvancedSearchAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/OpenAdvancedSearchAction.java#L7) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-2869124354296262534L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/OpenAdvancedSearchAction.java#L9) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/OpenAdvancedSearchAction.java#L11) |
| `dialog` | `AdvancedSearchDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/OpenAdvancedSearchAction.java#L12) |

## iped.app.graph.OpenEntitySearchAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/OpenEntitySearchAction.java#L7) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `3717744757010120211L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/OpenEntitySearchAction.java#L9) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/OpenEntitySearchAction.java#L11) |

## iped.app.graph.OpenExportLinkAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/OpenExportLinkAction.java#L7) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-2484826492967842455L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/OpenExportLinkAction.java#L9) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/OpenExportLinkAction.java#L11) |

## iped.app.graph.OpenSearchLinksAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/OpenSearchLinksAction.java#L7) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-902980467370504606L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/OpenSearchLinksAction.java#L9) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/OpenSearchLinksAction.java#L11) |

## iped.app.graph.RedoAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/RedoAction.java#L7) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `5853095468097097009L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/RedoAction.java#L9) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/RedoAction.java#L11) |

## iped.app.graph.RemoveSelectedAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/RemoveSelectedAction.java#L7) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-150299378093154838L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/RemoveSelectedAction.java#L9) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/RemoveSelectedAction.java#L11) |

## iped.app.graph.SearchLinksAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksAction.java#L8) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-3665104461462266295L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksAction.java#L10) |
| `dialog` | `SearchLinksDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksAction.java#L12) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksAction.java#L13) |

## iped.app.graph.SearchLinksDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksDialog.java#L46) · herda `JDialog` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `2974900704370821332L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksDialog.java#L48) |
| `DATASOURCES_LIST_DIM` (static) | `Dimension` | scalar-or-object | `new Dimension(180, 100)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksDialog.java#L50) |
| `SEARCHS_DIM` (static) | `Dimension` | scalar-or-object | `new Dimension(180, 20)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksDialog.java#L51) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksDialog.java#L53) |
| `originListModel` | `DefaultListModel<CheckboxListItem>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksDialog.java#L55) |
| `destinyListModel` | `DefaultListModel<CheckboxListItem>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksDialog.java#L56) |
| `queriesCheckBoxes` | `Map<String, JCheckBox>` | map | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksDialog.java#L58) |

Getters sem parâmetros (incluem propriedades computadas): [getQueries()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksDialog.java#L197) → `List<String>`; [getOrigin()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksDialog.java#L207) → `List<String>`; [getDestiny()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksDialog.java#L211) → `List<String>`.

## iped.app.graph.SearchLinksDialog$LoadDatasourcesWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksDialog.java#L226) · herda `SwingWorker<Void, Void>` · implementa `NodeQueryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ids` | `List<String>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksDialog.java#L228) |
| `labels` | `List<String>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksDialog.java#L229) |

## iped.app.graph.SearchLinksWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L27) · herda `SwingWorker<Void, Void>` · implementa `PathQueryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(SearchLinksWorker.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L29) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L31) |
| `origin` | `List<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L33) |
| `destiny` | `List<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L34) |
| `queries` | `List<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L35) |
| `graphElements` | `GraphElements` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L37) |
| `done` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L38) |
| `total` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L39) |
| `found` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L40) |

## iped.app.graph.SearchLinksWorker$SearchLinkRunnable

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L116) · herda `—` · implementa `Runnable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `listener` | `SearchLinksWorker` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L118) |
| `queryName` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L119) |
| `start` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L120) |
| `end` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SearchLinksWorker.java#L121) |

## iped.app.graph.SelectAllAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SelectAllAction.java#L7) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `8392537332595502692L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SelectAllAction.java#L9) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/SelectAllAction.java#L11) |

## iped.app.graph.ShowEvidenceAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ShowEvidenceAction.java#L7) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `5800382694596829060L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ShowEvidenceAction.java#L9) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ShowEvidenceAction.java#L11) |

## iped.app.graph.ShowEvidenceNodeWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ShowEvidenceNodeWorker.java#L15) · herda `SwingWorker<Void, Void>` · implementa `NodeQueryListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ShowEvidenceNodeWorker.java#L17) |
| `id` | `Long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ShowEvidenceNodeWorker.java#L18) |
| `evidenceId` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/ShowEvidenceNodeWorker.java#L19) |

## iped.app.graph.StagePopup

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/StagePopup.java#L8) · herda `JPopupMenu` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1421878293257791515L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/StagePopup.java#L10) |
| `selectAll` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/StagePopup.java#L12) |

## iped.app.graph.UndoAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/UndoAction.java#L7) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-9015593406903569725L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/UndoAction.java#L9) |
| `app` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/UndoAction.java#L11) |

## iped.app.graph.renderers.CarNodeRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/renderers/CarNodeRenderer.java#L19) · herda `ShapeNodeRenderer` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.renderers.CompanyNodeRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/renderers/CompanyNodeRenderer.java#L17) · herda `ShapeNodeRenderer` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.renderers.DocumentNodeRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/renderers/DocumentNodeRenderer.java#L17) · herda `ShapeNodeRenderer` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.renderers.EmailNodeRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/renderers/EmailNodeRenderer.java#L17) · herda `ShapeNodeRenderer` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.renderers.MoneyBagNodeRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/renderers/MoneyBagNodeRenderer.java#L22) · herda `ShapeNodeRenderer` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.renderers.MoneyTransferNodeRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/renderers/MoneyTransferNodeRenderer.java#L23) · herda `ShapeNodeRenderer` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.renderers.PeopleNodeRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/renderers/PeopleNodeRenderer.java#L17) · herda `ShapeNodeRenderer` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.renderers.PersonNodeRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/renderers/PersonNodeRenderer.java#L17) · herda `ShapeNodeRenderer` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.graph.renderers.PhoneNodeRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/graph/renderers/PhoneNodeRenderer.java#L19) · herda `ShapeNodeRenderer` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.metadata.CountComparator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/CountComparator.java#L5) · herda `—` · implementa `Comparator<ValueCount>`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.metadata.LookupOrd

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/LookupOrd.java#L5) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `isCategory` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/LookupOrd.java#L6) |

Getters sem parâmetros (incluem propriedades computadas): [isCategory()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/LookupOrd.java#L10) → `boolean`.

## iped.app.metadata.LookupOrdSDV

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L737) · herda `LookupOrd` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `sdv` | `SortedDocValues` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L739) |

## iped.app.metadata.LookupOrdSSDV

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L755) · herda `LookupOrd` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ssdv` | `SortedSetDocValues` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L757) |

## iped.app.metadata.MetadataSearch

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L30) · herda `MetadataSearchable` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `EVENT_SEPARATOR` (static) | `String` | scalar-or-object | `Pattern.quote(IndexItem.EVENT_SEPARATOR)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L31) |
| `RANGE_SEPARATOR` (static) | `String` | scalar-or-object | `Messages.getString("MetadataPanel.RangeSeparator")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L32) |
| `MONEY_FIELD` (static) | `String` | scalar-or-object | `RegexTask.REGEX_PREFIX + "MONEY" ⇒ Regex:MONEY` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L33) |
| `logScale` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L35) |
| `noRanges` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L36) |
| `logScaleBins` (static) | `int` | scalar-or-object | `40` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L43) |
| `logScaleHalf` (static) | `int` | scalar-or-object | `20` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L44) |
| `min` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L46) |
| `max` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L46) |
| `interval` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L46) |
| `actualMin` | `long[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L47) |
| `actualMax` | `long[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L47) |
| `linearScaleBins` (static) | `int` | scalar-or-object | `10` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L50) |
| `ipedResult` | `IMultiSearchResult` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L52) |

Getters sem parâmetros (incluem propriedades computadas): [isCategory()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L719) → `boolean`; [getDocValuesSet()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearch.java#L723) → `SortedSetDocValues`.

## iped.app.metadata.MetadataSearchable

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearchable.java#L17) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `numValues` | `NumericDocValues` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearchable.java#L18) |
| `numValuesSet` | `SortedNumericDocValues` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearchable.java#L19) |
| `docValues` | `SortedDocValues` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearchable.java#L20) |
| `docValuesSet` | `SortedSetDocValues` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearchable.java#L21) |
| `eventDocValuesSet` | `SortedSetDocValues` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearchable.java#L22) |
| `eventSetToOrdsCache` | `HashMap<String, long[]>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearchable.java#L23) |
| `reader` (static) | `LeafReader` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearchable.java#L25) |
| `isCategory` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearchable.java#L27) |

Getters sem parâmetros (incluem propriedades computadas): [isSingleValuedField()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MetadataSearchable.java#L51) → `boolean`.

## iped.app.metadata.MoneyCount

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MoneyCount.java#L6) · herda `ValueCount` · implementa `Comparable<MoneyCount>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `pattern` (static) | `Pattern` | scalar-or-object | `Pattern.compile("[\\$\\s\\.\\,]")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MoneyCount.java#L8) |
| `money` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/MoneyCount.java#L10) |

## iped.app.metadata.RangeCount

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/RangeCount.java#L7) · herda `ValueCount` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `start` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/RangeCount.java#L8) |
| `end` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/RangeCount.java#L8) |

Getters sem parâmetros (incluem propriedades computadas): [getVal()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/RangeCount.java#L27) → `String`; [getStart()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/RangeCount.java#L41) → `double`; [getEnd()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/RangeCount.java#L45) → `double`; [hashCode()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/RangeCount.java#L60) → `int`.

## iped.app.metadata.SingleValueCount

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/SingleValueCount.java#L7) · herda `ValueCount` · implementa `Comparable<SingleValueCount>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `value` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/SingleValueCount.java#L8) |

Getters sem parâmetros (incluem propriedades computadas): [getVal()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/SingleValueCount.java#L26) → `String`.

## iped.app.metadata.ValueCount

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCount.java#L9) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `lo` | `LookupOrd` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCount.java#L10) |
| `ord` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCount.java#L11) |
| `count` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCount.java#L11) |
| `cachedStringValue` | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCount.java#L12) |

Getters sem parâmetros (incluem propriedades computadas): [getVal()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCount.java#L20) → `String`; [getCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCount.java#L44) → `int`; [hashCode()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCount.java#L53) → `int`; [getOrd()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCount.java#L58) → `int`.

## iped.app.metadata.ValueCountQueryFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCountQueryFilter.java#L14) · herda `—` · implementa `IQueryFilter`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `queryStr` | `StringBuffer` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCountQueryFilter.java#L15) |
| `name` | `StringBuffer` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCountQueryFilter.java#L16) |
| `values` | `Set<ValueCount>` | collection | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCountQueryFilter.java#L17) |
| `filterField` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCountQueryFilter.java#L18) |
| `query` | `Query` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCountQueryFilter.java#L19) |

Getters sem parâmetros (incluem propriedades computadas): [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/metadata/ValueCountQueryFilter.java#L51) → `Query`.

## iped.app.processing.CmdLineArgsImpl

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L44) · herda `—` · implementa `CmdLineArgs`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `datasources` | `List<File>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L53) |
| `dname` | `List<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L58) |
| `outputDir` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L61) |
| `evidenceToRemove` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L64) |
| `keywords` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L67) |
| `ocr` | `List<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L71) |
| `logFile` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L74) |
| `asap` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L77) |
| `nocontent` | `List<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L80) |
| `timezone` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L83) |
| `blocksize` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L87) |
| `passwords` | `List<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L90) |
| `profile` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L93) |
| `addowner` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L97) |
| `appendIndex` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L100) |
| `isContinue` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L103) |
| `restart` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L106) |
| `nogui` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L109) |
| `nologfile` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L112) |
| `nopstattachs` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L115) |
| `noLinkedItemsOption` (static) | `String` | scalar-or-object | `"--nolinkeditems" ⇒ --nolinkeditems` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L118) |
| `noLinkedItems` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L119) |
| `portable` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L122) |
| `downloadInternetData` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L125) |
| `splashMessage` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L128) |
| `help` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L131) |
| `extraParams` | `Map<String, String>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L134) |
| `allArgs` | `List<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L137) |
| `evidenceNames` | `HashSet<String>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L139) |

Getters sem parâmetros (incluem propriedades computadas): [isDownloadInternetData()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L141) → `boolean`; [getDatasources()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L146) → `List<File>`; [getDname()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L151) → `List<String>`; [getOutputDir()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L156) → `File`; [getKeywords()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L161) → `File`; [getOcr()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L166) → `List<String>`; [getLogFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L171) → `File`; [getAsap()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L176) → `File`; [getNocontent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L181) → `List<String>`; [getTimezone()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L186) → `String`; [getBlocksize()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L191) → `int`; [getPasswords()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L196) → `List<String>`; [getProfile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L201) → `String`; [isAddowner()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L206) → `boolean`; [isAppendIndex()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L211) → `boolean`; [isContinue()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L216) → `boolean`; [isRestart()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L221) → `boolean`; [isNogui()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L226) → `boolean`; [isNologfile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L231) → `boolean`; [isNopstattachs()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L236) → `boolean`; [isNoLinkedItems()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L241) → `boolean`; [isPortable()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L246) → `boolean`; [getSplashMessage()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L251) → `String`; [isHelp()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L256) → `boolean`; [getExtraParams()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L261) → `Map<String, String>`; [getEvidenceToRemove()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L266) → `String`.

## iped.app.processing.CmdLineArgsImpl$DatasourceExistsValidator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L314) · herda `—` · implementa `IParameterValidator`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.processing.CmdLineArgsImpl$FileExistsValidator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L304) · herda `—` · implementa `IParameterValidator`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.processing.CmdLineArgsImpl$NoSplitter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/CmdLineArgsImpl.java#L46) · herda `—` · implementa `IParameterSplitter`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.processing.Main

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L52) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L54) |
| `rootPath` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L56) |
| `configPath` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L56) |
| `keywords` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L57) |
| `dataSource` | `List<File>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L58) |
| `output` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L59) |
| `isReportingFromCaseDir` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L60) |
| `logFile` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L61) |
| `logConfiguration` | `LogConfiguration` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L62) |
| `cmdLineParams` | `CmdLineArgsImpl` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L63) |
| `startUpControlClient` | `StartUpControlClient` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L65) |
| `manager` | `Manager` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L67) |
| `success` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L69) |
| `lastInstance` (static) | `Main` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L74) |

Getters sem parâmetros (incluem propriedades computadas): [getRootPath()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L91) → `String`; [getLogFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L95) → `File`; [getCmdLineArgs()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L107) → `CmdLineArgsImpl`; [getConfigPath()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L111) → `String`; [getInstance()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L147) → `Main`.

## iped.app.processing.Main$<anonymous@247>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L247) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.processing.Main$<anonymous@269>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L269) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.processing.Main$<anonymous@287>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/Main.java#L287) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.processing.ui.ProgressConsole

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressConsole.java#L18) · herda `—` · implementa `PropertyChangeListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LogManager.getLogger(ProgressConsole.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressConsole.java#L20) |
| `LOG_ITEMS_INTERVAL_MILLIS` (static) | `int` | scalar-or-object | `60000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressConsole.java#L22) |
| `MSG` | `Level` | scalar-or-object | `Level.getLevel("MSG")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressConsole.java#L24) |
| `discoverEnded` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressConsole.java#L26) |
| `workers` | `Worker[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressConsole.java#L27) |
| `lastTime` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressConsole.java#L28) |
| `processingStart` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressConsole.java#L29) |
| `sizeFormat` | `NumberFormat` | scalar-or-object | `LocalizedFormat.getNumberInstance()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressConsole.java#L30) |

## iped.app.processing.ui.ProgressFrame

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L78) · herda `JFrame` · implementa `PropertyChangeListener, ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `MAX_PROGRESS_BAR` (static) | `int` | scalar-or-object | `10000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L80) |
| `serialVersionUID` (static) | `long` | scalar-or-object | `-1130342847618772236L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L81) |
| `progressBar` | `JProgressBar` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L82) |
| `pause` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L83) |
| `openApp` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L83) |
| `tasks` | `JLabel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L84) |
| `itens` | `JLabel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L84) |
| `stats` | `JLabel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L84) |
| `parsers` | `JLabel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L84) |
| `prevVolume` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L85) |
| `discoverEnded` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L86) |
| `rate` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L87) |
| `instantRate` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L87) |
| `secsToEnd` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L88) |
| `processingStart` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L89) |
| `workers` | `Worker[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L90) |
| `lastWorkerTaskItemId` | `String[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L91) |
| `lastWorkerTime` | `long[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L92) |
| `nf` (static) | `NumberFormat` | scalar-or-object | `LocalizedFormat.getNumberInstance()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L93) |
| `pct` (static) | `DecimalFormat` | scalar-or-object | `LocalizedFormat.getDecimalInstance("0.0%")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L94) |
| `paused` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L95) |
| `decodingDir` | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L96) |
| `physicalMemory` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L97) |
| `timesPerParser` (static) | `Map<String, Long>` | map | `new TreeMap<String, Long>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L98) |

Getters sem parâmetros (incluem propriedades computadas): [getItemList()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L289) → `String`; [getTaskTimes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L354) → `String`; [getParserTimes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L395) → `String`; [getStats()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L424) → `String`.

## iped.app.processing.ui.ProgressFrame$<anonymous@192>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L192) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.processing.ui.ProgressFrame$Align

`ENUM` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L735) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LEFT` (enum) (static) | `Align` | scalar-or-object | `new Align()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L736) |
| `CENTER` (enum) (static) | `Align` | scalar-or-object | `new Align()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L736) |
| `RIGHT` (enum) (static) | `Align` | scalar-or-object | `new Align()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L736) |

## iped.app.processing.ui.ProgressFrame$RestrictedSizeLabel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L100) · herda `JLabel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L102) |
| `renderingHints` (static) | `RenderingHints` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L104) |

Getters sem parâmetros (incluem propriedades computadas): [getMaximumSize()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/processing/ui/ProgressFrame.java#L122) → `Dimension`.

## iped.app.timelinegraph.ChartTimePeriodConstraint

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L14) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `YEAR_UNIT_RANGE_SIZE` (static) | `double` | scalar-or-object | `365L * 24L * 60L * 60L * 1000L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L15) |
| `QUARTER_UNIT_RANGE_SIZE` (static) | `double` | scalar-or-object | `90L * 24L * 60L * 60L * 1000L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L16) |
| `MONTH_UNIT_RANGE_SIZE` (static) | `double` | scalar-or-object | `31L * 24L * 60L * 60L * 1000L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L17) |
| `WEEK_UNIT_RANGE_SIZE` (static) | `double` | scalar-or-object | `7L * 24L * 60L * 60L * 1000L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L18) |
| `DAY_UNIT_RANGE_SIZE` (static) | `double` | scalar-or-object | `24L * 60L * 60L * 1000L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L19) |
| `HOUR_UNIT_RANGE_SIZE` (static) | `double` | scalar-or-object | `60L * 60L * 1000L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L20) |
| `MINUTE_UNIT_RANGE_SIZE` (static) | `double` | scalar-or-object | `60L * 1000L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L21) |
| `SECOND_UNIT_RANGE_SIZE` (static) | `double` | scalar-or-object | `1000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L22) |
| `MILLISECOND_UNIT_RANGE_SIZE` (static) | `double` | scalar-or-object | `1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L23) |
| `HOUR_MAX_RANGE_SIZE` (static) | `double` | scalar-or-object | `30L * 24L * 60L * 60L * 1000L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L25) |
| `MINUTE_MAX_RANGE_SIZE` (static) | `double` | scalar-or-object | `24L * 60L * 60L * 1000L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L26) |
| `SECOND_MAX_RANGE_SIZE` (static) | `double` | scalar-or-object | `3L * 60L * 60L * 1000L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L27) |
| `MILLISECOND_MAX_RANGE_SIZE` (static) | `double` | scalar-or-object | `60 * 1000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L28) |
| `HOUR_MIN_RANGE_SIZE` (static) | `double` | scalar-or-object | `3 * HOUR_UNIT_RANGE_SIZE` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L30) |
| `MINUTE_MIN_RANGE_SIZE` (static) | `double` | scalar-or-object | `3 * MINUTE_UNIT_RANGE_SIZE` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L31) |
| `SECOND_MIN_RANGE_SIZE` (static) | `double` | scalar-or-object | `3 * SECOND_UNIT_RANGE_SIZE` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L32) |
| `MILLISECOND_MIN_RANGE_SIZE` (static) | `double` | scalar-or-object | `3` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L33) |
| `maxZoomoutRangeSize` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L35) |
| `minZoominRangeSize` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L36) |
| `minBarSizeInPixels` | `double` | scalar-or-object | `2` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L37) |
| `minBarWidth` (static) | `double` | scalar-or-object | `5` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L38) |

Getters sem parâmetros (incluem propriedades computadas): [getMaxZoomoutRangeSize()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L68) → `double`; [getMinZoominRangeSize()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/ChartTimePeriodConstraint.java#L72) → `double`.

## iped.app.timelinegraph.DateUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/DateUtil.java#L22) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `localDateFormat` (static) | `ThreadLocal<SimpleDateFormat>` | scalar-or-object | `new ThreadLocal<SimpleDateFormat>(){ @Override protected SimpleDateFormat initialValue() { return new SimpleDateFormat("yyyy-MM-dd\'T\'HH:mm:ssX"); } }` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/DateUtil.java#L50) |
| `computerTimezoneOffset` (static) | `long` | scalar-or-object | `TimeZone.getDefault().getRawOffset()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/DateUtil.java#L57) |

## iped.app.timelinegraph.DateUtil$<anonymous@50>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/DateUtil.java#L50) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.IpedChart

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChart.java#L15) · herda `JFreeChart` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ipedchartPanel` | `IpedChartPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChart.java#L16) |
| `legend` | `IpedLegendTitle` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChart.java#L17) |

## iped.app.timelinegraph.IpedChartPanel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L73) · herda `ChartPanel` · implementa `KeyListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `filterIntervalRectangle` | `Rectangle2D` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L74) |
| `filterIntervalPoint` | `Point2D` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L76) |
| `filterIntervalFillPaint` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L77) |
| `lastMouseMoveX` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L79) |
| `lastMouseResponsiveChartEntity` | `MouseResponsiveChartEntity` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L80) |
| `ipedChartsPanel` | `IpedChartsPanel` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L82) |
| `timePeriodConstraints` | `HashMap<Class<? extends TimePeriod>, ChartTimePeriodConstraint>` | map | `new HashMap<Class<? extends TimePeriod>, ChartTimePeriodConstraint>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L84) |
| `apllyFilters` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L86) |
| `filterMask` | `int` | scalar-or-object | `InputEvent.SHIFT_DOWN_MASK` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L88) |
| `panMask` | `int` | scalar-or-object | `InputEvent.CTRL_DOWN_MASK` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L89) |
| `useBuffer` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L91) |
| `filterTriggerDistance` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L92) |
| `definedFilters` | `ArrayList<Date[]>` | collection | `new ArrayList<Date[]>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L94) |
| `excludedEvents` | `HashSet<String>` | collection | `new HashSet<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L95) |
| `hiddenEvents` | `HashSet<String>` | collection | `new HashSet<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L96) |
| `selectedEvents` | `HashSet<String>` | collection | `new HashSet<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L97) |
| `resPath` (static) | `String` | scalar-or-object | `'/' + App.class.getPackageName().replace('.', '/') + '/'` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L98) |
| `startFilterDate` | `Date` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L100) |
| `endFilterDate` | `Date` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L101) |
| `filterLimitStroke` | `Stroke` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L102) |
| `affineTransform` | `AffineTransform` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L103) |
| `mouseOverDates` | `Date[]` | array | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L104) |
| `timelineSelectionPopupMenu` | `TimelineFilterSelectionPopupMenu` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L106) |
| `domainPopupMenu` | `PlotPopupMenu` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L107) |
| `itemPopupMenu` | `DataItemPopupMenu` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L108) |
| `timePeriodSelectionPopupMenu` | `TimePeriodSelectionPopupMenu` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L109) |
| `seriesAxisPopupMenu` | `SeriesAxisPopupMenu` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L110) |
| `chartPanelPopupMenu` | `ChartPanelPopupMenu` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L111) |
| `splitByBookmark` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L113) |
| `splitByCategory` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L114) |
| `zoomingStart` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L116) |
| `isClearing` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L118) |

Getters sem parâmetros (incluem propriedades computadas): [getIpedChartsPanel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L862) → `IpedChartsPanel`; [getGraphics()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L874) → `Graphics`; [getSplitByBookmark()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L885) → `boolean`; [getSplitByCategory()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L896) → `boolean`; [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L907) → `ArrayList<Date[]>`; [getExcludedEvents()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L924) → `HashSet<String>`; [hasNoFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L932) → `boolean`; [getTimePeriodConstraints()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L991) → `ChartTimePeriodConstraint`; [getHiddenEvents()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L1004) → `HashSet<String>`; [getSelectedEvents()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L1012) → `HashSet<String>`.

## iped.app.timelinegraph.IpedChartPanel$<anonymous@165>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L165) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.IpedChartPanel$<anonymous@173>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartPanel.java#L173) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.IpedChartsPanel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L113) · herda `JPanel` · implementa `ResultSetViewer, TableModelListener, ListSelectionListener, IQueryFilterer, ComponentListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `resultsTable` | `JTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L114) |
| `resultsProvider` | `IMultiSearchResultProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L115) |
| `guiProvider` | `GUIProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L116) |
| `dockable` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L117) |
| `dockableLocationListener` | `CDockableLocationListener` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L118) |
| `ipedTimelineDatasetManager` | `IpedTimelineDatasetManager` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L119) |
| `swExecutor` (static) | `ThreadPoolExecutor` | scalar-or-object | `new ThreadPoolExecutor(1, 1, 20000, TimeUnit.MILLISECONDS, new LinkedBlockingQueue<Runnable>())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L121) |
| `logger` (static) | `Logger` | scalar-or-object | `LogManager.getLogger(IpedChartsPanel.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L123) |
| `syncViewWithTableSelection` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L125) |
| `legendItems` | `LegendItemCollection` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L127) |
| `timePeriodClass` | `Class<? extends TimePeriod>` | scalar-or-object | `Day.class` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L129) |
| `timePeriodString` | `String` | scalar-or-object | `"Day" ⇒ Day` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L130) |
| `timeEventColumnNamesList` (static) | `TreeMap<String, String>` | map | `new TreeMap<String, String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L132) |
| `ordToEventName` (static) | `String[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L133) |
| `eventNameToOrd` (static) | `HashMap<String, Integer>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L134) |
| `dataSetUpdated` | `AtomicBoolean` | scalar-or-object | `new AtomicBoolean()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L135) |
| `loadingCacheStarted` | `AtomicBoolean` | scalar-or-object | `new AtomicBoolean()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L136) |
| `isUpdated` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L137) |
| `timeFields` | `String[]` | array | `{BasicProps.TIMESTAMP, BasicProps.TIME_EVENT}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L139) |
| `legendItemPopupMenu` | `LegendItemPopupMenu` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L140) |
| `domainAxis` | `IpedDateAxis` | scalar-or-object | `new IpedDateAxis("Date (" + timePeriodString + ")", this)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L143) |
| `combinedPlot` | `IpedCombinedDomainXYPlot` | scalar-or-object | `new IpedCombinedDomainXYPlot(this)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L144) |
| `chart` | `IpedChart` | scalar-or-object | `new IpedChart(combinedPlot)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L145) |
| `chartPanel` | `IpedChartPanel` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L146) |
| `legendList` | `JList` | scalar-or-object | `new JList()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L147) |
| `listScroller` | `JScrollPane` | scalar-or-object | `new JScrollPane(legendList)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L148) |
| `renderer` | `IpedStackedXYBarRenderer` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L150) |
| `highlightsRenderer` | `XYLineAndShapeRenderer` | scalar-or-object | `new XYLineAndShapeRenderer()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L151) |
| `toolTipGenerator` | `XYToolTipGenerator` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L152) |
| `metadataToBreakChart` | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L154) |
| `loading` | `ImageIcon` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L155) |
| `loadingLabel` | `JLabel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L156) |
| `splitPane` | `IpedSplitPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L158) |
| `applyFilters` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L160) |
| `barPainter` | `XYBarPainter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L161) |
| `internalUpdate` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L162) |
| `timeZone` | `TimeZone` | scalar-or-object | `TimeZone.getDefault()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L163) |
| `locale` | `Locale` | scalar-or-object | `Locale.getDefault()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L164) |
| `firstRange` | `Range` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L165) |
| `timeStampValues` | `SortedSetDocValues` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L167) |
| `swRefresh` | `RunnableFuture<Void>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L168) |
| `result` | `HashMap<String, AbstractIntervalXYDataset>` | map | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L169) |
| `legendListModel` | `DefaultListModel<LegendItemBlockContainer>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L170) |
| `fgColor` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L172) |
| `bgColor` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L173) |
| `resPath` (static) | `String` | scalar-or-object | `'/' + App.class.getPackageName().replace('.', '/') + '/'` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L175) |
| `populateEventNames` | `Runnable` | scalar-or-object | `new Runnable(){ @Override public void run() { ColumnsManager cm = (ColumnsManager)((App)resultsProvider).getColumnsManager(); String[] columnsArray = cm.fieldGroups[cm.fieldGroups.length - 1]; synchronized (timeEventColumnNamesList) { LeafReader reader = resultsProvider.getIPEDSource().getLeafReader(); try { SortedSetDocValues timeEventGroupValues = reader.getSortedSetDocValues(BasicProps.TIME_EVENT); if (timeEventGroupValues != null) { TermsEnum te = timeEventGroupValues.termsEnum( … [completo em campos.json]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L708) |

Getters sem parâmetros (incluem propriedades computadas): [getDomainAxis()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L367) → `IpedDateAxis`; [getTitle()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L614) → `String`; [getID()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L619) → `String`; [getPanel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L625) → `JPanel`; [getGUIProvider()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L640) → `GUIProvider`; [getRenderer()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L774) → `IpedStackedXYBarRenderer`; [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L864) → `Query`; [getResultsProvider()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L930) → `IMultiSearchResultProvider`; [getMetadataToBreakChart()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L942) → `String`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L957) → `boolean`; [getChartPanel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L966) → `IpedChartPanel`; [getTimeZone()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L990) → `TimeZone`; [getTimePeriodLength()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L994) → `double`; [getTimePeriodClass()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L1006) → `Class<? extends TimePeriod>`; [getIpedTimelineDatasetManager()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L1010) → `IpedTimelineDatasetManager`; [getCombinedPlot()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L1018) → `IpedCombinedDomainXYPlot`; [getLegendListModel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L1026) → `DefaultListModel<LegendItemBlockContainer>`; [getLegendList()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L1034) → `JList`; [isSyncViewWithTableSelection()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L1061) → `boolean`; [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L1087) → `List`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L1138) → `boolean`; [getOrdToEventName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L1143) → `String[]`.

## iped.app.timelinegraph.IpedChartsPanel$<anonymous@1092>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L1092) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `query` | `Query` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L1093) |

Getters sem parâmetros (incluem propriedades computadas): [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L1102) → `Query`.

## iped.app.timelinegraph.IpedChartsPanel$<anonymous@1124>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L1124) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.IpedChartsPanel$<anonymous@184>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L184) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.IpedChartsPanel$<anonymous@299>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L299) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.IpedChartsPanel$<anonymous@465>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L465) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `cancelled` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L466) |
| `isDone` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L467) |

Getters sem parâmetros (incluem propriedades computadas): [isCancelled()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L474) → `boolean`; [isDone()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L479) → `boolean`; [get()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L484) → `Void`.

## iped.app.timelinegraph.IpedChartsPanel$<anonymous@587>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L587) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.IpedChartsPanel$<anonymous@587>$<anonymous@593>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L593) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.IpedChartsPanel$<anonymous@708>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L708) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.IpedChartsPanel$LegendCellRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedChartsPanel.java#L200) · herda `JLabel` · implementa `ListCellRenderer<LegendItemBlockContainer>`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.IpedCombinedDomainXYPlot

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedCombinedDomainXYPlot.java#L18) · herda `CombinedDomainXYPlot` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `skipFireEvent` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedCombinedDomainXYPlot.java#L20) |
| `legends` | `IpedLegendItemCollection` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedCombinedDomainXYPlot.java#L21) |
| `ipedChartsPanel` | `IpedChartsPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedCombinedDomainXYPlot.java#L22) |

Getters sem parâmetros (incluem propriedades computadas): [getLegendItems()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedCombinedDomainXYPlot.java#L107) → `LegendItemCollection`; [getLegends()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedCombinedDomainXYPlot.java#L131) → `IpedLegendItemCollection`; [getIpedChartsPanel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedCombinedDomainXYPlot.java#L160) → `IpedChartsPanel`; [isToSkipFireEvent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedCombinedDomainXYPlot.java#L168) → `boolean`.

## iped.app.timelinegraph.IpedDateAxis

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDateAxis.java#L55) · herda `DateAxis` · implementa `MouseResponsiveChartEntity`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ISO8601DATEFORMAT` | `SimpleDateFormat` | scalar-or-object | `new SimpleDateFormat("yyyy-MM-dd\'T\'HH:mm:ssX")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDateAxis.java#L56) |
| `dateFormaters` | `HashMap<DateTickUnitType, DateFormat>` | map | `new HashMap<DateTickUnitType, DateFormat>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDateAxis.java#L58) |
| `ipedChartsPanel` | `IpedChartsPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDateAxis.java#L59) |
| `needTimePeriodClassUpdate` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDateAxis.java#L61) |
| `mouseOverPaint` | `Paint` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDateAxis.java#L63) |
| `calendarInstance` | `Calendar` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDateAxis.java#L242) |

Getters sem parâmetros (incluem propriedades computadas): [getIpedChartsPanel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDateAxis.java#L483) → `IpedChartsPanel`; [getMouseOverPaint()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDateAxis.java#L630) → `Paint`.

## iped.app.timelinegraph.IpedDrawingSupplier

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDrawingSupplier.java#L10) · herda `DefaultDrawingSupplier` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `singleton` (static) | `DrawingSupplier` | scalar-or-object | `new DefaultDrawingSupplier()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDrawingSupplier.java#L12) |

Getters sem parâmetros (incluem propriedades computadas): [getNextPaint()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDrawingSupplier.java#L14) → `Paint`; [getNextFillPaint()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDrawingSupplier.java#L19) → `Paint`; [getNextOutlinePaint()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDrawingSupplier.java#L24) → `Paint`; [getNextStroke()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDrawingSupplier.java#L30) → `Stroke`; [getNextOutlineStroke()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDrawingSupplier.java#L36) → `Stroke`; [getNextShape()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedDrawingSupplier.java#L42) → `Shape`.

## iped.app.timelinegraph.IpedFontMetricsWrapper

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L11) · herda `FontMetrics` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `fm` | `FontMetrics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L22) |

Getters sem parâmetros (incluem propriedades computadas): [hashCode()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L24) → `int`; [getFont()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L32) → `Font`; [getFontRenderContext()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L36) → `FontRenderContext`; [getLeading()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L40) → `int`; [getAscent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L44) → `int`; [getDescent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L48) → `int`; [getHeight()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L52) → `int`; [getMaxAscent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L56) → `int`; [getMaxDescent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L60) → `int`; [getMaxDecent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L64) → `int`; [getMaxAdvance()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L68) → `int`; [getWidths()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L94) → `int[]`; [hasUniformLineMetrics()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedFontMetricsWrapper.java#L98) → `boolean`.

## iped.app.timelinegraph.IpedGraphicsWrapper

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L29) · herda `Graphics2D` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `wrapped` | `Graphics2D` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L30) |
| `fm` | `FontMetrics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L31) |

Getters sem parâmetros (incluem propriedades computadas): [hashCode()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L37) → `int`; [getColor()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L57) → `Color`; [getFont()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L73) → `Font`; [getFontMetrics()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L81) → `FontMetrics`; [getClipBounds()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L92) → `Rectangle`; [getClip()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L104) → `Shape`; [getClipRect()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L237) → `Rectangle`; [getDeviceConfiguration()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L290) → `GraphicsConfiguration`; [getRenderingHints()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L322) → `RenderingHints`; [getTransform()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L354) → `AffineTransform`; [getPaint()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L358) → `Paint`; [getComposite()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L362) → `Composite`; [getBackground()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L370) → `Color`; [getStroke()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L374) → `Stroke`; [getFontRenderContext()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedGraphicsWrapper.java#L382) → `FontRenderContext`.

## iped.app.timelinegraph.IpedHourAxis

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedHourAxis.java#L5) · herda `NumberAxis` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.IpedLegendItem

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedLegendItem.java#L13) · herda `LegendItem` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `plot` | `IpedCombinedDomainXYPlot` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedLegendItem.java#L14) |

Getters sem parâmetros (incluem propriedades computadas): [getLabelFont()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedLegendItem.java#L21) → `Font`; [getShape()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedLegendItem.java#L32) → `Shape`.

## iped.app.timelinegraph.IpedLegendItemCollection

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedLegendItemCollection.java#L18) · herda `—` · implementa `LegendItemSource`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `plot` | `IpedCombinedDomainXYPlot` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedLegendItemCollection.java#L20) |
| `legends` (static) | `HashMap<String, LegendItem>` | map | `new HashMap<String, LegendItem>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedLegendItemCollection.java#L22) |
| `dw` (static) | `DrawingSupplier` | scalar-or-object | `new DefaultDrawingSupplier()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedLegendItemCollection.java#L23) |

Getters sem parâmetros (incluem propriedades computadas): [getLegendItems()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedLegendItemCollection.java#L36) → `LegendItemCollection`.

## iped.app.timelinegraph.IpedLegendTitle

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedLegendTitle.java#L25) · herda `LegendTitle` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ipedChartPanel` | `IpedChartPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedLegendTitle.java#L26) |
| `legendListModel` | `DefaultListModel<LegendItemBlockContainer>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedLegendTitle.java#L27) |
| `legendList` | `JList` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedLegendTitle.java#L28) |

## iped.app.timelinegraph.IpedNumberAxis

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedNumberAxis.java#L13) · herda `NumberAxis` · implementa `MouseResponsiveChartEntity`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `mouseOverPaint` | `Paint` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedNumberAxis.java#L15) |

Getters sem parâmetros (incluem propriedades computadas): [getMouseOverPaint()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedNumberAxis.java#L33) → `Paint`.

## iped.app.timelinegraph.IpedSplitPane

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedSplitPane.java#L13) · herda `JSplitPane` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `divider` | `Component` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedSplitPane.java#L15) |
| `filterMask` | `int` | scalar-or-object | `InputEvent.SHIFT_DOWN_MASK` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedSplitPane.java#L16) |
| `lastX` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedSplitPane.java#L17) |
| `newOrientation` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedSplitPane.java#L18) |

## iped.app.timelinegraph.IpedSplitPane$DividerMouseListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedSplitPane.java#L34) · herda `—` · implementa `MouseListener, MouseMotionListener, KeyListener`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.IpedStackedXYBarRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedStackedXYBarRenderer.java#L22) · herda `StackedXYBarRenderer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `invisibleSeries` | `HashMap<Dataset, HashSet<Integer>>` | map | `new HashMap<Dataset, HashSet<Integer>>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedStackedXYBarRenderer.java#L23) |
| `invisibleSeriesInLegend` | `HashMap<Dataset, HashSet<Integer>>` | map | `new HashMap<Dataset, HashSet<Integer>>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedStackedXYBarRenderer.java#L24) |
| `ipedChartsPanel` | `IpedChartsPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedStackedXYBarRenderer.java#L26) |
| `lastItem` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedStackedXYBarRenderer.java#L129) |
| `lastY` | `double` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedStackedXYBarRenderer.java#L130) |
| `maxStartX` | `Double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedStackedXYBarRenderer.java#L131) |
| `minEndX` | `Double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedStackedXYBarRenderer.java#L132) |

Getters sem parâmetros (incluem propriedades computadas): [getMargin()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedStackedXYBarRenderer.java#L105) → `double`; [getPassCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedStackedXYBarRenderer.java#L111) → `int`; [getShadowsVisible()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedStackedXYBarRenderer.java#L296) → `boolean`.

## iped.app.timelinegraph.IpedTimelineMouseWheelHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedTimelineMouseWheelHandler.java#L15) · herda `—` · implementa `MouseWheelListener, Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `chartPanel` | `IpedChartPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedTimelineMouseWheelHandler.java#L18) |
| `lastWhen` | `long` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedTimelineMouseWheelHandler.java#L19) |
| `zoomFactor` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedTimelineMouseWheelHandler.java#L22) |
| `zfMultiplier` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedTimelineMouseWheelHandler.java#L23) |

Getters sem parâmetros (incluem propriedades computadas): [getZoomFactor()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedTimelineMouseWheelHandler.java#L44) → `double`.

## iped.app.timelinegraph.IpedXYBarPainter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedXYBarPainter.java#L10) · herda `StandardXYBarPainter` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `parentRenderer` | `XYBarRenderer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedXYBarPainter.java#L12) |

## iped.app.timelinegraph.IpedXYPlot

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedXYPlot.java#L32) · herda `XYPlot` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ipedChartPanel` | `IpedChartPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedXYPlot.java#L34) |
| `filterLimitStroke` | `Stroke` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedXYPlot.java#L36) |
| `affineTransform` | `AffineTransform` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedXYPlot.java#L37) |
| `filterIntervalFillPaint` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedXYPlot.java#L38) |

Getters sem parâmetros (incluem propriedades computadas): [getSeriesRenderingOrder()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/IpedXYPlot.java#L529) → `SeriesRenderingOrder`.

## iped.app.timelinegraph.MouseResponsiveChartEntity

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/MouseResponsiveChartEntity.java#L5) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getMouseOverPaint()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/MouseResponsiveChartEntity.java#L6) → `Paint`.

## iped.app.timelinegraph.cache.CacheEventEntry

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CacheEventEntry.java#L10) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `event` | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CacheEventEntry.java#L11) |
| `eventOrd` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CacheEventEntry.java#L12) |
| `docIds` | `RoaringBitmap` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CacheEventEntry.java#L13) |

Getters sem parâmetros (incluem propriedades computadas): [getEventOrd()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CacheEventEntry.java#L19) → `int`; [getEventName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CacheEventEntry.java#L26) → `String`.

## iped.app.timelinegraph.cache.CacheTimePeriodEntry

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CacheTimePeriodEntry.java#L13) · herda `—` · implementa `Comparable<CacheTimePeriodEntry>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `date` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CacheTimePeriodEntry.java#L14) |
| `eventOrds` | `RoaringBitmap` | scalar-or-object | `new RoaringBitmap()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CacheTimePeriodEntry.java#L15) |
| `docids` | `RoaringBitmap[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CacheTimePeriodEntry.java#L16) |

Getters sem parâmetros (incluem propriedades computadas): [hashCode()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CacheTimePeriodEntry.java#L34) → `int`; [getDate()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CacheTimePeriodEntry.java#L39) → `Date`; [getEventsOrds()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CacheTimePeriodEntry.java#L43) → `RoaringBitmap`; [getEvents()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CacheTimePeriodEntry.java#L47) → `CacheEventEntry[]`.

## iped.app.timelinegraph.cache.CombinedIterators

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CombinedIterators.java#L6) · herda `—` · implementa `Iterator<CacheTimePeriodEntry>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `iterators` | `Iterator<CacheTimePeriodEntry>[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CombinedIterators.java#L7) |
| `nextValues` | `CacheTimePeriodEntry[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CombinedIterators.java#L8) |
| `minValue` | `CacheTimePeriodEntry` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CombinedIterators.java#L9) |
| `nextMinValue` | `CacheTimePeriodEntry` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CombinedIterators.java#L10) |

Getters sem parâmetros (incluem propriedades computadas): [getNextMinValue()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CombinedIterators.java#L18) → `CacheTimePeriodEntry`; [hasNext()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/CombinedIterators.java#L61) → `boolean`.

## iped.app.timelinegraph.cache.EventTimestampCache

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L29) · herda `—` · implementa `Runnable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `eventType` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L30) |
| `resultsProvider` | `IMultiSearchResultProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L32) |
| `timeStampCache` | `TimeStampCache` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L33) |
| `ipedChartsPanel` | `IpedChartsPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L34) |
| `emptyOrd` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L35) |
| `eventInternalOrd` | `Integer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L37) |
| `done` (static) | `HashSet<Integer>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L39) |

## iped.app.timelinegraph.cache.EventTimestampCache$LRUCache

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L181) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `cache` | `HashMap<K, Node<K, V>>` | map | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L198) |
| `leastRecentlyUsed` | `Node<K, V>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L199) |
| `mostRecentlyUsed` | `Node<K, V>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L200) |
| `maxSize` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L201) |
| `currentSize` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L202) |

## iped.app.timelinegraph.cache.EventTimestampCache$LRUCache$Node

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L184) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `previous` | `Node<T, U>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L185) |
| `next` | `Node<T, U>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L186) |
| `key` | `T` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L187) |
| `value` | `U` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/EventTimestampCache.java#L188) |

## iped.app.timelinegraph.cache.IndexTimeStampCache

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L28) · herda `—` · implementa `TimeStampCache`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LogManager.getLogger(IndexTimeStampCache.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L30) |
| `periodClassesToCache` | `ArrayList<Class<? extends TimePeriod>>` | collection | `new ArrayList<Class<? extends TimePeriod>>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L32) |
| `running` | `AtomicInteger` | scalar-or-object | `new AtomicInteger()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L34) |
| `timeStampCacheSemaphore` | `Semaphore` | scalar-or-object | `new Semaphore(1)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L35) |
| `resultsProvider` | `IMultiSearchResultProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L36) |
| `ipedChartsPanel` | `IpedChartsPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L37) |
| `timezone` | `TimeZone` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L38) |
| `newCache` | `TimeIndexedMap` | scalar-or-object | `new TimeIndexedMap()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L40) |
| `eventTypes` | `SortedSet<String>` | collection | `new TreeSet<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L53) |
| `monitor` | `Object` | scalar-or-object | `new Object()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L54) |

Getters sem parâmetros (incluem propriedades computadas): [getPeriodClassesToCache()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L166) → `ArrayList<Class<? extends TimePeriod>>`; [getCachedList()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L171) → `Map<String, List<CacheTimePeriodEntry>>`; [getNewCache()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L271) → `Map<String, Set<CacheTimePeriodEntry>>`; [getCacheTimeZone()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/IndexTimeStampCache.java#L276) → `TimeZone`.

## iped.app.timelinegraph.cache.PersistedArrayList

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L23) · herda `—` · implementa `Set<CacheTimePeriodEntry>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `docCount` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L24) |
| `inMemoryEntries` | `Map<Long, CacheTimePeriodEntry>` | map | `new TreeMap<Long, CacheTimePeriodEntry>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L25) |
| `timePeriod` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L26) |
| `flushCount` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L27) |
| `flushes` | `List<Future>` | collection | `new ArrayList<Future>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L28) |
| `isFlushing` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L29) |
| `logger` (static) | `Logger` | scalar-or-object | `LogManager.getLogger(PersistedArrayList.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L31) |
| `size` | `AtomicInteger` | scalar-or-object | `new AtomicInteger(0)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L33) |
| `indexDirectory` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L34) |
| `flushFiles` | `ArrayList<File>` | collection | `new ArrayList<File>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L36) |
| `flushSize` | `AtomicInteger` | scalar-or-object | `new AtomicInteger(0)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L38) |
| `flushMaxSize` (static) | `int` | scalar-or-object | `Runtime.getRuntime().maxMemory() > 1536 * 1024 * 1024 ? 1000000 : Runtime.getRuntime().maxMemory() > 1024 * 1024 * 1024 ? 100000 : 10000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L39) |
| `minAvailableMemoryNotToFlush` | `int` | scalar-or-object | `40000000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L40) |

Getters sem parâmetros (incluem propriedades computadas): [isEmpty()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L51) → `boolean`.

## iped.app.timelinegraph.cache.PersistedArrayList$<anonymous@180>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L180) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.cache.PersistedArrayList$<anonymous@204>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/PersistedArrayList.java#L204) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.cache.TimeIndexedMap

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L19) · herda `HashMap<String, Set<CacheTimePeriodEntry>>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `upperPeriodIndex` | `HashMap<String, TreeMap<Long, Long>>` | map | `new HashMap<String, TreeMap<Long, Long>>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L20) |
| `cacheFiles` | `HashMap<String, File>` | map | `new HashMap<String, File>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L21) |
| `monthIndexCacheFiles` | `HashMap<String, File>` | map | `new HashMap<String, File>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L22) |
| `timelineCache` | `TimelineCache` | scalar-or-object | `TimelineCache.get()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L24) |
| `lastStartDate` | `Date` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L52) |
| `lastEndDate` | `Date` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L53) |
| `cacheStartPos` | `long` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L262) |
| `cacheEndPos` | `long` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L263) |

Getters sem parâmetros (incluem propriedades computadas): [getMonthIndex()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L265) → `HashMap<String, TreeMap<Long, Long>>`.

## iped.app.timelinegraph.cache.TimeIndexedMap$ResultIterator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L131) · herda `—` · implementa `Iterator<CacheTimePeriodEntry>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `lastHasNext` | `CacheTimePeriodEntry` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L132) |
| `cacheCurrentIndex` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L133) |
| `lcache` | `CacheTimePeriodEntry[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L135) |
| `lcacheSfis` | `RandomAccessBufferedFileInputStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L136) |
| `lcacheDis` | `DataInputStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L137) |
| `lcacheIndexes` | `TreeMap<Long, Integer>` | map | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L138) |
| `startDate` | `long` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L139) |
| `endDate` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L140) |
| `className` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L141) |
| `useCache` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L142) |
| `timelineCache` | `TimelineCache` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L143) |
| `cp` | `CachePersistance` | scalar-or-object | `CachePersistance.getInstance()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L144) |
| `countRead` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L145) |
| `countCache` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L146) |
| `lsoftcache` | `Reference<CacheTimePeriodEntry>[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L147) |
| `hasSoftCache` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L148) |
| `nextSeekPos` | `Long` | scalar-or-object | `0L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L149) |
| `startIndex` | `Integer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L150) |
| `startPos` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L152) |

Getters sem parâmetros (incluem propriedades computadas): [hasNext()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeIndexedMap.java#L170) → `boolean`.

## iped.app.timelinegraph.cache.TimeStampCache

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeStampCache.java#L11) · herda `Runnable` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getPeriodClassesToCache()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeStampCache.java#L16) → `ArrayList<Class<? extends TimePeriod>>`; [getCachedList()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeStampCache.java#L18) → `Map<String, List<CacheTimePeriodEntry>>`; [getNewCache()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeStampCache.java#L20) → `Map<String, Set<CacheTimePeriodEntry>>`; [getCacheTimeZone()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimeStampCache.java#L22) → `TimeZone`.

## iped.app.timelinegraph.cache.TimelineCache

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L13) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `startDate` | `Date` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L14) |
| `endDate` | `Date` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L15) |
| `period` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L16) |
| `cachesIndexes` | `HashMap<String, TreeMap<Long, Integer>>` | map | `new HashMap<String, TreeMap<Long, Integer>>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L18) |
| `caches` | `HashMap<String, CacheTimePeriodEntry[]>` | map | `new HashMap<String, CacheTimePeriodEntry[]>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L19) |
| `softCaches` | `HashMap<String, Reference<CacheTimePeriodEntry>[]>` | map | `new HashMap<String, Reference<CacheTimePeriodEntry>[]>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L20) |
| `lastCachePeriod` | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L21) |
| `neverUnloadCache` (static) | `HashSet<String>` | collection | `new HashSet<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L23) |
| `singleton` (static) | `TimelineCache` | scalar-or-object | `new TimelineCache()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L28) |
| `cachesIndexesSem` | `Map<String, Semaphore>` | map | `new HashMap<String, Semaphore>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L102) |

Getters sem parâmetros (incluem propriedades computadas): [get()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L30) → `TimelineCache`; [getSoftCaches()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L156) → `HashMap<String, Reference<CacheTimePeriodEntry>[]>`; [getCaches()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L160) → `HashMap<String, CacheTimePeriodEntry[]>`.

## iped.app.timelinegraph.cache.TimelineCache$<anonymous@39>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/TimelineCache.java#L39) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.cache.persistance.CachePersistance

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L49) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `baseDir` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L50) |
| `pathsToCheck` | `HashMap<String, String>` | map | `new HashMap<String, String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L52) |
| `t` (static) | `Thread` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L54) |
| `bitstreamSerialize` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L56) |
| `bitstreamSerializeFile` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L58) |
| `bitstreamSerializeAsDefault` (static) | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L60) |
| `singleton` (static) | `CachePersistance` | scalar-or-object | `new CachePersistance()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L62) |
| `cachePersistanceExecutor` (static) | `ExecutorService` | scalar-or-object | `Executors.newFixedThreadPool(1)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L68) |

Getters sem parâmetros (incluem propriedades computadas): [getInstance()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L64) → `CachePersistance`; [getBaseDir()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L323) → `File`; [isBitstreamSerialize()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L346) → `boolean`.

## iped.app.timelinegraph.cache.persistance.CachePersistance$<anonymous@113>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L113) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.cache.persistance.CachePersistance$CacheFileIterator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L402) · herda `—` · implementa `Iterator<CacheTimePeriodEntry>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `f` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L403) |
| `dis` | `DataInputStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L404) |
| `currentCt` | `CacheTimePeriodEntry` | scalar-or-object | `new CacheTimePeriodEntry()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L405) |

Getters sem parâmetros (incluem propriedades computadas): [hasNext()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L431) → `boolean`.

## iped.app.timelinegraph.cache.persistance.CachePersistance$PositionOutputStream

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L206) · herda `BufferedOutputStream` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `position` | `long` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L212) |

Getters sem parâmetros (incluem propriedades computadas): [getPosition()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/cache/persistance/CachePersistance.java#L232) → `long`.

## iped.app.timelinegraph.datasets.AsynchronousDataset

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/AsynchronousDataset.java#L4) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.datasets.IpedTimelineDataset

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L67) · herda `AbstractIntervalXYDataset` · implementa `Cloneable, PublicCloneable, IntervalXYDataset, DomainInfo, TimelineDataset, TableXYDataset, XYDomainInfo, AsynchronousDataset`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `CTITEMS_PER_THREAD` (static) | `int` | scalar-or-object | `500` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L68) |
| `resultsProvider` | `IMultiSearchResultProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L69) |
| `exceptThis` | `Set<IQueryFilterer>` | collection | `new HashSet<IQueryFilterer>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L70) |
| `domainIsPointsInTime` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L77) |
| `xPosition` | `TimePeriodAnchor` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L84) |
| `workingCalendar` | `Calendar` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L87) |
| `accumulator` | `Accumulator` | scalar-or-object | `new Accumulator()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L89) |
| `timeEventGroupValues` | `SortedSetDocValues` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L91) |
| `ipedChartsPanel` | `IpedChartsPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L92) |
| `eventTypes` | `SortedSet<String>` | collection | `new TreeSet<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L94) |
| `eventTypesArray` | `String[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L95) |
| `reader` | `LeafReader` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L96) |
| `queriesThreadPool` (static) | `ThreadPoolExecutor` | scalar-or-object | `new ThreadPoolExecutor(5, 10, 20000, TimeUnit.MILLISECONDS, new LinkedBlockingQueue<Runnable>())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L98) |
| `datasetsThreadPool` (static) | `ThreadPoolExecutor` | scalar-or-object | `new ThreadPoolExecutor(3, 10, 20000, TimeUnit.MILLISECONDS, new LinkedBlockingQueue<Runnable>())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L99) |
| `first` | `Date` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L130) |
| `last` | `Date` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L131) |
| `itemCount` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L133) |
| `running` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L135) |
| `seriesCount` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L136) |
| `monitor` | `Object` | scalar-or-object | `new Object()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L137) |
| `splitValue` | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L138) |
| `csfs` | `ArrayList<CaseSearcherFilter>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L139) |
| `cancelled` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L140) |
| `visiblePopulSem` | `Semaphore` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L142) |
| `memoryCacheReloadSem` | `Semaphore` | scalar-or-object | `new Semaphore(1)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L150) |
| `ipedTimelineDatasetManager` | `IpedTimelineDatasetManager` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L151) |
| `unionsArray` | `RoaringBitmap[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L153) |
| `filterManager` | `FilterManager` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L154) |
| `noBookmarksStr` (static) | `String` | scalar-or-object | `BookmarksTreeModel.NO_BOOKMARKS_NAME` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L155) |
| `MEMORY_WINDOW_CACHE_PROPORTION` | `int` | scalar-or-object | `2` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L300) |
| `memoryWindowCache` | `List<CacheTimePeriodEntry>` | collection | `new ArrayList<CacheTimePeriodEntry>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L302) |
| `MIN_DATE` (static) | `Date` | scalar-or-object | `new Date(0, 0, 1)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L304) |
| `MAX_DATE` (static) | `Date` | scalar-or-object | `new Date(8099, 11, 31)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L305) |

Getters sem parâmetros (incluem propriedades computadas): [getWindowQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L274) → `String`; [getDomainIsPointsInTime()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L617) → `boolean`; [getXPosition()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L643) → `TimePeriodAnchor`; [getItemCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L667) → `int`; [getDomainOrder()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L672) → `DomainOrder`; [getSeriesCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L697) → `int`.

## iped.app.timelinegraph.datasets.IpedTimelineDataset$<anonymous@1222>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L1222) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.datasets.IpedTimelineDataset$<anonymous@202>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L202) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.datasets.IpedTimelineDataset$<anonymous@443>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L443) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.datasets.IpedTimelineDataset$Accumulator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L1135) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `min` | `TimePeriod` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L1136) |
| `max` | `TimePeriod` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L1137) |
| `colEvents` | `ArrayList<String>` | collection | `new ArrayList<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L1138) |
| `rowTimestamps` | `ArrayList<TimePeriod>` | collection | `new ArrayList<TimePeriod>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L1139) |
| `counts` | `ArrayList<HashMap<Integer, Count>>` | collection | `new ArrayList<HashMap<Integer, Count>>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L1140) |
| `cp` | `CachePersistance` | scalar-or-object | `new CachePersistance()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L1161) |

## iped.app.timelinegraph.datasets.IpedTimelineDataset$Accumulator$<anonymous@1146>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L1146) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.datasets.IpedTimelineDataset$Count

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L101) · herda `Number` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `value` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L102) |

## iped.app.timelinegraph.datasets.IpedTimelineDataset$PopulateDatasetTask

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L221) · herda `—` · implementa `Runnable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `threadCtsEnd` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L222) |
| `threadLocalCts` | `CacheTimePeriodEntry[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L223) |
| `timeSem` | `Semaphore` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L224) |
| `result` | `IMultiSearchResult` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L225) |
| `addValueSem` | `Semaphore` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDataset.java#L226) |

## iped.app.timelinegraph.datasets.IpedTimelineDatasetManager

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDatasetManager.java#L34) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ipedChartsPanel` | `IpedChartsPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDatasetManager.java#L35) |
| `logger` (static) | `Logger` | scalar-or-object | `LogManager.getLogger(IpedTimelineDatasetManager.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDatasetManager.java#L37) |
| `timeStampCaches` | `List<TimeStampCache>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDatasetManager.java#L39) |
| `isCacheLoaded` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDatasetManager.java#L40) |
| `selectedTimeStampCache` | `TimeStampCache` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDatasetManager.java#L41) |

Getters sem parâmetros (incluem propriedades computadas): [getCache()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDatasetManager.java#L109) → `TimeStampCache`; [getIpedChartsPanel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDatasetManager.java#L113) → `IpedChartsPanel`; [isCacheLoaded()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDatasetManager.java#L133) → `boolean`; [getAvailableMemory()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/IpedTimelineDatasetManager.java#L141) → `long`.

## iped.app.timelinegraph.datasets.TimelineDataset

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/datasets/TimelineDataset.java#L7) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.dialog.IntervalDefinitionDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L59) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `dialog` | `JDialog` | scalar-or-object | `new JDialog(App.get())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L60) |
| `panel` | `JPanel` | scalar-or-object | `new JPanel(new BorderLayout())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L61) |
| `exit` | `JButton` | scalar-or-object | `new JButton()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L62) |
| `footer1` | `JPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L63) |
| `c` | `GridBagConstraints` | scalar-or-object | `new GridBagConstraints()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L64) |
| `sdfHour` | `SimpleDateFormat` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L65) |
| `sdfDate` | `SimpleDateFormat` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L66) |
| `DATES_CLIENT_PROPERTY` (static) | `String` | scalar-or-object | `"dates" ⇒ dates` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L68) |
| `DATEINDEX_CLIENT_PROPERTY` (static) | `String` | scalar-or-object | `"dateIndex" ⇒ dateIndex` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L69) |
| `maskData` | `MaskFormatter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L71) |
| `delete` | `AbstractAction` | scalar-or-object | `new AbstractAction("x"){ @Override public void actionPerformed(ActionEvent e) { Date[] interval = buttonToIntervalIndex.get(e.getSource()); int index = definedFilters.indexOf(interval); definedFilters.remove(index); JComponent[] comps = components.get(index); components.remove(index); for (int i = 0; i < comps.length; i++) { footer1.remove(comps[i]); } dialog.setVisible(true); } }` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L73) |
| `exitAction` | `AbstractAction` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L88) |
| `dateFieldFocusAdapter` | `FocusAdapter` | scalar-or-object | `new FocusAdapter(){ @Override public void focusLost(FocusEvent event) { JTextFieldDateEditor textField = ((JTextFieldDateEditor)event.getSource()); try { saveDateFieldDate(textField); } catch (ParseException e1) { alertTextField(textField); textField.requestFocus(); } } }` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L116) |
| `timeFieldExitFocusAdapter` | `FocusAdapter` | scalar-or-object | `new FocusAdapter(){ public void focusLost(FocusEvent event) { JTextField textField = ((JTextField)event.getSource()); try { saveTimeFieldDate(textField); } catch (ParseException e1) { alertTextField(textField); textField.requestFocus(); } } }` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L129) |
| `timeFieldExitActionListener` | `ActionListener` | scalar-or-object | `new ActionListener(){ public void actionPerformed(ActionEvent event) { JTextField textField = ((JTextField)event.getSource()); try { saveTimeFieldDate(textField); } catch (ParseException e1) { alertTextField(textField); } } }` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L141) |
| `timeFieldKeyListener` | `KeyListener` | scalar-or-object | `new KeyListener(){ @Override public void keyTyped(KeyEvent e) { } @Override public void keyReleased(KeyEvent e) { if (e.getKeyCode() == KeyEvent.VK_ESCAPE) { JTextField timeField = (JTextField)e.getSource(); Date[] d = (Date[])timeField.getClientProperty(DATES_CLIENT_PROPERTY); int i = (Integer)timeField.getClientProperty(DATEINDEX_CLIENT_PROPERTY); if (timeField instanceof JTextFieldDateEditor) { timeField.setText(sdfDate.format(d[i])); } else { timeField.setText(s … [completo em campos.json]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L152) |
| `addAction` | `AbstractAction` | scalar-or-object | `new AbstractAction("Add"){ @Override public void actionPerformed(ActionEvent e) { definedFilters = ipedChartPanel.getDefinedFilters(); Date[] d = new Date[2]; d[0] = ipedChartPanel.getIpedChartsPanel().getDomainAxis().getDateOnConfiguredTimePeriod(ipedChartPanel.getIpedChartsPanel().getTimePeriodClass(), cal.getTime()).getStart(); d[1] = new Date(d[0].getTime() + (long)ipedChartPanel.getIpedChartsPanel().getTimePeriodLength()); createDateLine(d, definedFilters.size()); definedFilters.add(d); dialog.setVisible(true); } }` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L194) |
| `add` | `JButton` | scalar-or-object | `new JButton(addAction)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L209) |
| `buttonToIntervalIndex` | `HashMap<JButton, Date[]>` | map | `new HashMap<JButton, Date[]>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L211) |
| `ipedChartPanel` | `IpedChartPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L213) |
| `definedFilters` | `ArrayList<Date[]>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L214) |
| `components` | `ArrayList<JComponent[]>` | collection | `new ArrayList<JComponent[]>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L215) |
| `cal` | `Calendar` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L216) |
| `locale` | `Locale` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L217) |
| `dateFormaters` (static) | `HashMap<Class<? extends TimePeriod>, String>` | map | `new HashMap<Class<? extends TimePeriod>, String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L219) |

## iped.app.timelinegraph.dialog.IntervalDefinitionDialog$<anonymous@116>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L116) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.dialog.IntervalDefinitionDialog$<anonymous@129>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L129) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.dialog.IntervalDefinitionDialog$<anonymous@141>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L141) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.dialog.IntervalDefinitionDialog$<anonymous@152>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L152) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.dialog.IntervalDefinitionDialog$<anonymous@179>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L179) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.dialog.IntervalDefinitionDialog$<anonymous@194>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L194) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.dialog.IntervalDefinitionDialog$<anonymous@331>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L331) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.dialog.IntervalDefinitionDialog$<anonymous@73>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/dialog/IntervalDefinitionDialog.java#L73) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.popups.ChartPanelPopupMenu

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/ChartPanelPopupMenu.java#L16) · herda `JPopupMenu` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ipedChartPanel` | `IpedChartPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/ChartPanelPopupMenu.java#L17) |
| `applyFiltersMenu` | `JCheckBoxMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/ChartPanelPopupMenu.java#L19) |
| `syncSelectionMenu` | `JCheckBoxMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/ChartPanelPopupMenu.java#L20) |
| `clearAllFiltersMenu` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/ChartPanelPopupMenu.java#L21) |
| `resetGraphZoom` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/ChartPanelPopupMenu.java#L22) |
| `openIntervalsDialogMenu` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/ChartPanelPopupMenu.java#L24) |

## iped.app.timelinegraph.popups.DataItemPopupMenu

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/DataItemPopupMenu.java#L25) · herda `JPopupMenu` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `chartEntity` | `XYItemEntity` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/DataItemPopupMenu.java#L26) |
| `ipedChartPanel` | `IpedChartPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/DataItemPopupMenu.java#L27) |
| `highlightEventItens` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/DataItemPopupMenu.java#L29) |
| `highlightPeriodItens` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/DataItemPopupMenu.java#L30) |
| `checkEventItens` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/DataItemPopupMenu.java#L31) |
| `checkPeriodItens` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/DataItemPopupMenu.java#L32) |
| `entityList` | `List<XYItemEntity>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/DataItemPopupMenu.java#L34) |

Getters sem parâmetros (incluem propriedades computadas): [getChartEntity()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/DataItemPopupMenu.java#L56) → `XYItemEntity`.

## iped.app.timelinegraph.popups.LegendItemPopupMenu

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/LegendItemPopupMenu.java#L26) · herda `JPopupMenu` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ipedChartPanel` | `IpedChartPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/LegendItemPopupMenu.java#L27) |
| `hide` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/LegendItemPopupMenu.java#L28) |
| `show` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/LegendItemPopupMenu.java#L29) |
| `filter` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/LegendItemPopupMenu.java#L30) |
| `unfilter` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/LegendItemPopupMenu.java#L31) |
| `selectAll` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/LegendItemPopupMenu.java#L33) |
| `unselectAll` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/LegendItemPopupMenu.java#L34) |
| `checkItems` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/LegendItemPopupMenu.java#L36) |
| `uncheckItems` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/LegendItemPopupMenu.java#L37) |

## iped.app.timelinegraph.popups.PlotPopupMenu

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/PlotPopupMenu.java#L18) · herda `JPopupMenu` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `chartEntity` | `XYItemEntity` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/PlotPopupMenu.java#L19) |
| `resultsProvider` | `IMultiSearchResultProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/PlotPopupMenu.java#L20) |
| `date` | `Date` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/PlotPopupMenu.java#L21) |
| `sdf` | `SimpleDateFormat` | scalar-or-object | `new SimpleDateFormat("dd/MM/YYYY")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/PlotPopupMenu.java#L22) |
| `ipedChartPanel` | `IpedChartPanel` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/PlotPopupMenu.java#L23) |
| `openIntervalsDialogMenu` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/PlotPopupMenu.java#L25) |
| `filterBeforeMenu` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/PlotPopupMenu.java#L26) |
| `filterAfterMenu` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/PlotPopupMenu.java#L27) |
| `selectBeforeMenu` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/PlotPopupMenu.java#L28) |
| `selectAfterMenu` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/PlotPopupMenu.java#L29) |

## iped.app.timelinegraph.popups.SeriesAxisPopupMenu

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/SeriesAxisPopupMenu.java#L14) · herda `JPopupMenu` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ipedChartPanel` | `IpedChartPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/SeriesAxisPopupMenu.java#L16) |
| `donotBreak` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/SeriesAxisPopupMenu.java#L18) |
| `breakByBookmark` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/SeriesAxisPopupMenu.java#L19) |
| `breakByMetadata` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/SeriesAxisPopupMenu.java#L20) |
| `breakByCategory` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/SeriesAxisPopupMenu.java#L21) |
| `bg` | `ButtonGroup` | scalar-or-object | `new ButtonGroup()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/SeriesAxisPopupMenu.java#L23) |

## iped.app.timelinegraph.popups.TimePeriodSelectionPopupMenu

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L35) · herda `JPopupMenu` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `sdfMap` (static) | `HashMap<String, SimpleDateFormat>` | map | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L36) |
| `miMap` (static) | `HashMap<Class<? extends TimePeriod>, JTimePeriodMenuItem>` | map | `new HashMap<Class<? extends TimePeriod>, JTimePeriodMenuItem>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L37) |
| `ipedChartsPanel` | `IpedChartsPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L39) |
| `timePeriodGroup` | `ButtonGroup` | scalar-or-object | `new ButtonGroup()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L41) |
| `yearMenu` | `JTimePeriodMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L42) |
| `quarterMenu` | `JTimePeriodMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L43) |
| `monthMenu` | `JTimePeriodMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L44) |
| `weekMenu` | `JTimePeriodMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L45) |
| `dayMenu` | `JTimePeriodMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L46) |
| `hourMenu` | `JTimePeriodMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L47) |
| `minuteMenu` | `JTimePeriodMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L48) |
| `secondMenu` | `JTimePeriodMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L49) |

## iped.app.timelinegraph.popups.TimePeriodSelectionPopupMenu$<anonymous@209>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L209) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.popups.TimePeriodSelectionPopupMenu$<anonymous@221>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L221) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.popups.TimePeriodSelectionPopupMenu$JTimePeriodMenuItem

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L65) · herda `JRadioButtonMenuItem` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `timePeriodClass` | `Class<? extends TimePeriod>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L66) |

Getters sem parâmetros (incluem propriedades computadas): [getTimePeriodClass()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L73) → `Class<? extends TimePeriod>`.

## iped.app.timelinegraph.popups.TimePeriodSelectionPopupMenu$JTimezoneMenuItem

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L52) · herda `JRadioButtonMenuItem` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `tz` | `TimeZone` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L53) |

Getters sem parâmetros (incluem propriedades computadas): [getTimezone()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimePeriodSelectionPopupMenu.java#L60) → `TimeZone`.

## iped.app.timelinegraph.popups.TimelineFilterSelectionPopupMenu

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimelineFilterSelectionPopupMenu.java#L14) · herda `JPopupMenu` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `filterSelection` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimelineFilterSelectionPopupMenu.java#L15) |
| `selectItems` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimelineFilterSelectionPopupMenu.java#L16) |
| `continueSelection` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimelineFilterSelectionPopupMenu.java#L17) |
| `clearFilter` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimelineFilterSelectionPopupMenu.java#L18) |
| `ipedChartPanel` | `IpedChartPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimelineFilterSelectionPopupMenu.java#L19) |
| `dates` | `Date[]` | array | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimelineFilterSelectionPopupMenu.java#L20) |

Getters sem parâmetros (incluem propriedades computadas): [getDates()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/popups/TimelineFilterSelectionPopupMenu.java#L22) → `Date[]`.

## iped.app.timelinegraph.swingworkers.BitSetHighlightWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L26) · herda `CancelableWorker<Void, Void>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LogManager.getLogger(BitSetHighlightWorker.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L28) |
| `resultsProvider` | `IMultiSearchResultProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L30) |
| `domainAxis` | `IpedDateAxis` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L31) |
| `bs` | `RoaringBitmap` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L32) |
| `clearPreviousItemsHighlighted` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L33) |
| `progressDialog` | `ProgressDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L34) |
| `highlight` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L35) |
| `t` | `JTable` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L36) |
| `sliceSize` (static) | `int` | scalar-or-object | `1000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L85) |
| `count` | `Counter` | scalar-or-object | `new Counter()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L91) |

Getters sem parâmetros (incluem propriedades computadas): [getProgressNote()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L38) → `String`.

## iped.app.timelinegraph.swingworkers.BitSetHighlightWorker$Counter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L87) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `value` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L88) |

## iped.app.timelinegraph.swingworkers.BitSetHighlightWorker$SelectionSlice

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L93) · herda `—` · implementa `Runnable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `start` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L94) |
| `bs` | `RoaringBitmap` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L95) |
| `sem` | `Semaphore` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/BitSetHighlightWorker.java#L96) |

## iped.app.timelinegraph.swingworkers.CheckWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/CheckWorker.java#L15) · herda `HighlightWorker` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.timelinegraph.swingworkers.EventPeriodCheckWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/EventPeriodCheckWorker.java#L15) · herda `BitSetHighlightWorker` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getProgressNote()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/EventPeriodCheckWorker.java#L47) → `String`.

## iped.app.timelinegraph.swingworkers.HighlightWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/HighlightWorker.java#L23) · herda `BitSetHighlightWorker` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `start` | `Date` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/HighlightWorker.java#L24) |
| `end` | `Date` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/timelinegraph/swingworkers/HighlightWorker.java#L25) |

## iped.app.ui.App

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L190) · herda `JFrame` · implementa `WindowListener, IMultiSearchResultProvider, GUIProvider`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L194) |
| `triageGui` (static) | `boolean` | scalar-or-object | `System.getProperty("enableTriageGui") != null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L196) |
| `LOGGER` (static) | `Logger` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L198) |
| `logConfiguration` | `LogConfiguration` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L200) |
| `processingManager` | `Manager` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L202) |
| `ipedResult` | `IMultiSearchResult` | scalar-or-object | `new MultiSearchResult(new ItemId[0], new float[0])` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L204) |
| `appCase` | `IPEDMultiSource` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L206) |
| `filterManager` | `FilterManager` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L208) |
| `dialogBar` | `JDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L210) |
| `progressBar` | `JProgressBar` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L211) |
| `queryComboBox` | `JComboBox<String>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L212) |
| `filterComboBox` | `JComboBox<String>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L212) |
| `searchButton` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L213) |
| `optionsButton` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L213) |
| `updateCaseData` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L213) |
| `helpButton` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L213) |
| `exportToZip` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L213) |
| `checkBox` | `JCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L214) |
| `recursiveTreeList` | `JCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L214) |
| `filterDuplicates` | `JCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L214) |
| `resultsTable` | `JTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L215) |
| `resultTableListener` | `ResultTableListener` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L216) |
| `gallery` | `GalleryTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L217) |
| `hitsTable` | `HitsTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L218) |
| `appGraphAnalytics` | `AppGraphAnalytics` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L219) |
| `subItemTable` | `HitsTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L221) |
| `parentItemTable` | `HitsTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L221) |
| `duplicatesTable` | `HitsTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L221) |
| `referencesTable` | `HitsTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L221) |
| `referencedByTable` | `HitsTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L221) |
| `tree` | `JTree` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L222) |
| `bookmarksTree` | `JTree` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L222) |
| `categoryTree` | `JTree` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L222) |
| `aiFiltersTree` | `JTree` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L223) |
| `metadataPanel` | `MetadataPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L224) |
| `categoriesPanel` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L225) |
| `aiFiltersPanel` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L225) |
| `bookmarksPanel` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L225) |
| `evidencePanel` | `JPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L226) |
| `treeListener` | `TreeListener` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L227) |
| `categoryListener` | `CategoryTreeListener` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L228) |
| `aiFiltersListener` | `AIFiltersTreeListener` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L229) |
| `bookmarksListener` | `BookmarksTreeListener` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L230) |
| `timelineListener` | `TimelineListener` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L231) |
| `dockingControl` | `CControl` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L232) |
| `categoriesTabDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L233) |
| `aiFiltersTabDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L233) |
| `metadataTabDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L233) |
| `bookmarksTabDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L233) |
| `evidenceTabDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L233) |
| `rsTabDock` | `List<DefaultSingleCDockable>` | collection | `new ArrayList<DefaultSingleCDockable>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L234) |
| `tableTabDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L236) |
| `galleryTabDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L236) |
| `graphDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L236) |
| `hitsDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L237) |
| `subitemDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L237) |
| `parentDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L237) |
| `duplicateDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L237) |
| `referencesDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L237) |
| `referencedByDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L237) |
| `viewerDocks` | `List<DefaultSingleCDockable>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L239) |
| `viewerController` | `ViewerController` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L240) |
| `timelineButton` | `CCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L241) |
| `butSimSearch` | `CButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L242) |
| `butFaceSearch` | `CButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L242) |
| `galleryGrayButton` | `CCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L243) |
| `galleryBlurButton` | `CCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L244) |
| `defaultColor` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L246) |
| `defaultFocusedColor` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L247) |
| `defaultSelectedColor` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L248) |
| `hitsScroll` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L249) |
| `subItemScroll` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L249) |
| `parentItemScroll` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L249) |
| `duplicatesScroll` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L249) |
| `referencesScroll` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L249) |
| `referencedByScroll` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L249) |
| `viewerScroll` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L250) |
| `resultsScroll` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L250) |
| `galleryScroll` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L250) |
| `topPanel` | `JPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L251) |
| `clearAllFilters` | `ClearFilterButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L252) |
| `verticalLayout` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L253) |
| `resultsModel` | `ResultTableModel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L255) |
| `resultSortKeys` | `List<? extends SortKey>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L256) |
| `subItemModel` | `SubitemTableModel` | scalar-or-object | `new SubitemTableModel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L258) |
| `parentItemModel` | `ParentTableModel` | scalar-or-object | `new ParentTableModel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L259) |
| `duplicatesModel` | `DuplicatesTableModel` | scalar-or-object | `new DuplicatesTableModel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L260) |
| `referencesModel` | `ReferencingTableModel` | scalar-or-object | `new ReferencingTableModel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L261) |
| `referencedByModel` | `ReferencedByTableModel` | scalar-or-object | `new ReferencedByTableModel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L262) |
| `galleryModel` | `GalleryModel` | scalar-or-object | `new GalleryModel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L264) |
| `alertColor` | `Color` | scalar-or-object | `Color.RED` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L266) |
| `alertFocusedColor` | `Color` | scalar-or-object | `Color.RED` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L267) |
| `alertSelectedColor` | `Color` | scalar-or-object | `Color.RED` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L268) |
| `similarImageFilterPanel` | `SimilarImagesFilterPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L270) |
| `similarImagesQueryRefItem` | `IItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L271) |
| `similarImagesPrevSortKeys` | `List<? extends SortKey>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L272) |
| `similarFacesFilterPanel` | `SimilarFacesFilterPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L274) |
| `similarFacesRefItem` | `IItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L275) |
| `similarFacesPrevSortKeys` | `List<? extends SortKey>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L276) |
| `similarDocumentFilterer` | `SimilarDocumentFilterer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L277) |
| `casesPathFile` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L279) |
| `isMultiCase` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L280) |
| `status` | `JLabel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L281) |
| `resPath` (static) | `String` | scalar-or-object | `'/' + App.class.getPackageName().replace('.', '/') + '/'` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L283) |
| `FILTER_NO_FILTER` (static) | `String` | scalar-or-object | `"[" + Messages.getString("App.NoFilter") + "]"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L285) |
| `FILTER_CHECKED` (static) | `String` | scalar-or-object | `"[" + Messages.getString("App.Checked") + "]"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L286) |
| `SEARCH_TOOL_TIP` (static) | `String` | scalar-or-object | `Messages.getString("App.SearchBoxTip")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L287) |
| `MAX_HITS` (static) | `int` | scalar-or-object | `10000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L289) |
| `FRAG_SIZE` (static) | `int` | scalar-or-object | `100` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L291) |
| `TEXT_BREAK_SIZE` (static) | `int` | scalar-or-object | `1000000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L291) |
| `app` (static) | `App` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L293) |
| `appletListener` | `AppListener` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L295) |
| `resultSetViewerConfiguration` | `ResultSetViewerConfiguration` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L297) |
| `useVideoThumbsInGallery` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L299) |
| `lastSelectedSource` | `IPEDSource` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L301) |
| `lastSelectedDoc` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L303) |
| `autoDetectParser` | `StandardParser` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L305) |
| `fontStartTag` | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L307) |
| `query` | `Query` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L309) |
| `highlightTerms` | `Set<String>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L311) |
| `similarImagesFilterer` | `SimilarImagesQueryFilterer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L313) |
| `duplicatesFilterer` | `DuplicatesFilterer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L315) |
| `filtersPanel` | `FiltersPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L317) |
| `filtersTabDock` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L319) |
| `similarFacesSearchFilterer` | `SimilarFacesSearchFilterer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L321) |
| `categoriesDefaultColor` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1291) |
| `aiFiltersDefaultColor` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1292) |
| `metadataDefaultColor` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1293) |
| `evidenceDefaultColor` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1294) |
| `bookmarksDefaultColor` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1295) |
| `graphDefaultColor` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1296) |
| `tableDefaultColor` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1297) |
| `duplicateFilter` | `IResultSetFilter` | scalar-or-object | `new DuplicateFilter()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1879) |

Getters sem parâmetros (incluem propriedades computadas): [get()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L326) → `App`; [getLastSelectedDoc()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L337) → `int`; [getHighlightTerms()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L345) → `Set<String>`; [getAppListener()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L349) → `AppListener`; [getProcessingManager()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L353) → `Manager`; [getContextMenu()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L357) → `MenuClass`; [getLogConfiguration()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L363) → `LogConfiguration`; [getFontStartTag()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L367) → `String`; [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L417) → `Query`; [getAutoParser()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L425) → `StandardParser`; [getTextViewer()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L433) → `ATextViewer`; [getViewerController()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L437) → `ViewerController`; [getGalleryColCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1215) → `int`; [getResultSetViewerConfiguration()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1252) → `ResultSetViewerConfiguration`; [getResults()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1568) → `IMultiSearchResult`; [getResultsTable()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1572) → `JTable`; [getTreeListener()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1576) → `TreeListener`; [getSortColumn()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1616) → `String`; [getSortOrder()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1623) → `SortOrder`; [getIPEDSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1629) → `IIPEDSource`; [getColumnsManager()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1639) → `IColumnsManager`; [getLastSelectedSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1648) → `IPEDSource`; [getResultSetViewers()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1660) → `List<ResultSetViewer>`; [getSelectedBookmarks()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1664) → `Set<String>`; [getSelectedCategories()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1669) → `Set<String>`; [getFilterManager()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1744) → `FilterManager`; [getSimilarImagesQueryRefItem()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2084) → `IItem`; [getAppletListener()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2226) → `AppListener`.

## iped.app.ui.App$<anonymous@1002>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1002) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@1013>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1013) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@1022>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1022) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@1037>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1037) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@1042>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1042) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@1066>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1066) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@1124>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1124) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@1133>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1133) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@1157>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1157) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@1169>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1169) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@1180>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1180) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@1185>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1185) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@1201>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1201) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@399>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L399) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@625>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L625) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@724>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L724) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@724>$<anonymous@731>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L731) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-9020339124009415001L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L732) |

## iped.app.ui.App$<anonymous@753>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L753) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@761>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L761) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@776>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L776) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@843>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L843) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@888>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L888) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@984>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L984) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$<anonymous@994>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L994) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$DuplicateFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1865) · herda `—` · implementa `IResultSetFilter, IMutableFilter`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.App$DuplicatesFilterer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1881) · herda `—` · implementa `IResultSetFilterer`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1882) → `List`; [getFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1891) → `IFilter`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1900) → `boolean`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1905) → `boolean`.

## iped.app.ui.App$SearchFilterer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2024) · herda `—` · implementa `IQueryFilterer`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2025) → `List<IFilter>`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2050) → `boolean`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2065) → `boolean`; [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2070) → `Query`.

## iped.app.ui.App$SearchFilterer$<anonymous@2032>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2032) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `title` | `String` | scalar-or-object | `filterText` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2033) |

Getters sem parâmetros (incluem propriedades computadas): [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2035) → `Query`.

## iped.app.ui.App$SimilarDocumentFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2093) · herda `—` · implementa `IQueryFilter, IItemRef, IQuantifiableFilter`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `itemRef` | `IItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2094) |
| `itemRefId` | `IItemId` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2095) |
| `refName` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2096) |
| `filterPercent` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2097) |
| `query` | `Query` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2098) |

Getters sem parâmetros (incluem propriedades computadas): [getItemRef()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2106) → `IItem`; [getItemRefId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2111) → `IItemId`; [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2116) → `Query`; [getItem()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2124) → `IItem`; [getPercent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2136) → `int`; [getQuantityValue()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2148) → `int`.

## iped.app.ui.App$SimilarDocumentFilterer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2160) · herda `—` · implementa `IQueryFilterer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `item` | `IItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2162) |
| `itemId` | `IItemId` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2163) |
| `percent` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2164) |
| `filter` | `SimilarDocumentFilter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2165) |

Getters sem parâmetros (incluem propriedades computadas): [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2167) → `List<IFilter>`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2178) → `boolean`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2183) → `boolean`; [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2195) → `Query`; [getItem()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2206) → `IItem`; [getPercent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2216) → `int`.

## iped.app.ui.App$SimilarFacesSearchFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1919) · herda `—` · implementa `IResultSetFilter, IMiniaturizable, IItemRef, IQuantifiableFilter`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `itemRef` | `IItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1920) |
| `itemIdRef` | `IItemId` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1921) |
| `refName` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1922) |
| `img` | `BufferedImage` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1923) |
| `sfs` | `SimilarFacesSearch` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1924) |

Getters sem parâmetros (incluem propriedades computadas): [getThumb()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1954) → `BufferedImage`; [getItemRef()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1959) → `IItem`; [getItemRefId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1964) → `IItemId`; [getQuantityValue()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1969) → `int`.

## iped.app.ui.App$SimilarFacesSearchFilterer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1980) · herda `—` · implementa `IResultSetFilterer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `filter` | `SimilarFacesSearchFilter` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1981) |
| `itemRef` | `IItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1982) |

Getters sem parâmetros (incluem propriedades computadas): [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1984) → `List`; [getFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1998) → `IFilter`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2006) → `boolean`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L2011) → `boolean`.

## iped.app.ui.App$SimilarImageFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1748) · herda `—` · implementa `IQueryFilter, IResultSetFilter, IMiniaturizable, IItemRef`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `refItem` | `IItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1749) |
| `refItemId` | `IItemId` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1750) |
| `refName` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1751) |
| `img` | `BufferedImage` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1752) |
| `query` | `Query` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1753) |

Getters sem parâmetros (incluem propriedades computadas): [getThumb()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1793) → `BufferedImage`; [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1798) → `Query`; [getItemRef()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1803) → `IItem`; [getItemRefId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1808) → `IItemId`.

## iped.app.ui.App$SimilarImagesQueryFilterer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1814) · herda `—` · implementa `IQueryFilterer, IResultSetFilterer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `item` | `IItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1815) |
| `imageFilter` | `SimilarImageFilter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1816) |

Getters sem parâmetros (incluem propriedades computadas): [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1818) → `List`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1827) → `boolean`; [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1832) → `Query`; [getFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1840) → `IFilter`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1848) → `boolean`.

## iped.app.ui.App$SpaceKeyListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/App.java#L1719) · herda `KeyAdapter` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.AppListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppListener.java#L37) · herda `—` · implementa `ActionListener, MouseListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `searchText` | `String` | scalar-or-object | `"" ⇒` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppListener.java#L39) |
| `clearAllFilters` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppListener.java#L40) |
| `updateSearchBox` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppListener.java#L41) |

## iped.app.ui.AppMain

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppMain.java#L28) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `appLogFileName` (static) | `String` | scalar-or-object | `"IPED-SearchApp.log" ⇒ IPED-SearchApp.log` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppMain.java#L30) |
| `startUpControlClient` (static) | `StartUpControlClient` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppMain.java#L31) |
| `BUNDLED_JRE_VERSION` (static) | `String` | scalar-or-object | `"11.0.13" ⇒ 11.0.13` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppMain.java#L33) |
| `HOME_JRE_FOLDER` (static) | `String` | scalar-or-object | `".iped/jre-" + BUNDLED_JRE_VERSION ⇒ .iped/jre-11.0.13` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppMain.java#L35) |
| `casePath` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppMain.java#L37) |
| `testPath` | `File` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppMain.java#L40) |
| `isMultiCase` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppMain.java#L42) |
| `nolog` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppMain.java#L43) |
| `casesPathFile` | `File` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppMain.java#L44) |
| `libDir` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppMain.java#L45) |

## iped.app.ui.AppMain$<anonymous@262>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppMain.java#L262) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.AppMain$<anonymous@73>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AppMain.java#L73) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.ArrowAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryTable.java#L164) · herda `AbstractAction` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1876354716105372284L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryTable.java#L165) |
| `dir` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryTable.java#L166) |
| `shiftDown` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryTable.java#L167) |

## iped.app.ui.AutoCompleteColumns

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AutoCompleteColumns.java#L33) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.AutoCompleteKeyListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AutoCompleteColumns.java#L48) · herda `KeyAdapter` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `editor` | `JTextComponent` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AutoCompleteColumns.java#L49) |
| `last` | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AutoCompleteColumns.java#L50) |
| `pos` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AutoCompleteColumns.java#L51) |
| `lastIdx` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/AutoCompleteColumns.java#L51) |

## iped.app.ui.BaseTableModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BaseTableModel.java#L24) · herda `AbstractTableModel` · implementa `MouseListener, ListSelectionListener, SearchResultTableModel`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BaseTableModel.java#L26) |
| `sortResultsBy` | `String` | scalar-or-object | `BasicProps.NAME ⇒ name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BaseTableModel.java#L28) |
| `cleanBeforeListItems` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BaseTableModel.java#L29) |
| `results` | `LuceneSearchResult` | scalar-or-object | `new LuceneSearchResult(0)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BaseTableModel.java#L31) |
| `selectedIndex` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BaseTableModel.java#L32) |
| `refDoc` | `Document` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BaseTableModel.java#L33) |

Getters sem parâmetros (incluem propriedades computadas): [getColumnCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BaseTableModel.java#L40) → `int`; [getRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BaseTableModel.java#L45) → `int`; [getSearchResult()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BaseTableModel.java#L128) → `IMultiSearchResult`.

## iped.app.ui.BaseTableModel$<anonymous@171>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BaseTableModel.java#L171) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.BookMarkFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L212) · herda `—` · implementa `IResultSetFilter, IMutableFilter, IBitmapFilter`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `bookmark` | `Set<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L213) |

Getters sem parâmetros (incluem propriedades computadas): [getBitmap()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L228) → `RoaringBitmap[]`.

## iped.app.ui.BookmarksController

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksController.java#L16) · herda `—` · implementa `IBookmarksController`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `HISTORY_DIV` (static) | `String` | scalar-or-object | `Messages.getString("BookmarksController.HistoryDelimiter")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksController.java#L18) |
| `fileChooser` (static) | `JFileChooser` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksController.java#L20) |
| `multiSetting` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksController.java#L22) |
| `updatingHistory` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksController.java#L24) |

Getters sem parâmetros (incluem propriedades computadas): [isUpdatingHistory()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksController.java#L38) → `boolean`; [get()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksController.java#L42) → `BookmarksController`; [isMultiSetting()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksController.java#L56) → `boolean`.

## iped.app.ui.BookmarksController$<anonymous@96>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksController.java#L96) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.BookmarksManager

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L93) · herda `—` · implementa `ActionListener, ListSelectionListener, KeyListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(BookmarksManager.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L95) |
| `instance` (static) | `BookmarksManager` | scalar-or-object | `new BookmarksManager()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L97) |
| `maxBookmarkNameLength` (static) | `int` | scalar-or-object | `256` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L99) |
| `dialog` | `JDialog` | scalar-or-object | `new JDialog(App.get())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L101) |
| `msg` | `JLabel` | scalar-or-object | `new JLabel(Messages.getString("BookmarksManager.Dataset"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L102) |
| `highlighted` | `JRadioButton` | scalar-or-object | `new JRadioButton()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L103) |
| `checked` | `JRadioButton` | scalar-or-object | `new JRadioButton()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L104) |
| `group` | `ButtonGroup` | scalar-or-object | `new ButtonGroup()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L105) |
| `duplicates` | `JCheckBox` | scalar-or-object | `new JCheckBox()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L106) |
| `butAdd` | `JButton` | scalar-or-object | `new JButton(Messages.getString("BookmarksManager.Add"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L107) |
| `butRemove` | `JButton` | scalar-or-object | `new JButton(Messages.getString("BookmarksManager.Remove"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L108) |
| `butEdit` | `JButton` | scalar-or-object | `new JButton(Messages.getString("BookmarksManager.Edit"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L109) |
| `newBookmark` | `JTextFieldLimited` | scalar-or-object | `new JTextFieldLimited()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L110) |
| `comments` | `JTextArea` | scalar-or-object | `new JTextArea()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L111) |
| `butNew` | `JButton` | scalar-or-object | `new JButton(Messages.getString("BookmarksManager.New"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L112) |
| `butUpdateComment` | `JButton` | scalar-or-object | `new JButton(Messages.getString("BookmarksManager.Update"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L113) |
| `butDelete` | `JButton` | scalar-or-object | `new JButton(Messages.getString("BookmarksManager.Delete"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L114) |
| `listModel` | `DefaultListModel<BookmarkAndKey>` | scalar-or-object | `new DefaultListModel<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L115) |
| `list` | `JList<BookmarkAndKey>` | scalar-or-object | `new JList<>(listModel)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L116) |
| `scrollList` | `JScrollPane` | scalar-or-object | `new JScrollPane(list)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L117) |
| `keystrokeToBookmark` | `HashMap<KeyStroke, String>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L119) |

Getters sem parâmetros (incluem propriedades computadas): [get()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L121) → `BookmarksManager`; [isVisible()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L125) → `boolean`; [getEmptyDataHashes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L297) → `List<String>`; [getUniqueSelectedIds()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L530) → `ArrayList<IItemId>`; [hasSingleKeyShortcut()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L719) → `boolean`.

## iped.app.ui.BookmarksManager$<anonymous@232>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L232) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.BookmarksManager$<anonymous@567>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksManager.java#L567) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.BookmarksTreeListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L31) · herda `—` · implementa `TreeSelectionListener, TreeExpansionListener, IResultSetFilterer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `selection` | `HashSet<Object>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L32) |
| `updatingSelection` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L33) |
| `collapsed` | `long` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L34) |
| `clearing` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L35) |
| `definedFilters` | `HashMap<Object, IFilter>` | map | `new HashMap<Object, IFilter>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L37) |
| `noBookMarkFilter` | `NoBookMarkFilter` | scalar-or-object | `new NoBookMarkFilter()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L157) |

Getters sem parâmetros (incluem propriedades computadas): [getSelectedBookmarkNames()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L39) → `Set<String>`; [isRootSelected()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L43) → `boolean`; [isNoBookmarksSelected()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L47) → `boolean`; [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L159) → `List`; [getFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L180) → `IFilter`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L201) → `boolean`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L206) → `boolean`.

## iped.app.ui.BookmarksTreeModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeModel.java#L12) · herda `—` · implementa `TreeModel`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ROOT_NAME` (static) | `String` | scalar-or-object | `Messages.getString("BookmarksTreeModel.RootName")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeModel.java#L14) |
| `NO_BOOKMARKS_NAME` (static) | `String` | scalar-or-object | `Messages.getString("BookmarksTreeModel.NoBookmarks")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeModel.java#L15) |
| `ROOT` (static) | `BookmarkRoot` | scalar-or-object | `new BookmarkRoot()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeModel.java#L17) |
| `NO_BOOKMARKS` (static) | `NoBookmarks` | scalar-or-object | `new NoBookmarks()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeModel.java#L18) |
| `bookmarks` | `Set<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeModel.java#L20) |

Getters sem parâmetros (incluem propriedades computadas): [getRoot()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeModel.java#L34) → `Object`.

## iped.app.ui.BookmarksTreeModel$BookmarkRoot

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeModel.java#L22) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.BookmarksTreeModel$NoBookmarks

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeModel.java#L28) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.CaseSearchFilterListener

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearchFilterListener.java#L3) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.CaseSearcherFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L55) · herda `CancelableWorker<MultiSearchResult, Object>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(CaseSearcherFilter.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L56) |
| `listeners` | `ArrayList<CaseSearchFilterListener>` | collection | `new ArrayList<CaseSearchFilterListener>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L57) |
| `unionsArray` | `RoaringBitmap[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L58) |
| `excludeUnionsArray` | `RoaringBitmap[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L59) |
| `allItemsCache` (static) | `SoftReference<MultiSearchResult>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L61) |
| `ipedCase` (static) | `IPEDSource` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L62) |
| `threadPool` | `ExecutorService` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L64) |
| `numFilters` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L66) |
| `queryText` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L68) |
| `query` | `Query` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L69) |
| `searcher` | `IPEDSearcher` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L70) |
| `filterManager` | `FilterManager` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L71) |
| `result` | `MultiSearchResult` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L136) |
| `applyUIFilters` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L137) |

Getters sem parâmetros (incluem propriedades computadas): [getDoneResult()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L139) → `MultiSearchResult`; [getNumFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L314) → `int`; [getSearcher()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L322) → `IPEDSearcher`; [getQueryText()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L330) → `String`; [getThreadPool()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CaseSearcherFilter.java#L342) → `ExecutorService`.

## iped.app.ui.CategoryTreeCellRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeCellRenderer.java#L29) · herda `DefaultTreeCellRenderer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeCellRenderer.java#L31) |

## iped.app.ui.CategoryTreeListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeListener.java#L30) · herda `—` · implementa `TreeSelectionListener, TreeExpansionListener, IQueryFilterer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `query` | `BooleanQuery` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeListener.java#L32) |
| `categoryList` | `LinkedHashSet<Category>` | collection | `new LinkedHashSet<Category>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeListener.java#L33) |
| `selection` | `HashSet<TreePath>` | collection | `new HashSet<TreePath>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeListener.java#L34) |
| `root` | `TreePath` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeListener.java#L35) |
| `collapsed` | `long` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeListener.java#L36) |
| `clearing` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeListener.java#L37) |

Getters sem parâmetros (incluem propriedades computadas): [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeListener.java#L39) → `Query`; [getSelection()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeListener.java#L109) → `HashSet<TreePath>`; [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeListener.java#L113) → `List<IFilter>`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeListener.java#L144) → `boolean`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeListener.java#L153) → `boolean`.

## iped.app.ui.CategoryTreeListener$<anonymous@117>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeListener.java#L117) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeListener.java#L118) → `Query`.

## iped.app.ui.CategoryTreeModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeModel.java#L17) · herda `—` · implementa `TreeModel`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `rootName` (static) | `String` | scalar-or-object | `Messages.getString("CategoryTreeModel.RootName")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeModel.java#L19) |
| `root` | `Category` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeModel.java#L21) |
| `listeners` | `List<TreeModelListener>` | collection | `new ArrayList<TreeModelListener>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeModel.java#L23) |

Getters sem parâmetros (incluem propriedades computadas): [getRoot()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeModel.java#L101) → `Object`.

## iped.app.ui.CategoryTreeModel$<anonymous@47>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CategoryTreeModel.java#L47) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.ClearFilterButton

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ClearFilterButton.java#L13) · herda `JButton` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ClearFilterButton.java#L18) |
| `oneFilter` | `String` | scalar-or-object | `Messages.getString("App.ClearFilter")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ClearFilterButton.java#L20) |
| `manyFilters` | `String` | scalar-or-object | `Messages.getString("App.ClearFilters")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ClearFilterButton.java#L21) |
| `alertBackground` | `Color` | scalar-or-object | `Color.RED` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ClearFilterButton.java#L23) |
| `alertForeground` | `Color` | scalar-or-object | `Color.WHITE` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ClearFilterButton.java#L24) |
| `defaultBackground` | `Color` | scalar-or-object | `this.getBackground()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ClearFilterButton.java#L25) |
| `defaultForeground` | `Color` | scalar-or-object | `this.getForeground()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ClearFilterButton.java#L26) |
| `listeners` | `List<ClearFilterListener>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ClearFilterButton.java#L28) |

## iped.app.ui.ClearFilterButton$ClearAction

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ClearFilterButton.java#L55) · herda `—` · implementa `ActionListener`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.CombinedFilterTreeModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CombinedFilterTreeModel.java#L11) · herda `—` · implementa `TreeModel`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `rootName` | `String` | scalar-or-object | `"Filters" ⇒ Filters` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CombinedFilterTreeModel.java#L13) |
| `filterers` | `IFilterer[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CombinedFilterTreeModel.java#L14) |

Getters sem parâmetros (incluem propriedades computadas): [getRoot()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CombinedFilterTreeModel.java#L22) → `Object`; [getRootName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CombinedFilterTreeModel.java#L104) → `String`.

## iped.app.ui.ComboFilterer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L446) · herda `—` · implementa `IQueryFilterer, IResultSetFilterer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `comboFilter` | `JComboBox<String>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L447) |
| `fm` | `FilterManager` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L448) |

Getters sem parâmetros (incluem propriedades computadas): [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L455) → `List<IFilter>`; [getFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L502) → `IFilter`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L510) → `boolean`; [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L515) → `Query`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L533) → `boolean`.

## iped.app.ui.ComboFilterer$<anonymous@460>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L460) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `filterName` | `String` | scalar-or-object | `(String)comboFilter.getSelectedItem()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L461) |
| `filterExpression` | `String` | scalar-or-object | `fm.getFilterExpression((String)comboFilter.getSelectedItem())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L462) |
| `query` | `Query` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L463) |

Getters sem parâmetros (incluem propriedades computadas): [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L465) → `Query`.

## iped.app.ui.ComboFilterer$CheckedFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L490) · herda `—` · implementa `IResultSetFilter, IMutableFilter`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.CopyFiles

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CopyFiles.java#L42) · herda `SwingWorker<Boolean, Integer>` · implementa `PropertyChangeListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(CopyFiles.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CopyFiles.java#L44) |
| `uniqueIds` | `ArrayList<IItemId>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CopyFiles.java#L46) |
| `dir` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CopyFiles.java#L47) |
| `subdir` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CopyFiles.java#L47) |
| `progressMonitor` | `ProgressMonitor` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CopyFiles.java#L48) |

## iped.app.ui.CopyProperties

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CopyProperties.java#L41) · herda `SwingWorker<Boolean, Integer>` · implementa `PropertyChangeListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `uniqueIds` | `ArrayList<Integer>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CopyProperties.java#L43) |
| `fields` | `ArrayList<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CopyProperties.java#L44) |
| `progressMonitor` | `ProgressMonitor` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CopyProperties.java#L45) |
| `file` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CopyProperties.java#L46) |
| `total` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/CopyProperties.java#L47) |

## iped.app.ui.DuplicatesTableModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/DuplicatesTableModel.java#L38) · herda `BaseTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/DuplicatesTableModel.java#L40) |

## iped.app.ui.DynamicDuplicateFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/DynamicDuplicateFilter.java#L18) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ipedCase` (static) | `IPEDMultiSource` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/DynamicDuplicateFilter.java#L20) |
| `ordSet` | `BitSet` | scalar-or-object | `new BitSet(1 << 23)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/DynamicDuplicateFilter.java#L22) |

## iped.app.ui.ExportFileTree

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L58) · herda `CancelableWorker` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ExportFileTree.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L60) |
| `baseDocId` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L62) |
| `onlyChecked` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L63) |
| `toZip` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L63) |
| `baseDir` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L64) |
| `error` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L65) |
| `total` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L67) |
| `progress` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L67) |
| `progressDialog` | `ProgressDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L68) |
| `parentCache` | `HashMap<Integer, Object>` | map | `new HashMap<Integer, Object>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L70) |
| `zaos` | `ZipArchiveOutputStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L72) |
| `hos` | `HashingOutputStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L73) |
| `buf` | `byte[]` | array | `new byte[8 * 1024 * 1024]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L74) |
| `root` (static) | `Node` | scalar-or-object | `(Node)App.get().tree.getModel().getRoot()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L76) |

## iped.app.ui.ExportFileTree$<anonymous@307>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L307) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.ExportFileTree$<anonymous@380>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L380) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFileTree.java#L384) |

## iped.app.ui.ExportFilesToZip

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFilesToZip.java#L47) · herda `SwingWorker<Boolean, Integer>` · implementa `PropertyChangeListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ExportFilesToZip.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFilesToZip.java#L49) |
| `uniqueIds` | `ArrayList<ItemId>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFilesToZip.java#L51) |
| `file` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFilesToZip.java#L52) |
| `subdir` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFilesToZip.java#L52) |
| `progressMonitor` | `ProgressMonitor` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFilesToZip.java#L53) |
| `hos` | `HashingOutputStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFilesToZip.java#L54) |
| `error` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportFilesToZip.java#L55) |

## iped.app.ui.ExportIndexedTerms

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportIndexedTerms.java#L20) · herda `CancelableWorker<Boolean, Integer>` · implementa `PropertyChangeListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `progressMonitor` | `ProgressDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportIndexedTerms.java#L22) |
| `atomicReader` | `LeafReader` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportIndexedTerms.java#L23) |
| `file` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportIndexedTerms.java#L24) |
| `total` | `long` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExportIndexedTerms.java#L25) |

## iped.app.ui.ExternalFileOpen

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExternalFileOpen.java#L19) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ExternalFileOpen.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExternalFileOpen.java#L21) |

## iped.app.ui.ExternalFileOpen$<anonymous@24>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ExternalFileOpen.java#L24) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.FileProcessor

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FileProcessor.java#L53) · herda `CancelableWorker<Void, Void>` · implementa `IFileProcessor`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(FileProcessor.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FileProcessor.java#L54) |
| `STATUS_LENGTH` (static) | `int` | scalar-or-object | `200` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FileProcessor.java#L56) |
| `parsingTask` (static) | `FileProcessor` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FileProcessor.java#L57) |
| `lock` (static) | `Object` | scalar-or-object | `new Object()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FileProcessor.java#L58) |
| `openEvidenceLock` (static) | `Object` | scalar-or-object | `new Object()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FileProcessor.java#L58) |
| `dataSourceOpened` (static) | `HashSet<String>` | collection | `new HashSet<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FileProcessor.java#L59) |
| `doc` | `Document` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FileProcessor.java#L61) |
| `docId` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FileProcessor.java#L62) |
| `listRelated` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FileProcessor.java#L63) |
| `lastItem` (static) | `IItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FileProcessor.java#L64) |

## iped.app.ui.FileProcessor$<anonymous@227>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FileProcessor.java#L227) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.FileProcessor$<anonymous@250>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FileProcessor.java#L250) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.FilterManager

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L64) · herda `—` · implementa `ActionListener, ListSelectionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `cachedFilterBitsets` | `HashMap<IFilter, RoaringBitmap[]>` | map | `new HashMap<IFilter, RoaringBitmap[]>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L65) |
| `useCachedBitmaps` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L66) |
| `queryFilterers` | `List<IQueryFilterer>` | collection | `new ArrayList<IQueryFilterer>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L68) |
| `resultSetFilterers` | `List<IResultSetFilterer>` | collection | `new ArrayList<IResultSetFilterer>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L69) |
| `filterers` | `LinkedHashMap<IFilterer, Boolean>` | map | `new LinkedHashMap<IFilterer, Boolean>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L70) |
| `userFilters` (static) | `File` | scalar-or-object | `getGlobalFilterFile()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L72) |
| `defaultFilter` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L73) |
| `filters` | `UTF8Properties` | scalar-or-object | `new UTF8Properties()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L75) |
| `localizationMap` | `HashMap<String, String>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L76) |
| `updatingCombo` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L77) |
| `comboFilter` | `JComboBox<String>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L78) |
| `skipComboFilterConditions` | `Map<String, Boolean>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L79) |
| `dialog` | `JDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L81) |
| `labFilters` | `JLabel` | scalar-or-object | `new JLabel(Messages.getString("FilterManager.Filters"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L83) |
| `labExpr` | `JLabel` | scalar-or-object | `new JLabel(Messages.getString("FilterManager.Expresion"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L84) |
| `butSave` | `JButton` | scalar-or-object | `new JButton(Messages.getString("FilterManager.Save"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L86) |
| `butNew` | `JButton` | scalar-or-object | `new JButton(Messages.getString("FilterManager.New"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L87) |
| `butDelete` | `JButton` | scalar-or-object | `new JButton(Messages.getString("FilterManager.Delete"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L88) |
| `listModel` | `DefaultListModel<String>` | scalar-or-object | `new DefaultListModel<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L90) |
| `list` | `JList<String>` | scalar-or-object | `new JList<String>(listModel)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L91) |
| `scrollList` | `JScrollPane` | scalar-or-object | `new JScrollPane(list)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L92) |
| `expression` | `JTextArea` | scalar-or-object | `new JTextArea()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L94) |
| `scrollExpression` | `JScrollPane` | scalar-or-object | `new JScrollPane(expression)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L95) |
| `defaultColor` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L96) |
| `cf` | `ComboFilterer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L97) |

Getters sem parâmetros (incluem propriedades computadas): [getGlobalFilterFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L99) → `File`; [isUpdatingFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L283) → `boolean`; [getQueryFilterers()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L328) → `List<IQueryFilterer>`; [getResultSetFilterers()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L332) → `List<IResultSetFilterer>`; [getFilterers()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L346) → `Set<IFilterer>`.

## iped.app.ui.FilterManager$FilterComparator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FilterManager.java#L108) · herda `—` · implementa `Comparator<String>`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.FiltererMenu

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltererMenu.java#L18) · herda `JPopupMenu` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `clearMenuitem` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltererMenu.java#L19) |
| `selected` | `Object` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltererMenu.java#L20) |
| `gotToRefMenuItem` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltererMenu.java#L21) |
| `sliderMenuItem` | `SliderMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltererMenu.java#L22) |
| `CLEAR_FILTERS_STR` (static) | `String` | scalar-or-object | `Messages.get("FiltererMenu.clearFilters")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltererMenu.java#L24) |
| `GOTO_ITEM_STR` (static) | `String` | scalar-or-object | `Messages.get("FiltererMenu.goToItem")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltererMenu.java#L25) |
| `REFERENCED_ITEM_NOT_IN_RS` (static) | `String` | scalar-or-object | `Messages.get("FiltererMenu.ItemNotInRS")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltererMenu.java#L26) |

## iped.app.ui.FiltersPanel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L44) · herda `JPanel` · implementa `ClearFilterListener, IQueryFilterer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `filtersTree` | `JTree` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L46) |
| `filtersTreePane` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L47) |
| `structuredFiltererTree` | `JTree` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L48) |
| `structuredFiltererTreePane` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L49) |
| `splitPane` | `JSplitPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L50) |
| `combinedFilterer` | `CombinedFilterer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L52) |
| `operandMenu` | `OperandPopupMenu` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L53) |
| `filterManager` | `FilterManager` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L54) |
| `invertUrl` | `URL` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L55) |
| `invertIcon` | `ImageIcon` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L56) |
| `intersectionIcon` | `ImageIcon` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L57) |
| `combinationIcon` | `ImageIcon` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L58) |
| `ckStructuredFilterer` | `JCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L59) |
| `filtererMenu` | `FiltererMenu` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L60) |
| `lastClickedPath` | `TreePath` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L62) |

Getters sem parâmetros (incluem propriedades computadas): [getLastClickedPath()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L71) → `TreePath`; [getCombinedFilterer()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L305) → `CombinedFilterer`; [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L309) → `List<IFilter>`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L316) → `boolean`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L323) → `boolean`; [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L329) → `Query`.

## iped.app.ui.FiltersPanel$<anonymous@100>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L100) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.FiltersPanel$<anonymous@106>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L106) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.FiltersPanel$<anonymous@130>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L130) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `nlabel` | `JLabel` | scalar-or-object | `new JLabel(invertIcon)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L132) |
| `p` | `JPanel` | scalar-or-object | `new JPanel(new BorderLayout())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L133) |

## iped.app.ui.FiltersPanel$<anonymous@179>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L179) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.FiltersPanel$<anonymous@210>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L210) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.FiltersPanel$<anonymous@244>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L244) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.FiltersPanel$<anonymous@78>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L78) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.FiltersPanel$<anonymous@86>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersPanel.java#L86) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.FiltersTreeModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersTreeModel.java#L13) · herda `—` · implementa `TreeModel`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `rootName` | `String` | scalar-or-object | `"Filters" ⇒ Filters` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersTreeModel.java#L15) |
| `filterers` | `IFilterer[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersTreeModel.java#L16) |
| `childrenCache` | `HashMap<Object, List<Object>>` | map | `new HashMap<Object, List<Object>>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersTreeModel.java#L17) |

Getters sem parâmetros (incluem propriedades computadas): [getRoot()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/FiltersTreeModel.java#L23) → `Object`.

## iped.app.ui.GalleryCellEditor

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellEditor.java#L41) · herda `AbstractCellEditor` · implementa `TableCellEditor, ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellEditor.java#L43) |
| `row` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellEditor.java#L45) |
| `col` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellEditor.java#L45) |
| `top` | `JPanel` | scalar-or-object | `new JPanel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellEditor.java#L46) |
| `panel` | `JPanel` | scalar-or-object | `new JPanel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellEditor.java#L46) |
| `label` | `GalleryThumbLabel` | scalar-or-object | `new GalleryThumbLabel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellEditor.java#L47) |
| `cLabel` | `JLabel` | scalar-or-object | `new JLabel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellEditor.java#L48) |
| `check` | `JCheckBox` | scalar-or-object | `new JCheckBox()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellEditor.java#L49) |
| `selBorder` | `Border` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellEditor.java#L50) |
| `selColor` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellEditor.java#L51) |
| `background` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellEditor.java#L52) |

Getters sem parâmetros (incluem propriedades computadas): [getCellEditorValue()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellEditor.java#L84) → `Object`.

## iped.app.ui.GalleryCellRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L44) · herda `—` · implementa `TableCellRenderer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `top` | `JPanel` | scalar-or-object | `new JPanel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L46) |
| `panel` | `JPanel` | scalar-or-object | `new JPanel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L46) |
| `label` | `GalleryThumbLabel` | scalar-or-object | `new GalleryThumbLabel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L47) |
| `cLabel` | `JLabel` | scalar-or-object | `new JLabel()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L48) |
| `check` | `JCheckBox` | scalar-or-object | `new JCheckBox()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L49) |
| `selBorder` | `Border` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L50) |
| `border` | `Border` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L51) |
| `selColor` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L52) |
| `color` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L53) |
| `background` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L54) |

## iped.app.ui.GalleryListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryListener.java#L32) · herda `—` · implementa `ListSelectionListener, MouseListener, KeyListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `cellEditor` | `GalleryCellEditor` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryListener.java#L34) |
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ResultTableListener.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryListener.java#L35) |

Getters sem parâmetros (incluem propriedades computadas): [getCellEditor()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryListener.java#L116) → `GalleryCellEditor`.

## iped.app.ui.GalleryModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L63) · herda `AbstractTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L65) |
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(GalleryModel.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L67) |
| `MAX_TSK_POOL_SIZE` (static) | `int` | scalar-or-object | `20` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L73) |
| `defaultColCount` (static) | `int` | scalar-or-object | `10` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L75) |
| `blurIntensity` (static) | `double` | scalar-or-object | `0.02` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L77) |
| `colCount` | `int` | scalar-or-object | `defaultColCount` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L79) |
| `galleryThreads` | `int` | scalar-or-object | `1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L80) |
| `logRendering` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L81) |
| `imgThumbTask` | `ImageThumbTask` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L82) |
| `maxCacheSize` (static) | `int` | scalar-or-object | `1000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L84) |
| `cache` | `Map<IItemId, GalleryValue>` | map | `new LinkedHashMap<IItemId, GalleryValue>(){ private static final long serialVersionUID = 1L; protected boolean removeEldestEntry(Map.Entry<IItemId, GalleryValue> eldest) { return size() > maxCacheSize; } }` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L85) |
| `emptyValue` (static) | `GalleryValue` | scalar-or-object | `new GalleryValue("", null, null)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L93) |
| `errorIcon` | `ErrorIcon` | scalar-or-object | `new ErrorIcon()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L95) |
| `errorImg` (static) | `BufferedImage` | scalar-or-object | `new BufferedImage(1, 1, BufferedImage.TYPE_BYTE_BINARY)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L96) |
| `unsupportedIcon` (static) | `ImageIcon` | scalar-or-object | `new ImageIcon()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L97) |
| `executor` | `ExecutorService` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L98) |
| `externalImageConverter` | `ExternalImageConverter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L99) |
| `blurFilter` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L101) |
| `grayFilter` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L102) |

Getters sem parâmetros (incluem propriedades computadas): [getBlurFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L104) → `boolean`; [getGrayFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L108) → `boolean`; [getColumnCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L126) → `int`; [getRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L135) → `int`; [getThumbSize()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L161) → `int`.

## iped.app.ui.GalleryModel$<anonymous@204>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L204) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.GalleryModel$<anonymous@204>$<anonymous@326>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L326) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.GalleryModel$<anonymous@85>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L85) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryModel.java#L86) |

## iped.app.ui.GalleryTable

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryTable.java#L17) · herda `JTable` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryTable.java#L19) |
| `anchor` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryTable.java#L21) |
| `lead` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryTable.java#L21) |
| `selectedCells` | `BitSet` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryTable.java#L22) |

Getters sem parâmetros (incluem propriedades computadas): [getLeadSelectionIndex()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryTable.java#L102) → `int`; [getSelectedCells()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryTable.java#L114) → `int[]`.

## iped.app.ui.GalleryThumbLabel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L128) · herda `JLabel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L129) |
| `maxEnlargeFactor` (static) | `double` | scalar-or-object | `2` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L133) |
| `unsupportedIconText` (static) | `String` | scalar-or-object | `"<html><center>" + Messages.getString("UnsupportedIcon.Unavailable") + "</center></html>"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L135) |
| `warningColor` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L138) |
| `value` | `GalleryValue` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L140) |
| `renderingHints` (static) | `RenderingHints` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryCellRenderer.java#L142) |

## iped.app.ui.GalleryValue

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryValue.java#L27) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `name` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryValue.java#L29) |
| `icon` | `Icon` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryValue.java#L30) |
| `id` | `IItemId` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryValue.java#L31) |
| `image` | `BufferedImage` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryValue.java#L32) |
| `unsupportedType` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/GalleryValue.java#L33) |

## iped.app.ui.HashDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/HashDialog.java#L11) · herda `JDialog` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/HashDialog.java#L16) |

## iped.app.ui.HitsTableListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/HitsTableListener.java#L31) · herda `—` · implementa `ListSelectionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `lastSelectedRow` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/HitsTableListener.java#L33) |
| `resizer` | `JTextPane` | scalar-or-object | `new JTextPane()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/HitsTableListener.java#L34) |
| `autoSelect` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/HitsTableListener.java#L35) |

## iped.app.ui.IconManager

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L42) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `defaultSize` (static) | `int` | scalar-or-object | `18` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L44) |
| `defaultGallerySize` (static) | `int` | scalar-or-object | `24` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L45) |
| `defaultCategorySize` (static) | `int` | scalar-or-object | `20` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L46) |
| `ICON_EXTENSION` (static) | `String` | scalar-or-object | `".png" ⇒ .png` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L48) |
| `initialSizes` (static) | `int[]` | array | `UiIconSize.loadUserSetting()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L50) |
| `currentIconSize` (static) | `int` | scalar-or-object | `initialSizes[2]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L51) |
| `catIconMap` (static) | `Map<String, QualityIcon>` | map | `loadIconsFromJar("cat", initialSizes[0])` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L53) |
| `filterIconMap` (static) | `Map<String, QualityIcon>` | map | `loadIconsFromJar("filter", initialSizes[0])` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L54) |
| `filterSmallIconMap` (static) | `Map<String, QualityIcon>` | map | `loadIconsFromJar("filter", smallSize(initialSizes[0]))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L55) |
| `filterDisabledIconMap` (static) | `Map<String, QualityIcon>` | map | `loadIconsFromJar("filter", initialSizes[0], false)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L56) |
| `extIconMap` (static) | `Map<String, QualityIcon>` | map | `loadIconsFromJar("file", currentIconSize)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L58) |
| `treeIconMap` (static) | `Map<String, QualityIcon>` | map | `loadIconsFromJar("tree", currentIconSize)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L59) |
| `mimeIconMap` (static) | `Map<String, QualityIcon>` | map | `initMimeToIconMap(currentIconSize)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L60) |
| `extIconMapGallery` (static) | `Map<String, QualityIcon>` | map | `initIconsMapSize(extIconMap, initialSizes[1])` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L62) |
| `mimeIconMapGallery` (static) | `Map<String, QualityIcon>` | map | `initIconsMapSize(mimeIconMap, initialSizes[1])` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L63) |
| `treeIconMapGallery` (static) | `Map<String, QualityIcon>` | map | `initIconsMapSize(treeIconMap, initialSizes[1])` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L64) |
| `folderOpenedKey` (static) | `String` | scalar-or-object | `"folder-opened" ⇒ folder-opened` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L66) |
| `folderClosedKey` (static) | `String` | scalar-or-object | `"folder-closed" ⇒ folder-closed` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L67) |
| `diskKey` (static) | `String` | scalar-or-object | `"drive" ⇒ drive` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L68) |
| `fileKey` (static) | `String` | scalar-or-object | `"file" ⇒ file` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L69) |
| `defaultCategoryIcon` (static) | `QualityIcon` | scalar-or-object | `catIconMap.get("blank")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L71) |

Getters sem parâmetros (incluem propriedades computadas): [getDiskIcon()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L108) → `Icon`; [getDiskIconGallery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L112) → `Icon`; [getFolderIcon()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L116) → `Icon`; [getFolderIconGallery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L124) → `Icon`; [getIconSize()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/IconManager.java#L774) → `int`.

## iped.app.ui.KeywordListImporter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/KeywordListImporter.java#L19) · herda `CancelableWorker` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `PREFIX` (static) | `String` | scalar-or-object | `Messages.getString("KeywordListImporter.BookmarkPrefix")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/KeywordListImporter.java#L21) |
| `progress` | `ProgressDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/KeywordListImporter.java#L23) |
| `keywords` | `ArrayList<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/KeywordListImporter.java#L24) |
| `result` | `ArrayList<String>` | collection | `new ArrayList<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/KeywordListImporter.java#L24) |
| `errors` | `ArrayList<String>` | collection | `new ArrayList<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/KeywordListImporter.java#L24) |
| `addBookMarkList` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/KeywordListImporter.java#L25) |
| `addBookMarkWords` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/KeywordListImporter.java#L26) |
| `fileName` | `String` | scalar-or-object | `"" ⇒` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/KeywordListImporter.java#L27) |

## iped.app.ui.KeywordListImporter$<anonymous@85>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/KeywordListImporter.java#L85) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.MenuClass

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L45) · herda `JPopupMenu` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L47) |
| `exportHighlighted` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `copyHighlighted` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `checkHighlighted` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `uncheckHighlighted` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `readHighlighted` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `unreadHighlighted` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `exportChecked` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `copyChecked` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `saveBookmarks` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `loadBookmarks` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `checkHighlightedAndSubItems` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `uncheckHighlightedAndSubItems` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `checkHighlightedAndParent` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `uncheckHighlightedAndParent` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `checkHighlightedAndReferences` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `uncheckHighlightedAndReferences` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `checkHighlightedAndReferencedBy` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `uncheckHighlightedAndReferencedBy` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `changeGalleryColCount` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `defaultLayout` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `changeLayout` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `previewScreenshot` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `manageBookmarks` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `clearSearchHistory` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `importKeywords` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `navigateToParent` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `exportTerms` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `manageFilters` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `manageColumns` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `exportCheckedToZip` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `exportCheckedTreeToZip` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `exportTree` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `exportTreeChecked` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `similarDocs` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `openViewfile` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `createReport` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `openBfacClient` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `resetColLayout` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `lastColLayout` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `saveColLayout` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `addToGraph` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `navigateToParentChat` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `pinFirstColumns` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `similarImagesCurrent` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `similarImagesExternal` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `similarFacesCurrent` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `similarFacesExternal` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `toggleTimelineView` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `uiZoom` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `catIconSize` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `savePanelsLayout` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `loadPanelsLayout` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L49) |
| `menuListener` | `MenuListener` | scalar-or-object | `new MenuListener(this)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L55) |
| `isTreeMenu` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L56) |
| `similarFacesExternalEnabled` | `boolean` | scalar-or-object | `SimilarFacesFilterActions.isExternalSearchEnabled()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L58) |

## iped.app.ui.MenuClass$<anonymous@249>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuClass.java#L249) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.MenuListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuListener.java#L69) · herda `—` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(MenuListener.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuListener.java#L71) |
| `CSV` (static) | `String` | scalar-or-object | `".csv" ⇒ .csv` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuListener.java#L73) |
| `fileChooser` (static) | `JFileChooser` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuListener.java#L74) |
| `fileChooserImportKeywords` (static) | `JFileChooser` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuListener.java#L74) |
| `checkBookMarkList` (static) | `JCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuListener.java#L75) |
| `checkBookMarkWords` (static) | `JCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuListener.java#L76) |
| `defaultFilter` | `FileFilter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuListener.java#L78) |
| `csvFilter` | `FileFilter` | scalar-or-object | `new Filtro()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuListener.java#L78) |
| `menu` | `MenuClass` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuListener.java#L79) |

## iped.app.ui.MenuListener$<anonymous@515>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuListener.java#L515) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.MenuListener$Filtro

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuListener.java#L151) · herda `FileFilter` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getDescription()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuListener.java#L165) → `String`.

## iped.app.ui.MenuListener$SpinnerListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MenuListener.java#L552) · herda `—` · implementa `ChangeListener`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.Messages

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/Messages.java#L12) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `BUNDLE_NAME` (static) | `String` | scalar-or-object | `"iped-desktop-messages" ⇒ iped-desktop-messages` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/Messages.java#L14) |
| `RESOURCE_BUNDLE` (static) | `ResourceBundle` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/Messages.java#L16) |
| `TOOLTIP_NAME_SUFFIX` (static) | `String` | scalar-or-object | `".tooltip" ⇒ .tooltip` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/Messages.java#L17) |

## iped.app.ui.MessagesFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MessagesFilter.java#L8) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `BUNDLE_NAME` (static) | `String` | scalar-or-object | `"iped-filters" ⇒ iped-filters` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MessagesFilter.java#L10) |
| `RESOURCE_BUNDLE` (static) | `ResourceBundle` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MessagesFilter.java#L12) |

## iped.app.ui.MetadataPanel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L72) · herda `JPanel` · implementa `ActionListener, ListSelectionListener, ChangeListener, IResultSetFilterer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(MetadataPanel.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L74) |
| `RES_PATH` (static) | `String` | scalar-or-object | `"/" + MetadataPanel.class.getPackageName().replace('.', '/') + '/'` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L76) |
| `SORT_COUNT` (static) | `String` | scalar-or-object | `Messages.getString("MetadataPanel.Hits")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L77) |
| `SORT_ALFANUM` (static) | `String` | scalar-or-object | `Messages.getString("MetadataPanel.AlphaNumeric")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L78) |
| `LINEAR_SCALE` (static) | `String` | scalar-or-object | `Messages.getString("MetadataPanel.Linear")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L79) |
| `LOG_SCALE` (static) | `String` | scalar-or-object | `Messages.getString("MetadataPanel.Log")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L80) |
| `NO_RANGES` (static) | `String` | scalar-or-object | `Messages.getString("MetadataPanel.NoRanges")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L81) |
| `MAX_TERMS_TO_HIGHLIGHT` (static) | `int` | scalar-or-object | `1024` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L82) |
| `reader` (static) | `LeafReader` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L84) |
| `list` | `JList<ValueCount>` | scalar-or-object | `new JList<ValueCount>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L86) |
| `scrollList` | `JScrollPane` | scalar-or-object | `new JScrollPane(list)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L87) |
| `sort` | `JSlider` | scalar-or-object | `new JSlider(JSlider.HORIZONTAL, 0, 1, 0)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L88) |
| `labelScale` | `JLabel` | scalar-or-object | `new JLabel(Messages.getString("MetadataPanel.Scale"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L89) |
| `groups` | `JComboBox<String>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L90) |
| `props` | `JComboBox<String>` | scalar-or-object | `new JComboBox<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L91) |
| `scale` | `JSlider` | scalar-or-object | `new JSlider(JSlider.HORIZONTAL, -1, 1, 0)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L92) |
| `update` | `HoverButton` | scalar-or-object | `new HoverButton()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L93) |
| `listFilter` | `HintTextField` | scalar-or-object | `new HintTextField("[" + Messages.getString("MetadataPanel.FilterValues") + "] " + (char)8595)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L94) |
| `copyResultToClipboard` | `HoverButton` | scalar-or-object | `new HoverButton()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L95) |
| `reset` | `HoverButton` | scalar-or-object | `new HoverButton()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L96) |
| `propsFilter` | `HintTextField` | scalar-or-object | `new HintTextField("[" + Messages.getString("MetadataPanel.FilterProps") + "] " + (char)8593)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L97) |
| `lastPropSel` | `Object` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L99) |
| `array` | `ValueCount[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L101) |
| `filteredArray` | `ValueCount[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L101) |
| `updatingProps` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L103) |
| `updatingList` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L103) |
| `clearing` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L103) |
| `updatingResult` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L104) |
| `ms` | `MetadataSearch` | scalar-or-object | `new MetadataSearch()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L106) |
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L108) |
| `updateAction` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L349) |

Getters sem parâmetros (incluem propriedades computadas): [isFiltering()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L394) → `boolean`; [getHighlightTerms()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L418) → `Set<String>`; [getHighlightQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L436) → `Query`; [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L603) → `List`; [getFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L629) → `IFilter`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L648) → `boolean`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L653) → `boolean`.

## iped.app.ui.MetadataPanel$<anonymous@163>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L163) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.MetadataPanel$<anonymous@226>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L226) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.MetadataPanel$<anonymous@257>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L257) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.MetadataPanel$<anonymous@293>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L293) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.MetadataPanel$<anonymous@324>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L324) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.MetadataPanel$<anonymous@522>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L522) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.MetadataPanel$<anonymous@548>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L548) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.MetadataPanel$<anonymous@585>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L585) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.MetadataPanel$<anonymous@632>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/MetadataPanel.java#L632) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.NoBookMarkFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L238) · herda `—` · implementa `IResultSetFilter, IMutableFilter, IBitmapFilter`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `bookmarkSelection` | `Set<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L239) |

Getters sem parâmetros (incluem propriedades computadas): [isToFilterOut()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L258) → `boolean`; [getBitmap()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/BookmarksTreeListener.java#L263) → `RoaringBitmap[]`.

## iped.app.ui.ParentTableModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ParentTableModel.java#L37) · herda `BaseTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ParentTableModel.java#L39) |

## iped.app.ui.ProgressCellRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ProgressCellRenderer.java#L30) · herda `JProgressBar` · implementa `TableCellRenderer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ProgressCellRenderer.java#L32) |
| `alternateColor` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ProgressCellRenderer.java#L34) |
| `backgroundColor` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ProgressCellRenderer.java#L34) |

## iped.app.ui.ReferencedByTableModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReferencedByTableModel.java#L47) · herda `BaseTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReferencedByTableModel.java#L49) |

## iped.app.ui.ReferencingTableModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReferencingTableModel.java#L48) · herda `BaseTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReferencingTableModel.java#L50) |

## iped.app.ui.ReportDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L48) · herda `—` · implementa `ActionListener, TableModelListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ReportDialog.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L50) |
| `dialog` | `JDialog` | scalar-or-object | `new JDialog(App.get())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L52) |
| `caseInfo` | `ReportInfoDialog` | scalar-or-object | `new ReportInfoDialog(dialog)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L53) |
| `top` | `JLabel` | scalar-or-object | `new JLabel(Messages.getString("ReportDialog.ChooseLabel"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L54) |
| `header` | `Object[]` | array | `{Boolean.FALSE, Messages.getString("ReportDialog.TableHeader1"), Messages.getString("ReportDialog.TableHeader2")}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L55) |
| `checkboxes` | `List<JCheckBox>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L57) |
| `panel` | `JPanel` | scalar-or-object | `new JPanel(new BorderLayout())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L58) |
| `table` | `JTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L59) |
| `scrollPane` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L60) |
| `output` | `JTextField` | scalar-or-object | `new JTextField()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L61) |
| `keywords` | `JTextField` | scalar-or-object | `new JTextField()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L62) |
| `outButton` | `JButton` | scalar-or-object | `new JButton("...")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L63) |
| `infoButton` | `JButton` | scalar-or-object | `new JButton(Messages.getString("ReportDialog.FillInfo"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L64) |
| `propertiesButton` | `JButton` | scalar-or-object | `new JButton(Messages.getString("ReportDialog.PropertiesButton"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L65) |
| `propertiesLabel` | `JButton` | scalar-or-object | `new JButton(Messages.getString("ReportDialog.PropertiesLabel"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L66) |
| `keywordsButton` | `JButton` | scalar-or-object | `new JButton("...")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L67) |
| `generate` | `JButton` | scalar-or-object | `new JButton(Messages.getString("ReportDialog.Create"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L68) |
| `noAttachs` | `JCheckBox` | scalar-or-object | `new JCheckBox(Messages.getString("ReportDialog.NoAttachments"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L69) |
| `noLinkedItems` | `JCheckBox` | scalar-or-object | `new JCheckBox(Messages.getString("ReportDialog.noLinkedItems"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L70) |
| `append` | `JCheckBox` | scalar-or-object | `new JCheckBox(Messages.getString("ReportDialog.AddToReport"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L71) |
| `selectAll` | `JCheckBox` | scalar-or-object | `new JCheckBox()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L72) |
| `noContent` | `HashSet<String>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L74) |

Getters sem parâmetros (incluem propriedades computadas): [isInputOK()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L272) → `boolean`.

## iped.app.ui.ReportDialog$<anonymous@170>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L170) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L172) |
| `listenerAdded` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L173) |

## iped.app.ui.ReportDialog$<anonymous@170>$<anonymous@179>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L179) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.ReportDialog$<anonymous@193>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L193) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L195) |

## iped.app.ui.ReportDialog$<anonymous@348>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L348) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.ReportDialog$AsapFileFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L373) · herda `FileFilter` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getDescription()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L379) → `String`.

## iped.app.ui.ReportDialog$TableModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L209) · herda `DefaultTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportDialog.java#L211) |

## iped.app.ui.ReportInfoDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L24) · herda `JDialog` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L29) |
| `reportInfo` | `ReportInfo` | scalar-or-object | `new ReportInfo()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L31) |
| `infoDialog` | `JDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L33) |
| `infoButton` | `JButton` | scalar-or-object | `new JButton(Messages.getString("ReportDialog.LoadButton"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L34) |
| `okButton` | `JButton` | scalar-or-object | `new JButton("OK")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L35) |
| `rNumber` | `JTextField` | scalar-or-object | `new JTextField()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L36) |
| `rDate` | `JTextField` | scalar-or-object | `new JTextField()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L37) |
| `rTitle` | `JTextField` | scalar-or-object | `new JTextField()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L38) |
| `rExaminer` | `JTextField` | scalar-or-object | `new JTextField()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L39) |
| `rCaseNumber` | `JTextField` | scalar-or-object | `new JTextField()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L40) |
| `rRequestForm` | `JTextField` | scalar-or-object | `new JTextField()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L41) |
| `rRequestDate` | `JTextField` | scalar-or-object | `new JTextField()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L42) |
| `rRequester` | `JTextField` | scalar-or-object | `new JTextField()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L43) |
| `rLabNumber` | `JTextField` | scalar-or-object | `new JTextField()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L44) |
| `rLabDate` | `JTextField` | scalar-or-object | `new JTextField()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L45) |
| `rEvidences` | `JTextArea` | scalar-or-object | `new JTextArea()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L46) |

Getters sem parâmetros (incluem propriedades computadas): [getReportInfo()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L214) → `ReportInfo`.

## iped.app.ui.ReportInfoDialog$InfoFileFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L173) · herda `FileFilter` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getDescription()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ReportInfoDialog.java#L180) → `String`.

## iped.app.ui.ResultTableListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableListener.java#L57) · herda `—` · implementa `ListSelectionListener, MouseListener, KeyListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `syncingSelectedItems` (static) | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableListener.java#L59) |
| `lastTableDoc` (static) | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableListener.java#L60) |
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ResultTableListener.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableListener.java#L61) |
| `lastKeyTime` | `long` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableListener.java#L63) |
| `lastKeyString` | `String` | scalar-or-object | `"" ⇒` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableListener.java#L64) |
| `collator` | `Collator` | scalar-or-object | `Collator.getInstance()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableListener.java#L65) |
| `executor` | `Executor` | scalar-or-object | `Executors.newSingleThreadExecutor()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableListener.java#L67) |

Getters sem parâmetros (incluem propriedades computadas): [getSelectedItemId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableListener.java#L181) → `IItemId`.

## iped.app.ui.ResultTableModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L57) · herda `AbstractTableModel` · implementa `SearchResultTableModel`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L59) |
| `basicDateFields` (static) | `List<String>` | collection | `Arrays.asList(IndexItem.ACCESSED, IndexItem.MODIFIED, IndexItem.CREATED, IndexItem.CHANGED)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L61) |
| `lengthField` (static) | `String` | scalar-or-object | `LocalizedProperties.getLocalizedField(IndexItem.LENGTH)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L63) |
| `BOOKMARK_COL` (static) | `String` | scalar-or-object | `Messages.getString("ResultTableModel.bookmark")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L64) |
| `SCORE_COL` (static) | `String` | scalar-or-object | `Messages.getString("ResultTableModel.score")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L65) |
| `df` | `SimpleDateFormat` | scalar-or-object | `new SimpleDateFormat(Messages.getString("ResultTableModel.DateFormat"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L67) |
| `fatAccessedDf` | `SimpleDateFormat` | scalar-or-object | `new SimpleDateFormat(Messages.getString("ResultTableModel.FATDateFormat"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L68) |
| `numberFormat` | `DecimalFormat` | scalar-or-object | `LocalizedFormat.getDecimalInstance("#,###.############")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L69) |
| `collator` | `Collator` | scalar-or-object | `Collator.getInstance()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L70) |
| `fields` (static) | `String[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L72) |
| `fixedColdWidths` (static) | `int[]` | array | `{55, 18}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L74) |
| `fixedCols` (static) | `String[]` | array | `{"", ""}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L75) |
| `columnNames` (static) | `String[]` | array | `{}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L77) |
| `originalColumnNames` (static) | `String[]` | array | `{}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L78) |
| `app` | `App` | scalar-or-object | `App.get()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L188) |
| `doc` | `Document` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L221) |
| `lastDocRead` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L222) |

Getters sem parâmetros (incluem propriedades computadas): [getColumnCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L136) → `int`; [getRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L141) → `int`; [getSearchResult()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L216) → `IMultiSearchResult`.

## iped.app.ui.ResultTableModel$<anonymous@277>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L277) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.ResultTableModel$<anonymous@83>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableModel.java#L83) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.ResultTableRowSorter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableRowSorter.java#L38) · herda `ParallelTableRowSorter<ResultTableSortModel>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `MAX_COMPARATOR_CACHE` (static) | `int` | scalar-or-object | `3` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableRowSorter.java#L40) |
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ResultTableRowSorter.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableRowSorter.java#L42) |
| `comparatorCache` (static) | `Map<Integer, RowComparator>` | map | `new LinkedHashMap<Integer, RowComparator>(16, 0.75F, true){ private static final long serialVersionUID = 1L; @Override protected boolean removeEldestEntry(Map.Entry<Integer, RowComparator> eldest) { return this.size() > MAX_COMPARATOR_CACHE; } }` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableRowSorter.java#L44) |

## iped.app.ui.ResultTableRowSorter$<anonymous@44>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableRowSorter.java#L44) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableRowSorter.java#L48) |

## iped.app.ui.ResultTableRowSorter$BackgroundSort

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableRowSorter.java#L98) · herda `CancelableWorker` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `progressMonitor` | `ProgressDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableRowSorter.java#L100) |
| `sortKeys` | `List<? extends SortKey>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableRowSorter.java#L101) |
| `sorter` | `ResultTableRowSorter` | scalar-or-object | `new ResultTableRowSorter()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableRowSorter.java#L102) |

## iped.app.ui.ResultTableSortModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableSortModel.java#L23) · herda `AbstractTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableSortModel.java#L25) |

Getters sem parâmetros (incluem propriedades computadas): [getColumnCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableSortModel.java#L27) → `int`; [getRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTableSortModel.java#L32) → `int`.

## iped.app.ui.ResultTotalSizeCounter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTotalSizeCounter.java#L14) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `lastCounter` (static) | `Thread` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTotalSizeCounter.java#L16) |

## iped.app.ui.ResultTotalSizeCounter$<anonymous@23>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTotalSizeCounter.java#L23) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.ResultTotalSizeCounter$<anonymous@23>$<anonymous@26>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTotalSizeCounter.java#L26) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.ResultTotalSizeCounter$<anonymous@23>$<anonymous@52>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ResultTotalSizeCounter.java#L52) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.RowComparator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L45) · herda `—` · implementa `Comparator<Integer>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(RowComparator.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L47) |
| `col` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L49) |
| `bookmarkCol` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L50) |
| `scoreCol` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L51) |
| `atomicReader` (static) | `LeafReader` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L53) |
| `loadDocValues` (static) | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L54) |
| `app` | `App` | scalar-or-object | `App.get()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L56) |
| `field` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L58) |
| `fieldsToLoad` | `HashSet<String>` | collection | `new HashSet<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L59) |
| `isIntegerNumber` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L60) |
| `isRealNumber` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L61) |
| `isTimeStamp` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L62) |
| `isTimeEvent` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L63) |
| `isCategory` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L64) |
| `localizedCategoryOrds` | `int[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L66) |
| `sdvOrds` | `int[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L68) |
| `ndvOrds` | `long[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L69) |
| `ssdvOrds` | `int[][]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L70) |
| `sndvOrds` | `long[][]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L71) |

Getters sem parâmetros (incluem propriedades computadas): [isNewIndexReader()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L225) → `boolean`; [isStringComparator()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/RowComparator.java#L229) → `boolean`.

## iped.app.ui.SearchResultTableModel

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SearchResultTableModel.java#L5) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getSearchResult()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SearchResultTableModel.java#L7) → `IMultiSearchResult`.

## iped.app.ui.SearchStateFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SearchStateFilter.java#L28) · herda `FileFilter` · implementa `Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SearchStateFilter.java#L33) |

Getters sem parâmetros (incluem propriedades computadas): [getDescription()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SearchStateFilter.java#L47) → `String`.

## iped.app.ui.SimilarFacesFilterActions

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L58) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `executor` (static) | `ExecutorService` | scalar-or-object | `Executors.newSingleThreadExecutor()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L60) |
| `minScore` (static) | `int` | scalar-or-object | `50` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L62) |
| `mode` (static) | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L63) |

Getters sem parâmetros (incluem propriedades computadas): [isFeatureEnabled()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L291) → `boolean`; [isExternalSearchEnabled()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L295) → `boolean`.

## iped.app.ui.SimilarFacesFilterActions$<anonymous@133>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L133) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.SimilarFacesFilterActions$<anonymous@133>$<anonymous@136>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L136) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.SimilarFacesFilterActions$<anonymous@93>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L93) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getDescription()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L94) → `String`.

## iped.app.ui.SimilarFacesFilterActions$FaceFeatureExtractor

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L200) · herda `—` · implementa `Callable<Void>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `SCRIPT_PATH` (static) | `String` | scalar-or-object | `TaskInstallerConfig.SCRIPT_BASE + "/FaceRecognitionTask.py" ⇒ scripts/tasks/FaceRecognitionTask.py` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L202) |
| `CONF_FILE` (static) | `String` | scalar-or-object | `"FaceRecognitionConfig.txt" ⇒ FaceRecognitionConfig.txt` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L203) |
| `NUM_PROCESSES` (static) | `String` | scalar-or-object | `"numFaceRecognitionProcesses" ⇒ numFaceRecognitionProcesses` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L204) |
| `task` (static) | `PythonTask` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L206) |
| `item` | `IItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L207) |
| `moduleDir` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L208) |

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `call` | `item.setMediaType` | `image/unknown` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L261) |
| `call` | `item.setExtraAttribute` | `ImageThumbTask.HAS_THUMB` | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L262) |
| `call` | `item.setExtraAttribute` | `face_encodings` | `faceEncodings` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L280) |

## iped.app.ui.SimilarFacesFilterActions$FaceFeatureExtractor$<anonymous@219>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L219) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.SimilarFacesFilterActions$FaceFeatureExtractor$<anonymous@252>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L252) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.SimilarFacesFilterActions$WaitDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L306) · herda `JDialog` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L308) |
| `progressBar` | `JProgressBar` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L310) |

## iped.app.ui.SimilarFacesFilterPanel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterPanel.java#L3) · herda `SimilarImagesFilterPanel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterPanel.java#L8) |

Getters sem parâmetros (incluem propriedades computadas): [getDefaultToolTip()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterPanel.java#L10) → `String`; [getRemoveToolTip()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterPanel.java#L17) → `String`.

## iped.app.ui.SimilarFacesOptionsDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L60) · herda `JDialog` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L61) |
| `rects` | `List<Rectangle2D>` | collection | `new ArrayList<Rectangle2D>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L62) |
| `screenRects` | `List<RoundRectangle2D>` | collection | `new ArrayList<RoundRectangle2D>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L63) |
| `selectedIdxs` | `Set<Integer>` | collection | `Collections.synchronizedSet(new HashSet<Integer>())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L64) |
| `img` | `BufferedImage` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L65) |
| `resOk` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L66) |
| `resMinScore` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L67) |
| `resMode` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L68) |
| `externalImageConverter` | `ExternalImageConverter` | scalar-or-object | `new ExternalImageConverter()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L69) |

Getters sem parâmetros (incluem propriedades computadas): [isOk()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L361) → `boolean`; [getMinScore()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L365) → `int`; [getMode()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L369) → `int`; [getSelectedIdxs()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L373) → `Set<Integer>`; [getSelText()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L377) → `String`.

## iped.app.ui.SimilarFacesOptionsDialog$<anonymous@118>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L118) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.SimilarFacesOptionsDialog$<anonymous@132>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L132) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.SimilarFacesOptionsDialog$<anonymous@204>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L204) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L205) |

## iped.app.ui.SimilarFacesOptionsDialog$<anonymous@290>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L290) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.SimilarFacesOptionsDialog$<anonymous@299>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L299) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.SimilarFacesOptionsDialog$<anonymous@317>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L317) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.SimilarFacesOptionsDialog$<anonymous@81>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesOptionsDialog.java#L81) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.SimilarImagesFilterActions

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterActions.java#L29) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `sampleFactor` (static) | `int` | scalar-or-object | `3` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterActions.java#L30) |
| `externalImageConverter` (static) | `ExternalImageConverter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterActions.java#L33) |

Getters sem parâmetros (incluem propriedades computadas): [isFeatureEnabled()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterActions.java#L145) → `boolean`.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `searchSimilarImages` | `item.setExtraAttribute` | `imageFeatures` | `new ImageSimilarity().extractFeatures(img)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterActions.java#L109) |

## iped.app.ui.SimilarImagesFilterActions$<anonymous@59>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterActions.java#L59) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getDescription()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterActions.java#L60) → `String`.

## iped.app.ui.SimilarImagesFilterPanel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterPanel.java#L23) · herda `JPanel` · implementa `ClearFilterListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-6323740427378842045L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterPanel.java#L24) |
| `img` | `BufferedImage` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterPanel.java#L25) |
| `refName` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterPanel.java#L26) |
| `isRefExternal` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterPanel.java#L27) |
| `xc` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterPanel.java#L28) |

Getters sem parâmetros (incluem propriedades computadas): [getDefaultToolTip()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterPanel.java#L50) → `String`; [getRemoveToolTip()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterPanel.java#L61) → `String`.

## iped.app.ui.SimilarImagesFilterPanel$<anonymous@34>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterPanel.java#L34) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.SimilarImagesFilterPanel$<anonymous@39>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterPanel.java#L39) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.SliderMenuItem

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SliderMenuItem.java#L19) · herda `JPanel` · implementa `MenuElement`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `valueSlider` | `JSlider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SliderMenuItem.java#L20) |
| `sliderLabel` | `JLabel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SliderMenuItem.java#L21) |
| `filter` | `IQuantifiableFilter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SliderMenuItem.java#L22) |
| `sliderChanged` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SliderMenuItem.java#L23) |

Getters sem parâmetros (incluem propriedades computadas): [hasSliderChanged()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SliderMenuItem.java#L38) → `boolean`; [getSubElements()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SliderMenuItem.java#L75) → `MenuElement[]`; [getComponent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SliderMenuItem.java#L81) → `Component`; [getValue()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SliderMenuItem.java#L98) → `int`; [getHeight()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SliderMenuItem.java#L102) → `int`.

## iped.app.ui.SliderMenuItem$<anonymous@47>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SliderMenuItem.java#L47) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.SubitemTableModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SubitemTableModel.java#L36) · herda `BaseTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SubitemTableModel.java#L38) |

## iped.app.ui.TableCellRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableCellRenderer.java#L40) · herda `DefaultTableCellRenderer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableCellRenderer.java#L42) |
| `customPaint` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableCellRenderer.java#L43) |
| `bookmarkCellRenderer` | `BookmarkCellRenderer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableCellRenderer.java#L44) |

## iped.app.ui.TableHeaderFilterManager

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L32) · herda `—` · implementa `IResultSetFilterer, IQueryFilterer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `singleton` (static) | `TableHeaderFilterManager` | scalar-or-object | `new TableHeaderFilterManager()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L34) |
| `selectedValues` | `HashMap<String, Set<ValueCount>>` | map | `new HashMap<String, Set<ValueCount>>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L36) |
| `panels` | `HashMap<String, MetadataSearch>` | map | `new HashMap<String, MetadataSearch>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L37) |
| `definedFilters` | `HashMap<String, IFilter>` | map | `new HashMap<String, IFilter>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L38) |
| `otherFilters` | `HashMap<String, String>` | map | `new HashMap<String, String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L39) |

Getters sem parâmetros (incluem propriedades computadas): [get()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L41) → `TableHeaderFilterManager`; [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L168) → `Query`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L184) → `boolean`; [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L225) → `List<IFilter>`; [getFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L236) → `IFilter`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L270) → `boolean`.

## iped.app.ui.TableHeaderFilterManager$<anonymous@238>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L238) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.TableHeaderFilterManager$<anonymous@63>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L63) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `query` | `Query` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L64) |

Getters sem parâmetros (incluem propriedades computadas): [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TableHeaderFilterManager.java#L66) → `Query`.

## iped.app.ui.TextHighlighter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextHighlighter.java#L36) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.TextHighlighter$TextFragmenter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextHighlighter.java#L65) · herda `—` · implementa `Fragmenter`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `minFragmentSize` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextHighlighter.java#L67) |
| `offsetAtt` | `OffsetAttribute` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextHighlighter.java#L68) |
| `lastFragEnd` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextHighlighter.java#L69) |
| `prevTokenEnd` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextHighlighter.java#L70) |

Getters sem parâmetros (incluem propriedades computadas): [isNewFragment()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextHighlighter.java#L81) → `boolean`.

## iped.app.ui.TextParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L55) · herda `CancelableWorker` · implementa `ITextParser`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `TEXT_SIZE` (static) | `String` | scalar-or-object | `IndexTask.TEXT_SIZE ⇒ textSize` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L57) |
| `parsingTask` (static) | `TextParser` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L59) |
| `content` | `IStreamSource` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L60) |
| `id` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L61) |
| `item` | `IItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L62) |
| `progressMonitor` | `IProgressMonitor` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L63) |
| `lock` (static) | `Object` | scalar-or-object | `new Object()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L65) |
| `tmp` | `TemporaryResources` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L66) |
| `parsedFile` (static) | `FileChannel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L67) |
| `firstHitAutoSelected` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L68) |
| `sortedHits` | `TreeMap<Long, int[]>` | map | `new TreeMap<Long, int[]>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L72) |
| `hits` | `ArrayList<Long>` | collection | `new ArrayList<Long>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L75) |
| `viewRows` | `ArrayList<Long>` | collection | `new ArrayList<Long>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L78) |

Getters sem parâmetros (incluem propriedades computadas): [getParsedFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L103) → `FileChannel`; [getSortedHits()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L113) → `TreeMap<Long, int[]>`; [getHits()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L123) → `ArrayList<Long>`; [getViewRows()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L133) → `ArrayList<Long>`; [getProgressMonitor()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L143) → `IProgressMonitor`; [getFirstHitAutoSelected()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L153) → `boolean`.

## iped.app.ui.TextParser$CountInputStream

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParser.java#L204) · herda `CountingInputStream` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.TextParserListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParserListener.java#L28) · herda `—` · implementa `PropertyChangeListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `fileParser` | `TextParser` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParserListener.java#L30) |

## iped.app.ui.TextParserListener$<anonymous@42>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParserListener.java#L42) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.TextParserListener$<anonymous@51>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TextParserListener.java#L51) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.TimelineListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TimelineListener.java#L24) · herda `—` · implementa `IResultSetFilterer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `timelineButton` | `CCheckBox` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TimelineListener.java#L26) |
| `defaultIcon` | `Icon` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TimelineListener.java#L27) |
| `filteredIcon` | `Icon` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TimelineListener.java#L27) |
| `timelineViewEnabled` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TimelineListener.java#L28) |
| `timelinePrevSortKeys` | `List<? extends SortKey>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TimelineListener.java#L29) |

Getters sem parâmetros (incluem propriedades computadas): [isTimelineViewEnabled()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TimelineListener.java#L37) → `boolean`; [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TimelineListener.java#L98) → `List`; [getFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TimelineListener.java#L111) → `IFilter`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TimelineListener.java#L132) → `boolean`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TimelineListener.java#L137) → `boolean`.

## iped.app.ui.TimelineListener$<anonymous@114>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TimelineListener.java#L114) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.TreeCellRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeCellRenderer.java#L33) · herda `DefaultTreeCellRenderer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeCellRenderer.java#L35) |
| `rootIcon` (static) | `Icon` | scalar-or-object | `IconManager.getTreeIcon("evidences-root")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeCellRenderer.java#L37) |

## iped.app.ui.TreeListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeListener.java#L55) · herda `MouseAdapter` · implementa `TreeSelectionListener, ActionListener, TreeExpansionListener, IQueryFilterer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(TreeListener.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeListener.java#L57) |
| `treeQuery` | `Query` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeListener.java#L59) |
| `recursiveTreeQuery` | `Query` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeListener.java#L59) |
| `rootSelected` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeListener.java#L60) |
| `selection` | `HashSet<TreePath>` | collection | `new HashSet<TreePath>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeListener.java#L61) |
| `collapsedTime` | `long` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeListener.java#L62) |
| `clearing` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeListener.java#L63) |
| `definedFilters` | `ArrayList<IFilter>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeListener.java#L64) |

Getters sem parâmetros (incluem propriedades computadas): [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeListener.java#L218) → `List`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeListener.java#L234) → `boolean`; [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeListener.java#L239) → `Query`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeListener.java#L251) → `boolean`.

## iped.app.ui.TreeViewModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L41) · herda `—` · implementa `TreeModel`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `treeModelListeners` | `Vector<TreeModelListener>` | collection | `new Vector<TreeModelListener>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L43) |
| `root` | `Node` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L44) |
| `FIRST_STRING` (static) | `String` | scalar-or-object | `"Texto para agilizar primeiro acesso ao m\u00e9todo toString, chamado para todos os filhos, inclusive fora da janela de visualiza\u00e7\u00e3o da \u00e1rvore" ⇒ Texto para agilizar primeiro acesso ao método toString, chamado para todos os filhos, inclusive fora da janela de visualização da árvore` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L45) |
| `collator` | `Collator` | scalar-or-object | `Collator.getInstance()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L55) |

Getters sem parâmetros (incluem propriedades computadas): [getComparator()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L57) → `Comparator<Integer>`; [getRoot()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L192) → `Object`.

## iped.app.ui.TreeViewModel$<anonymous@61>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L61) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.TreeViewModel$Node

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L77) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `doc` | `Document` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L79) |
| `docId` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L80) |
| `children` | `LuceneSearchResult` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L81) |
| `first` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L82) |

Getters sem parâmetros (incluem propriedades computadas): [getDoc()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L88) → `Document`; [getChildren()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/TreeViewModel.java#L111) → `LuceneSearchResult`.

## iped.app.ui.UICaseDataLoader

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseDataLoader.java#L45) · herda `SwingWorker<Void, Integer>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(UICaseDataLoader.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseDataLoader.java#L47) |
| `updateItems` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseDataLoader.java#L49) |
| `treeModel` | `TreeViewModel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseDataLoader.java#L51) |
| `manager` | `Manager` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseDataLoader.java#L52) |

## iped.app.ui.UICaseDataLoader$<anonymous@148>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseDataLoader.java#L148) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.UICaseDataLoader$<anonymous@188>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseDataLoader.java#L188) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.UICaseSearchFilterListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseSearchFilterListener.java#L20) · herda `—` · implementa `CaseSearchFilterListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(UICaseSearchFilterListener.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseSearchFilterListener.java#L22) |
| `progressDialog` | `ProgressDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseSearchFilterListener.java#L23) |
| `caseSearcherFilter` | `CaseSearcherFilter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseSearchFilterListener.java#L24) |

## iped.app.ui.UICaseSearcherFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseSearcherFilter.java#L25) · herda `CaseSearcherFilter` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `numFilters` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseSearcherFilter.java#L27) |
| `queryText` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseSearcherFilter.java#L29) |
| `query` | `Query` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseSearcherFilter.java#L30) |
| `searcher` | `IPEDSearcher` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/UICaseSearcherFilter.java#L31) |

## iped.app.ui.ViewerController

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L66) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `viewers` | `List<AbstractViewer>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L67) |
| `textViewer` | `ATextViewer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L68) |
| `metadataViewer` | `MetadataViewer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L69) |
| `linkViewer` | `HtmlLinkViewer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L70) |
| `viewersRepository` | `MultiViewer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L71) |
| `dockPerViewer` | `Map<AbstractViewer, DefaultSingleCDockable>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L72) |
| `updatedViewers` | `Set<AbstractViewer>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L73) |
| `officeViewer` | `LibreOfficeViewer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L74) |
| `file` | `IStreamSource` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L75) |
| `viewFile` | `IStreamSource` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L76) |
| `contentType` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L77) |
| `viewType` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L78) |
| `highlightTerms` | `Set<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L79) |
| `tika` | `Tika` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L80) |
| `init` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L81) |
| `isFixed` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L82) |
| `lock` | `Object` | scalar-or-object | `new Object()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L83) |

Getters sem parâmetros (incluem propriedades computadas): [getViewers()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L168) → `List<AbstractViewer>`; [getTextViewer()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L176) → `ATextViewer`; [getMultiViewer()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L180) → `MultiViewer`; [getHtmlLinkViewer()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L184) → `HtmlLinkViewer`; [isInitialized()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L222) → `boolean`; [hasHits()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L298) → `boolean`.

## iped.app.ui.ViewerController$<anonymous@119>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L119) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.ViewerController$<anonymous@119>$<anonymous@132>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L132) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.ViewerController$<anonymous@209>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L209) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.ViewerController$<anonymous@91>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L91) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [isFixed()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ViewerController.java#L92) → `boolean`.

## iped.app.ui.ai.AIFiltersLoader

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersLoader.java#L24) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.ai.AIFiltersLoader$<anonymous@111>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersLoader.java#L111) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.ai.AIFiltersLocalization

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersLocalization.java#L9) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `bundleName` (static) | `String` | scalar-or-object | `"iped-ai-filters" ⇒ iped-ai-filters` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersLocalization.java#L10) |
| `resourceBundle` (static) | `ResourceBundle` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersLocalization.java#L11) |

## iped.app.ui.ai.AIFiltersTreeCellRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeCellRenderer.java#L14) · herda `DefaultTreeCellRenderer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeCellRenderer.java#L15) |
| `colorEnabled` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeCellRenderer.java#L16) |
| `colorSelEnabled` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeCellRenderer.java#L16) |
| `colorDisabled` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeCellRenderer.java#L16) |

## iped.app.ui.ai.AIFiltersTreeListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeListener.java#L25) · herda `—` · implementa `TreeSelectionListener, TreeExpansionListener, IQueryFilterer`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `filterQuery` | `BooleanQuery` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeListener.java#L27) |
| `aiFiltersList` | `List<SimpleFilterNode>` | collection | `new ArrayList<SimpleFilterNode>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeListener.java#L28) |
| `selection` | `HashSet<TreePath>` | collection | `new HashSet<TreePath>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeListener.java#L29) |
| `root` | `TreePath` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeListener.java#L30) |
| `collapsed` | `long` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeListener.java#L31) |
| `clearing` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeListener.java#L32) |

Getters sem parâmetros (incluem propriedades computadas): [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeListener.java#L34) → `Query`; [getSelection()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeListener.java#L105) → `HashSet<TreePath>`; [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeListener.java#L109) → `List<IFilter>`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeListener.java#L127) → `boolean`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeListener.java#L137) → `boolean`.

## iped.app.ui.ai.AIFiltersTreeListener$<anonymous@113>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeListener.java#L113) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeListener.java#L114) → `Query`.

## iped.app.ui.ai.AIFiltersTreeModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeModel.java#L12) · herda `—` · implementa `TreeModel`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `root` | `SimpleFilterNode` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeModel.java#L13) |
| `listeners` | `List<TreeModelListener>` | collection | `new ArrayList<TreeModelListener>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeModel.java#L14) |

Getters sem parâmetros (incluem propriedades computadas): [getRoot()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/ai/AIFiltersTreeModel.java#L20) → `Object`.

## iped.app.ui.bookmarks.BookmarkAndKey

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkAndKey.java#L7) · herda `—` · implementa `Comparable<BookmarkAndKey>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `collator` (static) | `Collator` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkAndKey.java#L8) |
| `name` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkAndKey.java#L14) |
| `key` | `KeyStroke` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkAndKey.java#L15) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkAndKey.java#L17) → `String`; [getKey()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkAndKey.java#L21) → `KeyStroke`.

## iped.app.ui.bookmarks.BookmarkCellRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkCellRenderer.java#L15) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `renderingHints` (static) | `RenderingHints` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkCellRenderer.java#L16) |
| `names` | `String[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkCellRenderer.java#L18) |
| `colors` | `Color[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkCellRenderer.java#L19) |
| `foregrounds` | `Color[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkCellRenderer.java#L19) |
| `clippedNamesMemo` | `Map<Integer, ClippedString[]>` | map | `new HashMap<Integer, ClippedString[]>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkCellRenderer.java#L20) |
| `maxSpacing` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkCellRenderer.java#L21) |
| `lastStr` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkCellRenderer.java#L22) |

## iped.app.ui.bookmarks.BookmarkCellRenderer$ClippedString

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkCellRenderer.java#L181) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `str` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkCellRenderer.java#L182) |
| `w` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkCellRenderer.java#L183) |

## iped.app.ui.bookmarks.BookmarkColorsUtil

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkColorsUtil.java#L23) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `colorsMemoFile` (static) | `String` | scalar-or-object | `System.getProperty("user.home") + "/.iped/bkmclr.dat"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkColorsUtil.java#L24) |
| `colorsMemo` (static) | `Map<Integer, Color>` | map | `Collections.synchronizedMap(new LinkedHashMap<Integer, Color>())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkColorsUtil.java#L26) |
| `backgroundToForeground` (static) | `Map<Color, Color>` | map | `Collections.synchronizedMap(new HashMap<Color, Color>())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkColorsUtil.java#L28) |

## iped.app.ui.bookmarks.BookmarkEditDialog

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L27) · herda `JDialog` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-8204366293115657785L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L28) |
| `newName` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L30) |
| `newColor` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L31) |
| `selColor` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L31) |
| `selButton` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L33) |

Getters sem parâmetros (incluem propriedades computadas): [getNewName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L198) → `String`; [getNewColor()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L202) → `Color`.

## iped.app.ui.bookmarks.BookmarkEditDialog$<anonymous@139>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L139) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.bookmarks.BookmarkEditDialog$<anonymous@181>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L181) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.bookmarks.BookmarkEditDialog$<anonymous@189>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L189) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.bookmarks.BookmarkEditDialog$<anonymous@51>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L51) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L52) |

## iped.app.ui.bookmarks.BookmarkEditDialog$<anonymous@74>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L74) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.bookmarks.BookmarkEditDialog$<anonymous@80>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkEditDialog.java#L80) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.bookmarks.BookmarkIcon

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L24) · herda `—` · implementa `Icon`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `columnName` (static) | `String` | scalar-or-object | `"$BookmarkIcon" ⇒ $BookmarkIcon` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L25) |
| `iconPerColor` (static) | `Map<Color, Icon>` | map | `new HashMap<Color, Icon>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L27) |
| `iconPerColorList` (static) | `Map<List<Color>, Icon>` | map | `new HashMap<List<Color>, Icon>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L28) |
| `strokeBorder` (static) | `Stroke` | scalar-or-object | `new BasicStroke(1.0F)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L29) |
| `strokeChecked` (static) | `Stroke` | scalar-or-object | `new BasicStroke(2.5F, BasicStroke.CAP_ROUND, BasicStroke.JOIN_ROUND)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L30) |
| `renderingHints` (static) | `RenderingHints` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L31) |
| `color` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L43) |
| `checkedColor` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L43) |
| `colors` | `Color[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L44) |
| `checked` | `Boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L45) |

Getters sem parâmetros (incluem propriedades computadas): [getIconWidth()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L152) → `int`; [getIconHeight()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L157) → `int`; [getColor()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L162) → `Color`; [getChecked()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkIcon.java#L166) → `Boolean`.

## iped.app.ui.bookmarks.BookmarkListRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkListRenderer.java#L13) · herda `JLabel` · implementa `ListCellRenderer<BookmarkAndKey>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `19720909122009L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkListRenderer.java#L14) |
| `background` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkListRenderer.java#L15) |
| `foreground` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkListRenderer.java#L15) |
| `selBackground` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkListRenderer.java#L15) |
| `selForeground` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkListRenderer.java#L15) |

## iped.app.ui.bookmarks.BookmarkStandardColors

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkStandardColors.java#L5) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `defaultColor` (static) | `Color` | scalar-or-object | `new Color(180, 180, 240)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkStandardColors.java#L6) |
| `noBookmarksColor` (static) | `Color` | scalar-or-object | `new Color(220, 220, 220)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkStandardColors.java#L7) |
| `numStandardColors` (static) | `int` | scalar-or-object | `36` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkStandardColors.java#L9) |
| `colors` (static) | `Color[]` | array | `new Color[39]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkStandardColors.java#L10) |

## iped.app.ui.bookmarks.BookmarkTreeCellRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkTreeCellRenderer.java#L16) · herda `DefaultTreeCellRenderer` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkTreeCellRenderer.java#L17) |
| `rootIcon` (static) | `Icon` | scalar-or-object | `IconManager.getTreeIcon("bookmarks-root")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/bookmarks/BookmarkTreeCellRenderer.java#L19) |

## iped.app.ui.columns.ColumnsManager

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L46) · herda `—` · implementa `Serializable, IColumnsManager`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1057562688829969313L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L48) |
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ColumnsManager.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L50) |
| `globalCols` (static) | `File` | scalar-or-object | `getGlobalColsFile()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L52) |
| `groupNames` (static) | `String[]` | array | `{Messages.getString("ColumnsManager.Basic"), Messages.getString("ColumnsManager.HashDB"), Messages.getString("ColumnsManager.Advanced"), Messages.getString("ColumnsManager.Common"), Messages.getString("ColumnsManager.Communication"), Messages.getString("ColumnsManager.Audio"), Messages.getString("ColumnsManager.Image"), Messages.getString("ColumnsManager.Video"), Messages.getString("ColumnsManager.PDF"), Messages.getString("ColumnsManager.Office"), Messages.getString("ColumnsManager.HTML"), Messages.getString("ColumnsManager.Regex"), Messages.getString("ColumnsManager.Language"), Messages.getS … [completo em campos.json]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L54) |
| `defaultWidths` (static) | `List<Integer>` | collection | `Arrays.asList(50, 100, 200, 50, 50, 100, 60, 150, 155, 155, 155, 155, 155, 155, 250, 2000)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L76) |
| `defaultFields` (static) | `String[]` | array | `{ResultTableModel.SCORE_COL, ResultTableModel.BOOKMARK_COL, IndexItem.NAME, IndexItem.EXT, IndexItem.TYPE, IndexItem.LENGTH, IndexItem.DELETED, IndexItem.CATEGORY, IndexItem.CREATED, IndexItem.MODIFIED, IndexItem.ACCESSED, IndexItem.CHANGED, IndexItem.TIMESTAMP, IndexItem.TIME_EVENT, IndexItem.HASH, IndexItem.PATH}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L79) |
| `extraFields` (static) | `String[]` | array | `{IndexItem.CARVED, IndexItem.CONTENTTYPE, IndexItem.HASCHILD, IndexItem.ID, IndexItem.ISDIR, IndexItem.ISROOT, IndexItem.PARENTID, IndexItem.PARENTIDs, IndexItem.SUBITEMID, IndexItem.ID_IN_SOURCE, IndexItem.SOURCE_PATH, IndexItem.SOURCE_DECODER, IndexItem.SUBITEM, IndexItem.TIMEOUT, IndexItem.TREENODE, IndexItem.EVIDENCE_UUID, StandardParser.PARSER_EXCEPTION, OCRParser.OCR_CHAR_COUNT, ExtraProperties.CSAM_HASH_HITS, ExtraProperties.P2P_REGISTRY_COUNT, ExtraProperties.SHARED_HASHES, ExtraProperties.SHARED_ITEMS, ExtraProperties.LINKED_ITEMS, ExtraProperties.TIKA_PARSER_USED, IndexItem.META_ADDR … [completo em campos.json]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L84) |
| `VISIBLE_COLUMNS_FILENAME` (static) | `String` | scalar-or-object | `"data/visiblecols.dat" ⇒ data/visiblecols.dat` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L93) |
| `instance` (static) | `ColumnsManager` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L95) |
| `moduleDir` (static) | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L96) |
| `lastCase` | `IPEDSource` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L98) |
| `caseCols` | `File` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L99) |
| `indexFields` | `String[]` | array | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L101) |
| `fieldGroups` | `String[][]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L103) |
| `colState` | `ColumnState` | scalar-or-object | `new ColumnState()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L105) |
| `loadedFields` | `ArrayList<String>` | collection | `new ArrayList<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L107) |
| `autoManageCols` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L109) |

Getters sem parâmetros (incluem propriedades computadas): [getGlobalColsFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L66) → `File`; [getInstance()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L111) → `ColumnsManager`; [isAutoManageCols()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L117) → `boolean`; [getLoadedCols()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L124) → `String[]`; [getLoadedFields()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L130) → `ArrayList<String>`; [getColStateFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L188) → `File`; [getVisibleColumns()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L235) → `Set<String>`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getUsedCols` | `doc.getField` | `field` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L263) |

## iped.app.ui.columns.ColumnsManager$CheckBoxState

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L141) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `isSelected` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L142) |
| `isEnabled` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L143) |

## iped.app.ui.columns.ColumnsManager$ColumnState

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L134) · herda `—` · implementa `Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L136) |
| `initialWidths` | `List<Integer>` | collection | `new ArrayList<Integer>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L137) |
| `visibleFields` | `ArrayList<String>` | collection | `new ArrayList<String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManager.java#L138) |

## iped.app.ui.columns.ColumnsManagerUI

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L47) · herda `—` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `columnsManager` (static) | `ColumnsManager` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L49) |
| `instance` (static) | `ColumnsManagerUI` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L50) |
| `autoManage` | `JCheckBox` | scalar-or-object | `new JCheckBox(Messages.getString("ColumnsManager.AutoManageCols"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L52) |
| `combo` | `JComboBox<Object>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L53) |
| `scrollList` | `JScrollPane` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L54) |
| `showColsLabel` | `JLabel` | scalar-or-object | `new JLabel(Messages.getString("ColumnsManager.ShowCols"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L55) |
| `textFieldNameFilter` | `HintTextField` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L56) |
| `dialog` | `JDialog` | scalar-or-object | `new JDialog(App.get())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L57) |
| `listPanel` | `JPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L58) |
| `panel` | `JPanel` | scalar-or-object | `new JPanel(new BorderLayout())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L59) |
| `firstColsToPin` | `int` | scalar-or-object | `10` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L61) |
| `lastWidths` | `Map<String, Integer>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L345) |

Getters sem parâmetros (incluem propriedades computadas): [getInstance()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L63) → `ColumnsManagerUI`; [getPinnedColumns()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L86) → `int`.

## iped.app.ui.columns.ColumnsManagerUI$<anonymous@100>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L100) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-4882872614411133375L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L101) |

## iped.app.ui.columns.ColumnsManagerUI$<anonymous@123>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L123) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.columns.ColumnsManagerUI$<anonymous@190>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L190) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.columns.ColumnsManagerUI$<anonymous@190>$<anonymous@194>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsManagerUI.java#L194) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.columns.ColumnsSelectReportUI

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectReportUI.java#L11) · herda `ColumnsSelectUI` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `instance` (static) | `ColumnsSelectReportUI` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectReportUI.java#L13) |

Getters sem parâmetros (incluem propriedades computadas): [getInstance()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectReportUI.java#L15) → `ColumnsSelectReportUI`; [getPropertiesFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectReportUI.java#L36) → `File`; [getDefaultProperties()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectReportUI.java#L41) → `Set<String>`.

## iped.app.ui.columns.ColumnsSelectUI

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L35) · herda `ColumnsManagerUI` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `SELECTED_PROPERTIES_FILENAME` (static) | `String` | scalar-or-object | `"data/selectedProps.dat" ⇒ data/selectedProps.dat` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L37) |
| `instance` (static) | `ColumnsSelectUI` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L39) |
| `okButtonClicked` (static) | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L41) |
| `toggleSelectUnselectAllCheckBox` | `JCheckBox` | scalar-or-object | `new JCheckBox(Messages.getString("ColumnsManager.ToggleSelectAll"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L43) |
| `selectVisibleButton` | `JButton` | scalar-or-object | `new JButton(Messages.getString("ColumnsManager.SelectVisible"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L44) |
| `okButton` | `JButton` | scalar-or-object | `new JButton("OK")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L45) |
| `allCheckBoxesState` | `Map<String, CheckBoxState>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L47) |

Getters sem parâmetros (incluem propriedades computadas): [getInstance()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L49) → `ColumnsSelectUI`; [getOkButtonClicked()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L62) → `boolean`; [getModuleDir()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L121) → `File`; [getPropertiesFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L125) → `File`; [getDefaultProperties()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L129) → `Set<String>`; [getListedFieldNames()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L201) → `Set<String>`; [getSelectedProperties()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L249) → `List<String>`.

## iped.app.ui.columns.ColumnsSelectUI$<anonymous@72>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/columns/ColumnsSelectUI.java#L72) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.CSelButton

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CSelButton.java#L7) · herda `CButton` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `isSelected` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CSelButton.java#L8) |
| `iconSel` | `Icon` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CSelButton.java#L9) |
| `iconNotSel` | `Icon` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CSelButton.java#L10) |

Getters sem parâmetros (incluem propriedades computadas): [isSelected()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CSelButton.java#L17) → `boolean`.

## iped.app.ui.controls.CheckBoxTreeCellRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CheckBoxTreeCellRenderer.java#L29) · herda `DefaultTreeCellRenderer` · implementa `TreeCellEditor`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CheckBoxTreeCellRenderer.java#L34) |
| `ENABLED_BK_COLOR` (static) | `Color` | scalar-or-object | `new Color(255, 150, 150)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CheckBoxTreeCellRenderer.java#L36) |
| `checkedPredicate` | `Predicate<Object>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CheckBoxTreeCellRenderer.java#L38) |
| `visiblePredicate` | `Predicate<Object>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CheckBoxTreeCellRenderer.java#L39) |

Getters sem parâmetros (incluem propriedades computadas): [getCellEditorValue()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CheckBoxTreeCellRenderer.java#L102) → `Object`.

## iped.app.ui.controls.CheckBoxTreeCellRenderer$<anonymous@84>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CheckBoxTreeCellRenderer.java#L84) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.CustomButton

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CustomButton.java#L17) · herda `RoundRectButton` · implementa `FocusAwareComponent`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-6072450328234243332L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CustomButton.java#L18) |

## iped.app.ui.controls.CustomButton$<anonymous@33>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CustomButton.java#L33) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getTransparency()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/CustomButton.java#L51) → `Transparency`.

## iped.app.ui.controls.ErrorIcon

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ErrorIcon.java#L29) · herda `ImageIcon` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ErrorIcon.java#L34) |
| `width` | `int` | scalar-or-object | `32` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ErrorIcon.java#L35) |
| `height` | `int` | scalar-or-object | `32` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ErrorIcon.java#L36) |
| `stroke` | `BasicStroke` | scalar-or-object | `new BasicStroke(4)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ErrorIcon.java#L38) |

Getters sem parâmetros (incluem propriedades computadas): [getIconWidth()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ErrorIcon.java#L58) → `int`; [getIconHeight()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ErrorIcon.java#L62) → `int`.

## iped.app.ui.controls.HintTextField

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/HintTextField.java#L8) · herda `JTextField` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `6618073426383888695L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/HintTextField.java#L9) |
| `hint` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/HintTextField.java#L10) |

Getters sem parâmetros (incluem propriedades computadas): [getText()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/HintTextField.java#L48) → `String`.

## iped.app.ui.controls.HintTextField$<anonymous@15>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/HintTextField.java#L15) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.HoverButton

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/HoverButton.java#L21) · herda `JButton` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `7827182813873015956L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/HoverButton.java#L22) |
| `inside` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/HoverButton.java#L23) |
| `pressed` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/HoverButton.java#L24) |
| `c1` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/HoverButton.java#L25) |
| `c2` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/HoverButton.java#L25) |
| `b1` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/HoverButton.java#L25) |
| `b2` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/HoverButton.java#L25) |

## iped.app.ui.controls.HoverButton$<anonymous@58>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/HoverButton.java#L58) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.IPEDSearchList

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L24) · herda `JPanel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-6552496361510386212L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L25) |
| `txFilter` | `JTextField` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L26) |
| `availableItems` | `List<E>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L27) |
| `selected` | `Set<ValueCount>` | collection | `new HashSet<ValueCount>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L28) |
| `table` | `JTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L30) |
| `data` | `List<ValueCount>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L31) |
| `model` | `TableModel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L32) |

## iped.app.ui.controls.IPEDSearchList$<anonymous@165>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L165) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.IPEDSearchList$<anonymous@179>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L179) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `fl` | `IPEDSearchList<E>.FilteredList` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L180) |

## iped.app.ui.controls.IPEDSearchList$FilteredList

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L99) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `data` | `List<ValueCount>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L101) |

## iped.app.ui.controls.IPEDSearchList$FilteredList$<anonymous@104>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L104) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.IPEDSearchList$FilteredList$<anonymous@116>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L116) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.IPEDSearchList$FilteredList$<anonymous@116>$<anonymous@130>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L130) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.IPEDSearchList$TableModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L42) · herda `AbstractTableModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L47) |
| `data` | `List<ValueCount>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L49) |

Getters sem parâmetros (incluem propriedades computadas): [getRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L55) → `int`; [getColumnCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/IPEDSearchList.java#L60) → `int`.

## iped.app.ui.controls.ResizablePopupMenu

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ResizablePopupMenu.java#L22) · herda `JPopupMenu` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `4807545296165600782L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ResizablePopupMenu.java#L23) |
| `renderingHints` (static) | `RenderingHints` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ResizablePopupMenu.java#L25) |
| `mouseStart` | `Point` | scalar-or-object | `new Point(Integer.MIN_VALUE, Integer.MIN_VALUE)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ResizablePopupMenu.java#L34) |
| `startSize` | `Dimension` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ResizablePopupMenu.java#L35) |
| `isResizing` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ResizablePopupMenu.java#L36) |
| `c1` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ResizablePopupMenu.java#L37) |
| `c2` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ResizablePopupMenu.java#L37) |

## iped.app.ui.controls.ResizablePopupMenu$<anonymous@40>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ResizablePopupMenu.java#L40) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.ResizablePopupMenu$<anonymous@61>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/ResizablePopupMenu.java#L61) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.table.FilterTableHeaderController

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderController.java#L9) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `headerMouseListeners` (static) | `MouseListener[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderController.java#L10) |
| `renderer` (static) | `FilterTableHeaderRenderer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderController.java#L11) |

## iped.app.ui.controls.table.FilterTableHeaderController$<anonymous@18>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderController.java#L18) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.table.FilterTableHeaderController$<anonymous@25>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderController.java#L25) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.table.FilterTableHeaderRenderer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L38) · herda `DefaultTableCellRenderer` · implementa `UIResource`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `6359006660516330179L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L39) |
| `renderingHints` (static) | `RenderingHints` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L41) |
| `arrowIconSize` (static) | `int` | scalar-or-object | `6` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L50) |
| `filterIconSize` (static) | `int` | scalar-or-object | `8` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L51) |
| `iconGap` (static) | `int` | scalar-or-object | `2` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L52) |
| `spaceIcon` | `SpaceIcon` | scalar-or-object | `new SpaceIcon()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L54) |
| `header` | `JTableHeader` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L55) |
| `xFilter` | `Map<Integer, Integer>` | map | `new HashMap<Integer, Integer>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L56) |
| `hoverColumn` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L58) |
| `hasFilterIcon` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L59) |
| `isFiltered` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L60) |
| `sortArrow` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L61) |
| `hoverFilter` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L62) |
| `column` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L63) |
| `stroke` (static) | `Stroke` | scalar-or-object | `new BasicStroke(1.0F, BasicStroke.CAP_ROUND, BasicStroke.JOIN_ROUND)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L65) |
| `dist2` (static) | `float[]` | array | `{0, 1}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L66) |
| `dist3` (static) | `float[]` | array | `{0, 0.5F, 1}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L67) |
| `colorFilterIcon0` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L69) |
| `colorFilterIcon0Hover` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L70) |
| `colorFilterIcon1` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L71) |
| `colorFilterIcon2` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L72) |
| `colorFilterIcon2Hover` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L73) |
| `colorArrow` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L74) |
| `colorArrowFiltered` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L75) |
| `colorHeaderBorder0` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L76) |
| `colorHeaderBorder1` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L77) |
| `colorHeaderBorder2` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L78) |
| `colorHeader1` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L79) |
| `colorHeader1Filtered` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L80) |
| `colorHeader1Sorted` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L81) |
| `colorHeader1Hover` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L82) |
| `colorHeader1FilteredHover` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L83) |
| `colorHeader1SortedHover` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L84) |
| `colorHeader2` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L85) |
| `colorHeader2Filtered` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L86) |
| `colorHeader2Sorted` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L87) |
| `colorHeader2Hover` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L88) |
| `colorHeader2FilteredHover` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L89) |
| `colorHeader2SortedHover` | `Color` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L90) |

## iped.app.ui.controls.table.FilterTableHeaderRenderer$SpaceIcon

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L363) · herda `—` · implementa `Icon`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `width` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L364) |
| `height` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L364) |

Getters sem parâmetros (incluem propriedades computadas): [getIconWidth()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L369) → `int`; [getIconHeight()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/FilterTableHeaderRenderer.java#L373) → `int`.

## iped.app.ui.controls.table.MetadataValueSearchList

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/MetadataValueSearchList.java#L31) · herda `IPEDSearchList<ValueCount>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `7433141453098578420L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/MetadataValueSearchList.java#L32) |
| `lastFilteredValuesPerField` (static) | `HashMap<String, Set<ValueCount>>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/MetadataValueSearchList.java#L34) |
| `metadataSearch` | `MetadataSearch` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/MetadataValueSearchList.java#L36) |
| `menu` | `JPopupMenu` | scalar-or-object | `new ResizablePopupMenu()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/MetadataValueSearchList.java#L37) |
| `btFilter` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/MetadataValueSearchList.java#L38) |
| `fm` | `TableHeaderFilterManager` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/MetadataValueSearchList.java#L39) |
| `btClear` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/MetadataValueSearchList.java#L40) |

## iped.app.ui.controls.table.MetadataValueSearchList$<anonymous@116>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/MetadataValueSearchList.java#L116) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.table.MetadataValueSearchList$<anonymous@136>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/MetadataValueSearchList.java#L136) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.table.MetadataValueSearchList$<anonymous@63>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/MetadataValueSearchList.java#L63) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.controls.table.MetadataValueSearchList$<anonymous@81>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/controls/table/MetadataValueSearchList.java#L81) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.filterdecisiontree.CombinedFilterer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L36) · herda `—` · implementa `IResultSetFilterer, IFilterChangeListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `rootNode` | `OperandNode` | scalar-or-object | `new OperandNode(Operand.OR)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L37) |
| `cachedBitSet` | `Map<IFilter, FutureBitSetResult>` | map | `new HashMap<IFilter, FutureBitSetResult>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L39) |
| `queueCount` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L41) |
| `cbs` | `CombinedBitSet` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L43) |

Getters sem parâmetros (incluem propriedades computadas): [getDefinedFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L45) → `List`; [getFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L52) → `IFilter`; [getRootNode()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L236) → `OperandNode`; [hasFilters()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L526) → `boolean`; [hasFiltersApplied()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L531) → `boolean`.

## iped.app.ui.filterdecisiontree.CombinedFilterer$<anonymous@53>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L53) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.filterdecisiontree.CombinedFilterer$CombinedBitSet

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L267) · herda `—` · implementa `Future<RoaringBitmap[]>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `input` | `MultiSearchResult` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L268) |
| `op` | `OperandNode` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L269) |
| `result` | `RoaringBitmap[]` | array | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L270) |
| `canceled` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L271) |
| `thread` | `Thread` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L272) |
| `resultFinished` | `Semaphore` | scalar-or-object | `new Semaphore(1)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L273) |

Getters sem parâmetros (incluem propriedades computadas): [isCancelled()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L307) → `boolean`; [isDone()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L312) → `boolean`; [get()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L317) → `RoaringBitmap[]`.

## iped.app.ui.filterdecisiontree.CombinedFilterer$CombinedBitSet$<anonymous@286>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L286) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.filterdecisiontree.CombinedFilterer$FutureBitSetResult

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L76) · herda `—` · implementa `Future<RoaringBitmap[]>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `csf` | `CaseSearcherFilter` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L77) |
| `filter` | `IFilter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L78) |
| `bitsets` | `RoaringBitmap[]` | array | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L79) |
| `isInverted` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L80) |
| `combinedFilterer` | `CombinedFilterer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L81) |

Getters sem parâmetros (incluem propriedades computadas): [isCancelled()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L102) → `boolean`; [isDone()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L107) → `boolean`; [get()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/CombinedFilterer.java#L116) → `RoaringBitmap[]`.

## iped.app.ui.filterdecisiontree.DecisionNode

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/DecisionNode.java#L6) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `parent` | `DecisionNode` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/DecisionNode.java#L7) |
| `children` | `List<DecisionNode>` | collection | `new ArrayList<DecisionNode>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/DecisionNode.java#L8) |
| `inverted` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/DecisionNode.java#L9) |

Getters sem parâmetros (incluem propriedades computadas): [getParent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/DecisionNode.java#L11) → `DecisionNode`; [getChildren()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/DecisionNode.java#L15) → `List<DecisionNode>`; [isInverted()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/DecisionNode.java#L23) → `boolean`.

## iped.app.ui.filterdecisiontree.FilterNode

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/FilterNode.java#L5) · herda `DecisionNode` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `filter` | `IFilter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/FilterNode.java#L6) |

Getters sem parâmetros (incluem propriedades computadas): [getFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/FilterNode.java#L12) → `IFilter`.

## iped.app.ui.filterdecisiontree.OperandNode

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandNode.java#L5) · herda `DecisionNode` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `operand` | `Operand` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandNode.java#L11) |
| `ANDSTR` (static) | `String` | scalar-or-object | `Messages.get("Operand.AND")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandNode.java#L13) |
| `ORSTR` (static) | `String` | scalar-or-object | `Messages.get("Operand.OR")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandNode.java#L14) |

Getters sem parâmetros (incluem propriedades computadas): [getOperand()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandNode.java#L44) → `Operand`.

## iped.app.ui.filterdecisiontree.OperandNode$Operand

`ENUM` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandNode.java#L7) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `AND` (enum) (static) | `Operand` | scalar-or-object | `new Operand()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandNode.java#L8) |
| `OR` (enum) (static) | `Operand` | scalar-or-object | `new Operand()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandNode.java#L8) |

## iped.app.ui.filterdecisiontree.OperandPopupMenu

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L21) · herda `JPopupMenu` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `orMenuitem` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L22) |
| `andMenuitem` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L23) |
| `changeOperandMenuitem` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L24) |
| `inverMenuitem` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L25) |
| `sliderMenuItem` | `SliderMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L26) |
| `logicFilterer` | `CombinedFilterer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L28) |
| `filtersTree` | `JTree` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L29) |
| `op` | `DecisionNode` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L30) |
| `INVERT_FILTER_STR` (static) | `String` | scalar-or-object | `Messages.get("OperandMenu.invertFilter")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L32) |
| `CHANGE_STR` (static) | `String` | scalar-or-object | `Messages.get("OperandMenu.changeOperand")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L33) |
| `ADD_AND_OPERAND` (static) | `String` | scalar-or-object | `Messages.get("OperandMenu.addAnd")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L34) |
| `ADD_OR_OPERAND` (static) | `String` | scalar-or-object | `Messages.get("OperandMenu.addOr")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L35) |
| `REMOVE_NODE_STR` (static) | `String` | scalar-or-object | `Messages.get("OperandMenu.removeNode")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L36) |
| `removeMenuitem` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L38) |
| `gotToRefMenuItem` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filterdecisiontree/OperandPopupMenu.java#L39) |

## iped.app.ui.filters.EqualsFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/EqualsFilter.java#L14) · herda `ValueFilter` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.filters.FilterTransferHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/FilterTransferHandler.java#L26) · herda `TransferHandler` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `filterFlavor` (static) | `DataFlavor` | scalar-or-object | `new DataFlavor(IFilter.class, "iped.IFilter")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/FilterTransferHandler.java#L28) |
| `filterNodeFlavor` (static) | `DataFlavor` | scalar-or-object | `new DataFlavor(FilterNode.class, "iped.FilterNode")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/FilterTransferHandler.java#L29) |
| `operandNodeFlavor` (static) | `DataFlavor` | scalar-or-object | `new DataFlavor(OperandNode.class, "iped.OperandNode")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/FilterTransferHandler.java#L30) |
| `parentOperandNodeFlavor` (static) | `DataFlavor` | scalar-or-object | `new DataFlavor(OperandNode.class, "iped.parentOperandNode")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/FilterTransferHandler.java#L31) |
| `combinedFilterer` | `CombinedFilterer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/FilterTransferHandler.java#L32) |
| `filtersPanel` | `FiltersPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/FilterTransferHandler.java#L33) |

## iped.app.ui.filters.FilterTransferHandler$<anonymous@70>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/FilterTransferHandler.java#L70) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `filterFlavors` | `DataFlavor[]` | array | `{filterFlavor, filterNodeFlavor, operandNodeFlavor}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/FilterTransferHandler.java#L71) |

Getters sem parâmetros (incluem propriedades computadas): [getTransferDataFlavors()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/FilterTransferHandler.java#L78) → `DataFlavor[]`.

## iped.app.ui.filters.QueryFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/QueryFilter.java#L9) · herda `—` · implementa `IQueryFilter`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `query` | `Query` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/QueryFilter.java#L10) |
| `title` | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/QueryFilter.java#L11) |

Getters sem parâmetros (incluem propriedades computadas): [getQuery()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/QueryFilter.java#L22) → `Query`; [hashCode()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/QueryFilter.java#L31) → `int`.

## iped.app.ui.filters.StartsWithFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/StartsWithFilter.java#L15) · herda `ValueFilter` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `stopOrd` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/StartsWithFilter.java#L17) |

## iped.app.ui.filters.ValueFilter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/ValueFilter.java#L27) · herda `MetadataSearchable` · implementa `IResultSetFilter`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `field` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/ValueFilter.java#L29) |
| `value` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/ValueFilter.java#L30) |
| `refOrd` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/ValueFilter.java#L31) |
| `refVal` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/ValueFilter.java#L32) |
| `isNumeric` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/ValueFilter.java#L33) |
| `isFloat` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/ValueFilter.java#L34) |
| `isDouble` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/filters/ValueFilter.java#L35) |

## iped.app.ui.parallelsorter.ParallelRowSorter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L112) · herda `RowSorter<M>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `sortsOnUpdates` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L116) |
| `viewToModel` | `Row[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L121) |
| `modelToView` | `int[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L126) |
| `comparators` | `Comparator[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L131) |
| `isSortable` | `boolean[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L136) |
| `cachedSortKeys` | `SortKey[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L141) |
| `sortComparators` | `Comparator[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L146) |
| `filter` | `RowFilter<? super M, ? super I>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L151) |
| `filterEntry` | `FilterEntry` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L157) |
| `sortKeys` | `List<SortKey>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L162) |
| `useToString` | `boolean[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L167) |
| `sorted` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L173) |
| `maxSortKeys` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L178) |
| `modelWrapper` | `ModelWrapper<M, I>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L183) |
| `modelRowCount` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L189) |
| `sortingUpdated` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L489) |

Getters sem parâmetros (incluem propriedades computadas): [getModelWrapper()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L230) → `ModelWrapper<M, I>`; [getModel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L239) → `M`; [getSortKeys()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L330) → `List<? extends SortKey>`; [getMaxSortKeys()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L372) → `int`; [getSortsOnUpdates()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L395) → `boolean`; [getRowFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L426) → `RowFilter<? super M, ? super I>`; [isUnsorted()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L539) → `boolean`; [getViewRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L829) → `int`; [getModelRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L840) → `int`; [isTransformed()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L1006) → `boolean`.

## iped.app.ui.parallelsorter.ParallelRowSorter$FilterEntry

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L1350) · herda `RowFilter.Entry<M, I>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `modelIndex` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L1354) |

Getters sem parâmetros (incluem propriedades computadas): [getModel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L1356) → `M`; [getValueCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L1360) → `int`; [getIdentifier()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L1372) → `I`.

## iped.app.ui.parallelsorter.ParallelRowSorter$ModelWrapper

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L1264) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getModel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L1276) → `M`; [getColumnCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L1283) → `int`; [getRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L1290) → `int`.

## iped.app.ui.parallelsorter.ParallelRowSorter$Row

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L1382) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `modelIndex` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L1383) |

## iped.app.ui.parallelsorter.ParallelRowSorter$RowComparator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L1390) · herda `—` · implementa `Comparator<Row>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `sorter` | `ParallelRowSorter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelRowSorter.java#L1392) |

## iped.app.ui.parallelsorter.ParallelTableRowSorter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelTableRowSorter.java#L130) · herda `ParallelRowSorter<M, Integer>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `COMPARABLE_COMPARATOR` (static) | `Comparator` | scalar-or-object | `new ComparableComparator()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelTableRowSorter.java#L134) |
| `tableModel` | `M` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelTableRowSorter.java#L139) |
| `stringConverter` | `TableStringConverter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelTableRowSorter.java#L144) |

Getters sem parâmetros (incluem propriedades computadas): [getStringConverter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelTableRowSorter.java#L197) → `TableStringConverter`.

## iped.app.ui.parallelsorter.ParallelTableRowSorter$ComparableComparator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelTableRowSorter.java#L300) · herda `—` · implementa `Comparator`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.parallelsorter.ParallelTableRowSorter$TableRowSorterModelWrapper

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelTableRowSorter.java#L255) · herda `ModelWrapper<M, Integer>` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getModel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelTableRowSorter.java#L256) → `M`; [getColumnCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelTableRowSorter.java#L260) → `int`; [getRowCount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/parallelsorter/ParallelTableRowSorter.java#L264) → `int`.

## iped.app.ui.popups.FieldValuePopupMenu

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L35) · herda `JPopupMenu` · implementa `ActionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `STARTS_WITH_STR` (static) | `String` | scalar-or-object | `Messages.get("FieldValuePopupMenu.StartsWith")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L36) |
| `EQUALS_STR` (static) | `String` | scalar-or-object | `Messages.get("FieldValuePopupMenu.Equals")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L37) |
| `NON_EMPTY_STR` (static) | `String` | scalar-or-object | `Messages.get("FieldValuePopupMenu.NonEmpty")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L38) |
| `EMPTY_STR` (static) | `String` | scalar-or-object | `Messages.get("FieldValuePopupMenu.Empty")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L39) |
| `NOT_CONTAINS_STR` (static) | `String` | scalar-or-object | `Messages.get("FieldValuePopupMenu.NotContains")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L40) |
| `AFTER_STR` (static) | `String` | scalar-or-object | `Messages.get("FieldValuePopupMenu.After")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L41) |
| `BEFORE_STR` (static) | `String` | scalar-or-object | `Messages.get("FieldValuePopupMenu.Before")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L42) |
| `FILTER_GREATER_THAN_STR` (static) | `String` | scalar-or-object | `Messages.get("FieldValuePopupMenu.GreaterThan")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L43) |
| `FILTER_LESS_THAN_STR` (static) | `String` | scalar-or-object | `Messages.get("FieldValuePopupMenu.LessThan")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L44) |
| `CONTAINS_STR` (static) | `String` | scalar-or-object | `Messages.get("FieldValuePopupMenu.Contains")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L45) |
| `CLEAR` (static) | `String` | scalar-or-object | `Messages.get("FieldValuePopupMenu.Clear")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L46) |
| `FILTER` (static) | `String` | scalar-or-object | `Messages.get("FieldValuePopupMenu.Filter")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L47) |
| `filterLessThan` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L49) |
| `filterGreaterThan` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L50) |
| `itemId` | `IItemId` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L51) |
| `field` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L52) |
| `value` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L53) |
| `isDate` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L54) |
| `fm` | `TableHeaderFilterManager` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L55) |
| `ms` | `MetadataSearchable` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L56) |
| `df` | `SimpleDateFormat` | scalar-or-object | `new SimpleDateFormat(Messages.getString("ResultTableModel.DateFormat"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L58) |
| `filterContains` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L59) |
| `filterNotContains` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L60) |
| `filterEmpty` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L61) |
| `filterNonEmpty` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L62) |
| `btValue` | `JButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L63) |
| `filterEquals` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L64) |
| `filterStartsWith` | `JMenuItem` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L65) |
| `parentMenus` | `HashMap<JMenuItem, JMenu>` | map | `new HashMap<JMenuItem, JMenu>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/popups/FieldValuePopupMenu.java#L67) |

## iped.app.ui.splash.SplashScreenManager

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/SplashScreenManager.java#L18) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `maxProgress` (static) | `int` | scalar-or-object | `2300` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/SplashScreenManager.java#L26) |
| `minProgress` (static) | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/SplashScreenManager.java#L31) |

## iped.app.ui.splash.SplashScreenManager$<anonymous@46>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/SplashScreenManager.java#L46) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.splash.StartUpControl

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/StartUpControl.java#L7) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `ipedChildProcessPID` (static) | `String` | scalar-or-object | `"iped.childProcessPID" ⇒ iped.childProcessPID` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/StartUpControl.java#L8) |

Getters sem parâmetros (incluem propriedades computadas): [getCurrentProcessSize()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/StartUpControl.java#L10) → `int`; [getTempFolder()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/StartUpControl.java#L24) → `File`.

## iped.app.ui.splash.StartUpControlClient

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/StartUpControlClient.java#L7) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `finished` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/StartUpControlClient.java#L8) |

## iped.app.ui.splash.StartUpControlClient$<anonymous@11>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/StartUpControlClient.java#L11) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.splash.StartUpControlServer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/StartUpControlServer.java#L7) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `finished` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/StartUpControlServer.java#L8) |
| `progress` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/StartUpControlServer.java#L9) |

Getters sem parâmetros (incluem propriedades computadas): [isFinished()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/StartUpControlServer.java#L76) → `boolean`; [getProgress()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/StartUpControlServer.java#L80) → `int`.

## iped.app.ui.splash.StartUpControlServer$<anonymous@12>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/splash/StartUpControlServer.java#L12) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.themes.DarkTheme

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/DarkTheme.java#L7) · herda `Theme` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/DarkTheme.java#L59) → `String`.

## iped.app.ui.themes.LightTheme

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/LightTheme.java#L7) · herda `Theme` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/LightTheme.java#L31) → `String`.

## iped.app.ui.themes.Theme

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/Theme.java#L10) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `uiMap` | `Map<Object, Object>` | map | `new HashMap<Object, Object>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/Theme.java#L11) |
| `dockMap` | `Map<String, Color>` | map | `new HashMap<String, Color>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/Theme.java#L12) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/Theme.java#L14) → `String`; [getDockSettings()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/Theme.java#L44) → `Map<String, Color>`.

## iped.app.ui.themes.ThemeManager

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L31) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `instance` (static) | `ThemeManager` | scalar-or-object | `new ThemeManager()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L32) |
| `savedDefaults` | `Map<Object, Object>` | map | `new HashMap<Object, Object>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L33) |
| `themes` | `List<Theme>` | collection | `new ArrayList<Theme>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L34) |
| `currentTheme` | `Theme` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L35) |

Getters sem parâmetros (incluem propriedades computadas): [getInstance()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L37) → `ThemeManager`; [getThemes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L71) → `List<Theme>`; [getCurrentTheme()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L75) → `Theme`; [getSelectedThemeFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L126) → `File`.

## iped.app.ui.themes.ThemeManager$<anonymous@91>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L91) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.themes.ThemeManager$<anonymous@91>$<anonymous@99>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L99) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.themes.ThemeManager$TreeIconPainter

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L169) · herda `—` · implementa `Painter`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `expanded` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L171) |
| `selected` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L172) |
| `defaultColor` (static) | `Color` | scalar-or-object | `new Color(100, 100, 101)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/themes/ThemeManager.java#L173) |

## iped.app.ui.utils.JTextFieldLimited

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/JTextFieldLimited.java#L8) · herda `JTextField` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-4312467193947299492L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/JTextFieldLimited.java#L10) |

## iped.app.ui.utils.JTextFieldLimited$<anonymous@13>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/JTextFieldLimited.java#L13) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-672527266979603682L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/JTextFieldLimited.java#L14) |

## iped.app.ui.utils.PanelsLayout

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/PanelsLayout.java#L34) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `dir` (static) | `File` | scalar-or-object | `new File(System.getProperty("user.home"), ".iped")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/PanelsLayout.java#L35) |
| `file` (static) | `File` | scalar-or-object | `new File(dir, "PanelsLayout.dat")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/PanelsLayout.java#L36) |
| `fileExt` (static) | `File` | scalar-or-object | `new File(dir, "PanelsLayoutExt.dat")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/PanelsLayout.java#L37) |

## iped.app.ui.utils.UiIconSize

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/UiIconSize.java#L13) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `file` (static) | `File` | scalar-or-object | `new File(System.getProperty("user.home") + "/.iped", "UiIconSize.txt")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/UiIconSize.java#L14) |
| `keys` (static) | `String[]` | array | `new String[]{"CatIconSize", "GalleryIconSize", "TableIconSize"}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/UiIconSize.java#L15) |
| `comments` (static) | `String[]` | array | `new String[]{"for categories", "in the gallery", "in tables and other UI elements"}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/UiIconSize.java#L16) |
| `lastSavedKey` (static) | `String` | scalar-or-object | `"LastSaved" ⇒ LastSaved` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/UiIconSize.java#L18) |
| `defaultSizes` (static) | `int[]` | array | `new int[]{IconManager.defaultCategorySize, IconManager.defaultGallerySize, IconManager.defaultSize}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/UiIconSize.java#L19) |

## iped.app.ui.utils.UiScale

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/UiScale.java#L14) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `AUTO` (static) | `String` | scalar-or-object | `"auto" ⇒ auto` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/UiScale.java#L16) |
| `file` (static) | `File` | scalar-or-object | `new File(System.getProperty("user.home") + "/.iped", "UiScale.txt")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/UiScale.java#L17) |
| `key` (static) | `String` | scalar-or-object | `"uiScale" ⇒ uiScale` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/utils/UiScale.java#L18) |

## iped.app.ui.viewers.AttachmentSearcherImpl

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/AttachmentSearcherImpl.java#L25) · herda `—` · implementa `AttachmentSearcher`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `selectedHashOrds` | `SparseBitSet` | scalar-or-object | `new SparseBitSet()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/AttachmentSearcherImpl.java#L27) |
| `sdv` | `SortedDocValues` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/AttachmentSearcherImpl.java#L28) |

## iped.app.ui.viewers.HexSearcherImpl

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L31) · herda `—` · implementa `HexSearcher`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.viewers.HexSearcherImpl$GetResultsSearch

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L44) · herda `CancelableWorker<String, Integer>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `progressMonitor` | `ProgressDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L46) |
| `max_terms` | `int` | scalar-or-object | `10000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L47) |
| `data` | `SeekableInputStream` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L48) |
| `charset` | `Charset` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L49) |
| `highlightTerms` | `Set<String>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L50) |
| `offset` | `long` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L51) |
| `searchString` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L52) |
| `ignoreCaseSearch` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L53) |
| `app` | `App` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L54) |
| `codeArea` | `CodeArea` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L55) |
| `painter` | `HighlightCodeAreaPainter` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L56) |
| `hits` | `Hits` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L57) |
| `resultSearch` | `JLabel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L58) |
| `max_hits` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L59) |

## iped.app.ui.viewers.SearchMatchComparator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/HexSearcherImpl.java#L441) · herda `—` · implementa `Comparator<HighlightCodeAreaPainter.SearchMatch>`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.app.ui.viewers.TextViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/viewers/TextViewer.java#L9) · herda `ATextViewer` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

