# iped-geo: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.geo.AbstractMapCanvas

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L18) · herda `Canvas` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L22) |
| `ALLMARKERS_TAG` (static) | `String` | scalar-or-object | `"allmarkers" ⇒ allmarkers` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L23) |
| `mapSelectionListener` | `MapSelectionListener` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L24) |
| `markerEventListener` | `MarkerEventListener` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L25) |
| `markerCheckBoxListener` | `MarkerCheckBoxListener` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L26) |
| `tourOrder` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L27) |
| `loaded` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L28) |
| `onChangeTileServer` | `ActionListener` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L30) |
| `onLoadRunnables` | `ArrayList<Runnable>` | collection | `new ArrayList<Runnable>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L32) |
| `checkMapToApply` | `HashMap<String, Boolean>` | map | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L34) |
| `selectionMapToApply` | `HashMap<String, Boolean>` | map | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L35) |
| `leadSelectionToApply` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L36) |
| `saveRunnable` | `Runnable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L37) |

Getters sem parâmetros (incluem propriedades computadas): [isConnected()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L52) → `boolean`; [getContainer()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L54) → `Component`; [getMapSelectionListener()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L58) → `MapSelectionListener`; [getMarkerEventListener()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L66) → `MarkerEventListener`; [getMarkerCheckBoxListener()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L74) → `MarkerCheckBoxListener`; [getSaveRunnable()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L82) → `Runnable`; [getToolBarHtml()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L145) → `String`; [getLeadSelectionToApply()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L153) → `String`; [getTourOrder()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L184) → `String`; [isLoaded()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/AbstractMapCanvas.java#L200) → `boolean`.

## iped.geo.MapSelectionListener

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/MapSelectionListener.java#L3) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.MarkerCheckBoxListener

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/MarkerCheckBoxListener.java#L3) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.MarkerEventListener

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/MarkerEventListener.java#L5) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.AppMapMarkerEventListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapMarkerEventListener.java#L12) · herda `—` · implementa `MarkerEventListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `mapaPanel` | `AppMapPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapMarkerEventListener.java#L13) |
| `mapViewer` | `MapViewer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapMarkerEventListener.java#L14) |

## iped.geo.impl.AppMapPanel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L50) · herda `JPanel` · implementa `Consumer<Object[]>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L55) |
| `resultsProvider` | `IMultiSearchResultProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L56) |
| `guiProvider` | `GUIProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L57) |
| `mcf` | `MapCanvasFactory` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L58) |
| `mapViewer` | `MapViewer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L59) |
| `browserCanvas` | `AbstractMapCanvas` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L61) |
| `mapaDesatualizado` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L62) |
| `kmlResult` | `KMLResult` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L64) |
| `resultsTable` | `JTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L65) |
| `mapSrcSelected` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L66) |
| `changeTileServer` | `ActionListener` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L67) |
| `tilesSourceURL` | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L69) |
| `savedTilesSourceURL` | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L69) |
| `mpConfig` | `MapPanelConfig` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L70) |
| `gpsProgressBar` | `JProgressBar` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L72) |
| `lastPropertyChangeListener` | `PropertyChangeListener` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L78) |
| `fieldNames` (static) | `String[]` | array | `{"GEOMETRIC_SIMPLE", "GEOMETRIC_COMPLEX", "GEOMETRIC_MULTIPOLYGON", "GEOJSON"}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L80) |
| `loadState` | `MapLoadState` | scalar-or-object | `MapLoadState.NOTLOADED` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L86) |
| `mapLoadWorker` | `GetResultsJSWorker` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L90) |
| `jsWorker` | `GetResultsJSWorker` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L94) |
| `geoReferencedBitmap` | `RoaringBitmap[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L96) |
| `lastMid` | `String` | scalar-or-object | `"" ⇒` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L437) |
| `lastPos` | `int` | scalar-or-object | `-1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L438) |
| `lastMidReset` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L439) |
| `lastMidTableModelListener` | `LastMidTableModelListener` | scalar-or-object | `new LastMidTableModelListener()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L456) |
| `trackSortFields` (static) | `String[]` | array | `{BasicProps.NAME}` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L497) |

Getters sem parâmetros (incluem propriedades computadas): [isMapOutDated()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L383) → `boolean`; [getResultsProvider()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L408) → `IMultiSearchResultProvider`; [getMapViewer()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L489) → `MapViewer`; [getTrackSiblings()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L499) → `IItemId[]`; [getSelectedJSONFeature()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L533) → `String`; [getSelectedRegexFeatures()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L550) → `String[]`.

## iped.geo.impl.AppMapPanel$<anonymous@115>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L115) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.AppMapPanel$<anonymous@150>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L150) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `lastTileServerChange` | `PropertyChangeListener` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L151) |

## iped.geo.impl.AppMapPanel$<anonymous@150>$<anonymous@157>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L157) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.AppMapPanel$<anonymous@150>$<anonymous@170>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L170) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.AppMapPanel$<anonymous@150>$<anonymous@170>$<anonymous@173>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L173) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.AppMapPanel$<anonymous@150>$<anonymous@170>$<anonymous@173>$<anonymous@185>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L185) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.AppMapPanel$<anonymous@150>$<anonymous@204>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L204) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.AppMapPanel$<anonymous@276>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L276) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.AppMapPanel$<anonymous@305>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L305) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.AppMapPanel$LastMidTableModelListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L445) · herda `—` · implementa `TableModelListener`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.AppMapPanel$MapLoadState

`ENUM` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L82) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `NOTLOADED` (enum) (static) | `MapLoadState` | scalar-or-object | `new MapLoadState()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L83) |
| `LOADING` (enum) (static) | `MapLoadState` | scalar-or-object | `new MapLoadState()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L83) |
| `LOADED` (enum) (static) | `MapLoadState` | scalar-or-object | `new MapLoadState()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapPanel.java#L83) |

## iped.geo.impl.AppMapSelectionListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapSelectionListener.java#L13) · herda `—` · implementa `MapSelectionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `mapaPanel` | `AppMapPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMapSelectionListener.java#L14) |

## iped.geo.impl.AppMarkerCheckBoxListener

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMarkerCheckBoxListener.java#L8) · herda `—` · implementa `MarkerCheckBoxListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `mapaPanel` | `AppMapPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/AppMarkerCheckBoxListener.java#L9) |

## iped.geo.impl.JMapOptionsPane

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L43) · herda `JOptionPane` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L48) |
| `BING_URL` (static) | `String` | scalar-or-object | `"http://r{s}.ortho.tiles.virtualearth.net/tiles/r{quad}.png?g=1" ⇒ http://r{s}.ortho.tiles.virtualearth.net/tiles/r{quad}.png?g=1` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L49) |
| `OSM_URL` (static) | `String` | scalar-or-object | `"https://tile.openstreetmap.org/${z}/${x}/${y}.png" ⇒ https://tile.openstreetmap.org/${z}/${x}/${y}.png` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L50) |
| `userHome` (static) | `File` | scalar-or-object | `new File(System.getProperty("user.home"), ".iped")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L52) |
| `tileServerUrlFile` (static) | `File` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L54) |
| `googleApiKeyFile` (static) | `File` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L55) |
| `googleApiKey` (static) | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L56) |
| `dialog` | `JDialog` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L58) |
| `singleton` (static) | `JMapOptionsPane` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L59) |
| `url` | `String` | scalar-or-object | `"" ⇒` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L60) |
| `txTileLayerURl` | `JTextField` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L61) |
| `btnGoogleMaps` | `JRadioButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L62) |
| `cbGoogleTileType` | `JComboBox<String>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L64) |
| `rbOutraCache` | `String` | scalar-or-object | `"" ⇒` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L66) |
| `canceled` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L67) |
| `txGoogleApiKey` | `JTextField` | scalar-or-object | `new JTextField()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L68) |
| `defaultTilesSources` | `HashMap<String, String>` | map | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L69) |
| `btnLeaflet` | `JRadioButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L70) |
| `cbTileSrcs` | `JComboBox<String>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L71) |
| `rbOutra` | `JRadioButton` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L72) |

Getters sem parâmetros (incluem propriedades computadas): [getLastTileSourceURLFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L386) → `File`; [getLastGoogleAPIKey()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L398) → `File`; [getGoogleAPIKey()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L410) → `String`; [getSavedTilesSourceURL()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L429) → `String`; [getUrl()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L448) → `String`; [getGoogleMapType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L489) → `String`.

## iped.geo.impl.JMapOptionsPane$<anonymous@132>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L132) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.JMapOptionsPane$<anonymous@176>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L176) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.JMapOptionsPane$<anonymous@210>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L210) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.JMapOptionsPane$<anonymous@250>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L250) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.JMapOptionsPane$<anonymous@258>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L258) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.JMapOptionsPane$<anonymous@270>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L270) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.JMapOptionsPane$<anonymous@278>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L278) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.JMapOptionsPane$<anonymous@306>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L306) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.JMapOptionsPane$<anonymous@313>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L313) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.JMapOptionsPane$<anonymous@97>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/JMapOptionsPane.java#L97) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.MapCanvasFactory

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapCanvasFactory.java#L7) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `browserCanvasOS` | `MapCanvasOpenStreet` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapCanvasFactory.java#L9) |
| `appMapaPanel` | `AppMapPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapCanvasFactory.java#L10) |

## iped.geo.impl.MapCanvasFactory$<anonymous@28>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapCanvasFactory.java#L28) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.MapPanelConfig

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapPanelConfig.java#L15) · herda `—` · implementa `Configurable<UTF8Properties>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapPanelConfig.java#L19) |
| `GEO_CONFIG_FILE` (static) | `String` | scalar-or-object | `"GEOConfig.txt" ⇒ GEOConfig.txt` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapPanelConfig.java#L21) |
| `properties` | `UTF8Properties` | scalar-or-object | `new UTF8Properties()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapPanelConfig.java#L23) |
| `tileServerUrlPattern` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapPanelConfig.java#L24) |
| `defaultTilesSources` | `HashMap<String, String>` | map | `new HashMap<String, String>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapPanelConfig.java#L26) |
| `filter` (static) | `DirectoryStream.Filter<Path>` | scalar-or-object | `new Filter<Path>(){ @Override public boolean accept(Path entry) throws IOException { return entry.endsWith(GEO_CONFIG_FILE); } }` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapPanelConfig.java#L32) |

Getters sem parâmetros (incluem propriedades computadas): [getTileServerUrlPattern()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapPanelConfig.java#L28) → `String`; [getResourceLookupFilter()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapPanelConfig.java#L39) → `Filter<Path>`; [getDefaultTilesSources()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapPanelConfig.java#L76) → `HashMap<String, String>`; [getConfiguration()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapPanelConfig.java#L80) → `UTF8Properties`.

## iped.geo.impl.MapPanelConfig$<anonymous@32>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapPanelConfig.java#L32) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.MapViewer

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L26) · herda `—` · implementa `ResultSetViewer, TableModelListener, ListSelectionListener`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `resultsTable` | `JTable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L28) |
| `resultsProvider` | `IMultiSearchResultProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L29) |
| `guiProvider` | `GUIProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L30) |
| `mapaPanel` | `AppMapPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L31) |
| `dockable` | `DefaultSingleCDockable` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L32) |
| `desabilitaTemp` (static) | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L34) |
| `updatingCheckbox` (static) | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L35) |
| `geoReferencedQuery` (static) | `String` | scalar-or-object | `"common\\:geo\\:locations:*" ⇒ common\:geo\:locations:*` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L37) |
| `internaltableChanged` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L83) |
| `unprocessedChange` | `TableModelEvent` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L84) |
| `changedCheckBox` | `HashMap<IItemId, Boolean>` | map | `new HashMap<IItemId, Boolean>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L100) |

Getters sem parâmetros (incluem propriedades computadas): [getTitle()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L54) → `String`; [getID()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L59) → `String`; [getPanel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L64) → `JPanel`; [getGUIProvider()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L251) → `GUIProvider`.

## iped.geo.impl.MapViewer$<anonymous@206>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L206) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.impl.MapViewer$<anonymous@93>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/impl/MapViewer.java#L93) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.js.GetResultsJSWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L38) · herda `iped.viewers.api.CancelableWorker<KMLResult, Integer>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `app` | `IMultiSearchResultProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L39) |
| `colunas` | `String[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L40) |
| `progress` | `JProgressBar` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L41) |
| `contSemCoordenadas` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L42) |
| `itemsWithGPS` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L42) |
| `browserCanvas` | `AbstractMapCanvas` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L43) |
| `consumer` | `Consumer` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L44) |
| `minlongit` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L45) |
| `maxlongit` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L46) |
| `minlat` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L47) |
| `maxlat` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L48) |
| `lastResultBitmap` | `RoaringBitmap[]` | array | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L50) |
| `msource` | `IPEDMultiSource` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L51) |

## iped.geo.js.GetResultsJSWorker$<anonymous@183>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L183) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.js.GetResultsJSWorker$<anonymous@387>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/js/GetResultsJSWorker.java#L387) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.kml.GetResultsKMLWorker

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/GetResultsKMLWorker.java#L28) · herda `iped.viewers.api.CancelableWorker<KMLResult, Integer>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `app` | `IMultiSearchResultProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/GetResultsKMLWorker.java#L29) |
| `colunas` | `String[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/GetResultsKMLWorker.java#L30) |
| `progress` | `JProgressBar` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/GetResultsKMLWorker.java#L31) |
| `contSemCoordenadas` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/GetResultsKMLWorker.java#L32) |
| `itemsWithGPS` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/GetResultsKMLWorker.java#L32) |
| `consumer` | `Consumer<KMLResult>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/GetResultsKMLWorker.java#L33) |

## iped.geo.kml.KMLResult

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/KMLResult.java#L18) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `fDialog` (static) | `FileDialog` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/KMLResult.java#L19) |
| `guiProvider` | `GUIProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/KMLResult.java#L21) |
| `app` | `IMultiSearchResultProvider` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/KMLResult.java#L22) |
| `gpsItems` | `Map<IItemId, List<Integer>>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/KMLResult.java#L24) |
| `kmlResult` | `String` | scalar-or-object | `"" ⇒` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/KMLResult.java#L25) |
| `itemsWithGPS` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/KMLResult.java#L26) |

Getters sem parâmetros (incluem propriedades computadas): [getGPSItems()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/KMLResult.java#L36) → `Map<IItemId, List<Integer>>`; [getItemsWithGPS()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/KMLResult.java#L40) → `int`; [getKML()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/KMLResult.java#L44) → `String`.

## iped.geo.kml.PlaceMark

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/kml/PlaceMark.java#L3) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.localization.Messages

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/localization/Messages.java#L13) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `BUNDLE_NAME` (static) | `String` | scalar-or-object | `"iped-geo-messages" ⇒ iped-geo-messages` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/localization/Messages.java#L15) |
| `LOGGER` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(Messages.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/localization/Messages.java#L17) |
| `RESOURCE_BUNDLE` (static) | `ResourceBundle` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/localization/Messages.java#L19) |

Getters sem parâmetros (incluem propriedades computadas): [getKeys()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/localization/Messages.java#L45) → `Set<String>`.

## iped.geo.openstreet.JSInterfaceFunctionsOpenStreet

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/JSInterfaceFunctionsOpenStreet.java#L13) · herda `—` · implementa `JSInterfaceFunctions`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `map` | `MapCanvasOpenStreet` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/JSInterfaceFunctionsOpenStreet.java#L15) |

Getters sem parâmetros (incluem propriedades computadas): [getMap()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/JSInterfaceFunctionsOpenStreet.java#L17) → `MapCanvasOpenStreet`.

## iped.geo.openstreet.MapCanvasOpenStreet

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L32) · herda `AbstractMapCanvas` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L36) |
| `DARK_THEME_SCRIPT` (static) | `String` | scalar-or-object | `"applyDarkTheme();" ⇒ applyDarkTheme();` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L37) |
| `LIGHT_THEME_SCRIPT` (static) | `String` | scalar-or-object | `"applyLightTheme();" ⇒ applyLightTheme();` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L38) |
| `browser` | `WebView` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L39) |
| `webEngine` | `WebEngine` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L40) |
| `jfxPanel` | `JFXPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L41) |
| `jsInterface` | `JSInterfaceFunctionsOpenStreet` | scalar-or-object | `new JSInterfaceFunctionsOpenStreet(this)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L42) |
| `dragging` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L44) |
| `dragStartX` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L45) |
| `dragStartY` | `double` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L45) |
| `onLoadChange` | `ChangeListener<State>` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L46) |
| `url` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L48) |
| `lastGoogleApiKey` | `String` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L49) |
| `htmlloaded` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L50) |
| `sem` | `Semaphore` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L51) |
| `themeScript` | `String` | scalar-or-object | `MapCanvasOpenStreet.LIGHT_THEME_SCRIPT ⇒ applyLightTheme();` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L52) |

Getters sem parâmetros (incluem propriedades computadas): [getMainHtml()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L234) → `String`; [isConnected()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L334) → `boolean`; [getContainer()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L339) → `Component`.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@145>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L145) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@145>$<anonymous@149>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L149) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@171>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L171) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@207>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L207) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@310>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L310) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@317>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L317) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@354>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L354) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@401>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L401) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@448>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L448) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@482>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L482) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@498>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L498) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@511>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L511) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@529>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L529) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@550>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L550) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@569>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L569) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@596>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L596) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@619>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L619) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@638>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L638) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@657>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L657) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@65>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L65) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@65>$<anonymous@100>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L100) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@65>$<anonymous@108>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L108) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.openstreet.MapCanvasOpenStreet$<anonymous@65>$<anonymous@95>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/openstreet/MapCanvasOpenStreet.java#L95) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.parsers.GeofileParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L45) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L50) |
| `GPX_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("gpx") ⇒ application/gpx` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L51) |
| `KML_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("vnd.google-earth.kml+xml") ⇒ application/vnd.google-earth.kml+xml` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L52) |
| `JSON_GOOGLE_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("json-location") ⇒ application/json-location` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L53) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `MediaType.set(GPX_MIME, KML_MIME)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L55) |
| `ISTRACK` (static) | `String` | scalar-or-object | `"geo:isTrack" ⇒ geo:isTrack` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L56) |
| `FEATURE_STRING` (static) | `String` | scalar-or-object | `"geo:featureString" ⇒ geo:featureString` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L57) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L61). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `folderParser` | `kmeta.set` | `hasChildren` | `"true"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L135) |
| `folderParser` | `kmeta.set` | `TikaCoreProperties.CREATED` | `metadata.get(TikaCoreProperties.CREATED)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L136) |
| `folderParser` | `kmeta.set` | `TikaCoreProperties.MODIFIED` | `metadata.get(TikaCoreProperties.MODIFIED)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L137) |
| `folderParser` | `kmeta.set` | `HttpHeaders.CONTENT_TYPE` | `"text/plain"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L138) |
| `folderParser` | `kmeta.set` | `TikaCoreProperties.TITLE` | `folder.getName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L139) |
| `folderParser` | `kmeta.set` | `itemVirtualIdentifier` | `Integer.toString(id)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L141) |
| `folderParser` | `kmeta.set` | `parentVirtualIdentifier` | `Integer.toString(parentId)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L142) |
| `folderParser` | `kmeta.set` | `geo:isTrack` | `"1"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L144) |
| `folderParser` | `kmeta.set` | `geo:featureString` | `jsonArray.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L161) |
| `folderParser` | `extractor.parseEmbedded` | `featureStream` | `handler, kmeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L165) |
| `featureParser` | `kmeta.set` | `isDecodedData` | `Boolean.TRUE.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L186) |
| `featureParser` | `kmeta.set` | `TikaCoreProperties.CREATED` | `metadata.get(TikaCoreProperties.CREATED)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L187) |
| `featureParser` | `kmeta.set` | `TikaCoreProperties.MODIFIED` | `toDate(timestamp)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L190) |
| `featureParser` | `kmeta.set` | `HttpHeaders.CONTENT_TYPE` | `"text/plain"` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L192) |
| `featureParser` | `kmeta.set` | `parentVirtualIdentifier` | `Integer.toString(parentId)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L193) |
| `featureParser` | `kmeta.set` | `TikaCoreProperties.TITLE` | `title` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L198) |
| `featureParser` | `kmeta.set` | `geo:featureString` | `str` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L216) |
| `featureParser` | `kmeta.set` | `common:geo:locations` | `lat + ";" + lon` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L224) |
| `featureParser` | `kmeta.set` | `Metadata.ALTITUDE` | `alt` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L228) |
| `featureParser` | `extractor.parseEmbedded` | `featureStream` | `handler, kmeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L231) |

## iped.geo.parsers.kmlstore.FeatureListFactory

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/kmlstore/FeatureListFactory.java#L7) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.parsers.kmlstore.FeatureListFactoryRegister

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/kmlstore/FeatureListFactoryRegister.java#L7) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `registeredFactories` (static) | `List<FeatureListFactory>` | collection | `new ArrayList<FeatureListFactory>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/kmlstore/FeatureListFactoryRegister.java#L9) |

## iped.geo.parsers.kmlstore.Folder

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/kmlstore/Folder.java#L5) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `features` | `List<Object>` | collection | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/kmlstore/Folder.java#L6) |
| `name` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/kmlstore/Folder.java#L7) |
| `isTrack` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/kmlstore/Folder.java#L8) |

Getters sem parâmetros (incluem propriedades computadas): [getFeatures()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/kmlstore/Folder.java#L10) → `List<Object>`; [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/kmlstore/Folder.java#L18) → `String`; [isTrack()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/kmlstore/Folder.java#L26) → `boolean`.

## iped.geo.parsers.kmlstore.GPXFeatureListFactory

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/kmlstore/GPXFeatureListFactory.java#L27) · herda `—` · implementa `FeatureListFactory`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.parsers.kmlstore.KMLFeatureListFactory

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/kmlstore/KMLFeatureListFactory.java#L7) · herda `—` · implementa `FeatureListFactory`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.parsers.kmlstore.KMLParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/kmlstore/KMLParser.java#L25) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.webkit.AbstractWebkitMapCanvas

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/webkit/AbstractWebkitMapCanvas.java#L17) · herda `AbstractMapCanvas` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/webkit/AbstractWebkitMapCanvas.java#L21) |
| `browser` | `WebView` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/webkit/AbstractWebkitMapCanvas.java#L22) |
| `webEngine` | `WebEngine` | scalar-or-object | `null` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/webkit/AbstractWebkitMapCanvas.java#L23) |
| `jfxPanel` | `JFXPanel` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/webkit/AbstractWebkitMapCanvas.java#L24) |
| `jsInterface` | `JSInterfaceFunctions` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/webkit/AbstractWebkitMapCanvas.java#L26) |

## iped.geo.webkit.AbstractWebkitMapCanvas$<anonymous@31>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/webkit/AbstractWebkitMapCanvas.java#L31) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.webkit.AbstractWebkitMapCanvas$<anonymous@31>$<anonymous@38>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/webkit/AbstractWebkitMapCanvas.java#L38) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.webkit.AbstractWebkitMapCanvas$<anonymous@31>$<anonymous@43>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/webkit/AbstractWebkitMapCanvas.java#L43) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.webkit.AbstractWebkitMapCanvas$<anonymous@31>$<anonymous@49>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/webkit/AbstractWebkitMapCanvas.java#L49) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.webkit.AbstractWebkitMapCanvas$<anonymous@66>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/webkit/AbstractWebkitMapCanvas.java#L66) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.geo.webkit.JSInterfaceFunctions

`INTERFACE` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/webkit/JSInterfaceFunctions.java#L5) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.webkit.utils.KMLURLConnection

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/webkit/utils/KMLURLConnection.java#L8) · herda `URLConnection` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.webkit.utils.KMLURLStreamHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/webkit/utils/KMLURLStreamHandler.java#L8) · herda `URLStreamHandler` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.webkit.utils.KMLURLStreamHandlerFactory

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/webkit/utils/KMLURLStreamHandlerFactory.java#L6) · herda `—` · implementa `URLStreamHandlerFactory`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `PREFIX` (static) | `String` | scalar-or-object | `"sun.net.www.protocol" ⇒ sun.net.www.protocol` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/webkit/utils/KMLURLStreamHandlerFactory.java#L7) |

