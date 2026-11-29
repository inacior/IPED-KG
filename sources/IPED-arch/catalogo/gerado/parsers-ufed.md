# parsers-ufed: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.parsers.ufed.ReportGenerator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/ReportGenerator.java#L49) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `MIN_MESSAGES_TO_SHOW_MODAL` (static) | `int` | scalar-or-object | `500` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/ReportGenerator.java#L51) |
| `minChatSplitSize` | `int` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/ReportGenerator.java#L53) |
| `dateFormat` | `SimpleDateFormat` | scalar-or-object | `new SimpleDateFormat("yyyy-MM-dd")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/ReportGenerator.java#L55) |
| `timeFormat` | `SimpleDateFormat` | scalar-or-object | `new SimpleDateFormat("yyyy-MM-dd HH:mm:ss Z")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/ReportGenerator.java#L56) |
| `firstHtml` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/ReportGenerator.java#L57) |
| `chat` | `Chat` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/ReportGenerator.java#L58) |
| `isWhatsApp` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/ReportGenerator.java#L59) |
| `currentMsg` | `int` | scalar-or-object | `0` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/ReportGenerator.java#L60) |

Getters sem parâmetros (incluem propriedades computadas): [getNextMsgNum()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/ReportGenerator.java#L69) → `int`.

## iped.parsers.ufed.UfedAccountableParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedAccountableParser.java#L46) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-4738095481615972119L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedAccountableParser.java#L48) |
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(UfedAccountableParser.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedAccountableParser.java#L50) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `Set.of(MediaTypes.UFED_CONTACT_MIME, MediaTypes.UFED_USER_ACCOUNT_MIME)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedAccountableParser.java#L52) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedAccountableParser.java#L58). A expressão pode depender de configuração; não é uma lista avaliada.

## iped.parsers.ufed.UfedChatParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L42) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L44) |
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(UfedChatParser.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L46) |
| `UFED_CHAT_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-ufed-chat") ⇒ application/x-ufed-chat` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L48) |
| `UFED_CHAT_PREVIEW_MIME` (static) | `MediaType` | scalar-or-object | `MediaType.application("x-ufed-chat-preview") ⇒ application/x-ufed-chat-preview` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L50) |
| `appToMime` (static) | `Map<String, MediaType>` | map | `Map.ofEntries(Map.entry("whatsapp", MediaType.application("x-ufed-chat-preview-whatsapp")), Map.entry("telegram", MediaType.application("x-ufed-chat-preview-telegram")), Map.entry("skype", MediaType.application("x-ufed-chat-preview-skype")), Map.entry("facebook", MediaType.application("x-ufed-chat-preview-facebook")), Map.entry("signal", MediaType.application("x-ufed-chat-preview-signal")), Map.entry("snapchat", MediaType.application("x-ufed-chat-preview-snapchat")), Map.entry("threema", MediaType.application("x-ufed-chat-preview-threema")), Map.entry("tiktok", MediaType.application("x-ufed-ch … [completo em campos.json]` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L52) |
| `extractMessages` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L65) |
| `extractActivityLogs` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L66) |
| `ignoreEmptyChats` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L67) |
| `minChatSplitSize` | `int` | scalar-or-object | `6000000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L68) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `MediaType.set(UFED_CHAT_MIME)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L70) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L108). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parse` | `((IItem)item).setExtraAttribute` | `treeNode` | `Boolean.toString(true)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L126) |
| `parse` | `chatPreviewMeta.add` | `name` | `val` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L170) |
| `parse` | `chatPreviewMeta.set` | `TikaCoreProperties.TITLE` | `chatName` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L182) |
| `parse` | `chatPreviewMeta.set` | `itemVirtualIdentifier` | `virtualId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L183) |
| `parse` | `chatPreviewMeta.set` | `Indexer-Content-Type` | `previewMime.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L184) |
| `parse` | `chatPreviewMeta.set` | `isDecodedData` | `Boolean.toString(true)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L185) |
| `parse` | `extractor.parseEmbedded` | `chatStream` | `handler, chatPreviewMeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L188) |
| `extractMessages` | `messageMeta.set` | `TikaCoreProperties.TITLE` | `messageHandler.getTitle()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L216) |
| `extractMessages` | `messageMeta.set` | `Indexer-Content-Type` | `message.getMediaType().toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L217) |
| `extractMessages` | `messageMeta.set` | `parentVirtualIdentifier` | `chatVirtualId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L218) |
| `extractMessages` | `messageMeta.set` | `size` | `""` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L219) |
| `extractMessages` | `extractor.parseEmbedded` | `messageInput` | `handler, messageMeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L223) |
| `extractActivityLog` | `activityMeta.set` | `TikaCoreProperties.TITLE` | `activityHandler.getTitle()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L237) |
| `extractActivityLog` | `activityMeta.set` | `Indexer-Content-Type` | `activity.getMediaType().toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L238) |
| `extractActivityLog` | `activityMeta.set` | `parentVirtualIdentifier` | `chatVirtualId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L239) |
| `extractActivityLog` | `activityMeta.set` | `size` | `""` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L240) |
| `extractActivityLog` | `extractor.parseEmbedded` | `new EmptyInputStream()` | `handler, activityMeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L242) |

## iped.parsers.ufed.UfedEmailParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L62) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-4583682558447807906L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L64) |
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(UfedEmailParser.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L66) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `Collections.singleton(MediaTypes.UFED_EMAIL_MIME)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L68) |
| `formattingTags` (static) | `Set<String>` | collection | `new HashSet<>(Arrays.asList("b", "strong", "i", "em", "u", "mark", "s", "del", "ins", "code", "kbd", "samp", "var", "sub", "sup", "small"))` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L70) |
| `COLON` (static) | `String` | scalar-or-object | `":" ⇒ :` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L73) |
| `SRC_ATTR` (static) | `String` | scalar-or-object | `"src" ⇒ src` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L74) |
| `formatter` | `DateTimeFormatter` | scalar-or-object | `DateTimeFormatter.ofLocalizedDateTime(FormatStyle.LONG).localizedBy(LocaleResolver.getLocale()).withZone(ZoneId.systemDefault())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L76) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L83). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `parse` | `xhtmlMetadata.remove` | `Message-Body` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L122) |
| `parse` | `xhtmlMetadata.remove` | `ufed:jumpTargets` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L123) |
| `extractAttachments` | `attachMeta.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `attach.getFilename()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L157) |
| `extractAttachments` | `attachMeta.set` | `Indexer-Content-Type` | `attach.getContentType()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L158) |
| `extractAttachments` | `attachMeta.set` | `size` | `Integer.toString(attach.getUnreferencedContent().length)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L159) |
| `extractAttachments` | `attachMeta.set` | `TikaCoreProperties.TITLE` | `attachHandler.getTitle()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L162) |
| `extractAttachments` | `attachMeta.set` | `Indexer-Content-Type` | `attach.getMediaType().toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L163) |
| `extractAttachments` | `attachMeta.set` | `size` | `""` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L164) |
| `extractAttachments` | `extractor.parseEmbedded` | `inputStream` | `handler, attachMeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L167) |

## iped.parsers.ufed.UfedEmailParser$<anonymous@256>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L256) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.ufed.UfedMessageParser

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L52) · herda `AbstractParser` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-4738095481615972119L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L54) |
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(UfedMessageParser.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L56) |
| `SUPPORTED_TYPES` (static) | `Set<MediaType>` | collection | `Set.of(MediaTypes.UFED_MESSAGE_MIME)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L58) |
| `JSON_TEMP_ATTR` (static) | `String` | scalar-or-object | `"message:json" ⇒ message:json` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L60) |
| `chatMessageUfedIds` (static) | `Set<String>` | collection | `ConcurrentHashMap.newKeySet()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L62) |
| `gson` | `Gson` | scalar-or-object | `new GsonBuilder().registerTypeAdapterFactory(new OmitEmptyArraysTypeAdapterFactory()).addSerializationExclusionStrategy(new ExclusionStrategy(){ @Override public boolean shouldSkipField(FieldAttributes f) { return f.getName().equals("attributes"); } @Override public boolean shouldSkipClass(Class<?> clazz) { return false; } }).setPrettyPrinting().disableHtmlEscaping().setDateFormat(Messages.getString("UfedMessageParser.DateFormat")).create()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L64) |
| `extractActivityLogs` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L81) |
| `extractAttachments` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L82) |
| `extractSharedContacts` | `boolean` | scalar-or-object | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L83) |

`getSupportedTypes` retorna: `SUPPORTED_TYPES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L87). A expressão pode depender de configuração; não é uma lista avaliada.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `extractActivityLog` | `activityMeta.set` | `TikaCoreProperties.TITLE` | `activityHandler.getTitle()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L213) |
| `extractActivityLog` | `activityMeta.set` | `Indexer-Content-Type` | `activity.getMediaType().toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L214) |
| `extractActivityLog` | `activityMeta.set` | `size` | `""` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L215) |
| `extractActivityLog` | `extractor.parseEmbedded` | `new EmptyInputStream()` | `handler, activityMeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L217) |
| `extractAttachments` | `attachMeta.set` | `TikaCoreProperties.RESOURCE_NAME_KEY` | `attach.getFilename()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L236) |
| `extractAttachments` | `attachMeta.set` | `Indexer-Content-Type` | `attach.getContentType()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L237) |
| `extractAttachments` | `attachMeta.set` | `size` | `Integer.toString(attach.getUnreferencedContent().length)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L238) |
| `extractAttachments` | `attachMeta.set` | `TikaCoreProperties.TITLE` | `attachHandler.getTitle()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L241) |
| `extractAttachments` | `attachMeta.set` | `Indexer-Content-Type` | `attach.getMediaType().toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L242) |
| `extractAttachments` | `attachMeta.set` | `size` | `""` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L243) |
| `extractAttachments` | `extractor.parseEmbedded` | `inputStream` | `handler, attachMeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L246) |
| `extractSharedContacts` | `shareContactMeta.set` | `TikaCoreProperties.TITLE` | `contactHandler.getTitle()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L263) |
| `extractSharedContacts` | `shareContactMeta.set` | `Indexer-Content-Type` | `sharedContact.getMediaType().toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L264) |
| `extractSharedContacts` | `shareContactMeta.set` | `size` | `""` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L265) |
| `extractSharedContacts` | `extractor.parseEmbedded` | `sharedContactInput` | `handler, shareContactMeta, false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L269) |

## iped.parsers.ufed.UfedMessageParser$<anonymous@66>

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L66) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.ufed.handler.AccountableHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AccountableHandler.java#L24) · herda `BaseModelHandler<T>` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `fillMetadata` | `metadata.add` | `ufed:Photo:id` | `photo.getPhotoNodeId()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AccountableHandler.java#L44) |
| `fillMetadata` | `metadata.add` | `ufed:Photo:name` | `photo.getName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AccountableHandler.java#L45) |
| `fillMetadata` | `metadata.add` | `ufed:Photo:url` | `photo.getUrl()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AccountableHandler.java#L46) |
| `fillMetadata` | `metadata.add` | `UFED_META_PREFIX + key` | `value.getValue()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AccountableHandler.java#L51) |
| `fillMetadata` | `metadata.add` | `UFED_META_PREFIX + key + ":category"` | `value.getCategory()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AccountableHandler.java#L52) |
| `fillMetadata` | `metadata.add` | `UFED_META_PREFIX + key + ":domain"` | `value.getDomain()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AccountableHandler.java#L53) |

## iped.parsers.ufed.handler.AttachmentHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AttachmentHandler.java#L20) · herda `BaseModelHandler<Attachment>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(AttachmentHandler.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AttachmentHandler.java#L22) |

Getters sem parâmetros (incluem propriedades computadas): [getTitle()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AttachmentHandler.java#L100) → `String`.

## iped.parsers.ufed.handler.BaseModelHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L35) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(BaseModelHandler.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L37) |
| `maxTitleLen` (static) | `int` | scalar-or-object | `4096` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L39) |
| `model` | `T` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L41) |
| `item` | `IItemReader` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L42) |
| `skipJumpTargetsCheckOnAddLinkedItems` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L45) |
| `ignoreAttrs` (static) | `Set<String>` | collection | `Set.of("type", "path", "size", "deleted", "dedup_hash")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L47) |
| `ignoreFields` (static) | `Set<String>` | collection | `Set.of("Tags", "CreationTime", "ModifyTime", "AccessTime", "CoreFileSystemFileSystemNodeCreationTime", "CoreFileSystemFileSystemNodeModifyTime", "CoreFileSystemFileSystemNodeLastAccessTime", "CoreFileSystemFileSystemNodeDeletedTime", "UserMapping")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L55) |

Getters sem parâmetros (incluem propriedades computadas): [getTitle()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L116) → `String`; [getIgnoredFields()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L186) → `Set<String>`.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `updateLinkedItemsAndSharedHashes` | `metadata.set` | `linkedItemsProperty` | `linkedItems.toArray(new String[]{})` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L148) |
| `updateLinkedItemsAndSharedHashes` | `metadata.set` | `sharedHashesProperty` | `sharedHashes.toArray(new String[]{})` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L156) |
| `fillCommonMetadata` | `metadata.set` | `TikaCoreProperties.TITLE` | `getTitle()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L196) |
| `fillCommonMetadata` | `metadata.set` | `IpedDeletedEmbeddedItem` | `Boolean.toString(true)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L202) |
| `fillCommonMetadata` | `metadata.set` | `UFED_META_PREFIX + e.getKey()` | `e.getValue()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L209) |
| `fillCommonMetadata` | `metadata.set` | `UFED_META_PREFIX + "Info:" + info.getKey()` | `info.getValue()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L219) |
| `fillCommonMetadata` | `metadata.add` | `ufed:jumpTargets` | `jt.getId()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L224) |
| `fillFieldMetadata` | `metadata.add` | `UFED_META_PREFIX + key` | `DateUtils.formatDate((Date)value)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L258) |
| `fillFieldMetadata` | `metadata.add` | `UFED_META_PREFIX + key` | `value.toString()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L260) |
| `postProcessMetadata` | `metadata.remove` | `ufed:TimeStamp` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L268) |
| `postProcessMetadata` | `metadata.set` | `Communication:Date` | `date` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L269) |
| `postProcessMetadata` | `metadata.remove` | `ufed:Subject` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L272) |
| `postProcessMetadata` | `metadata.set` | `Message-Subject` | `subject` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L273) |
| `postProcessMetadata` | `metadata.remove` | `ufed:Body` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L276) |
| `postProcessMetadata` | `metadata.remove` | `ufed:Snippet` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L279) |
| `postProcessMetadata` | `metadata.set` | `ufed:isBodyFromSnippet` | `Boolean.toString(true)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L281) |
| `postProcessMetadata` | `metadata.set` | `Message-Body` | `body` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L284) |

## iped.parsers.ufed.handler.ChatActivityHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatActivityHandler.java#L10) · herda `BaseModelHandler<ChatActivity>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `source` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatActivityHandler.java#L12) |

Getters sem parâmetros (incluem propriedades computadas): [getTitle()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatActivityHandler.java#L37) → `String`.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `fillMetadata` | `metadata.add` | `ufed:Party:isPhoneOwner` | `Boolean.toString(model.getParticipant().isPhoneOwner())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatActivityHandler.java#L32) |

## iped.parsers.ufed.handler.ChatHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L40) · herda `BaseModelHandler<Chat>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ChatHandler.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L42) |

Getters sem parâmetros (incluem propriedades computadas): [getTitle()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L145) → `String`.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `fillMetadata` | `metadata.set` | `Conversation:id` | `model.getFieldId()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L58) |
| `fillMetadata` | `metadata.set` | `Conversation:Type` | `model.getChatType()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L61) |
| `fillMetadata` | `metadata.set` | `Conversation:Name` | `model.getName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L65) |
| `fillMetadata` | `metadata.set` | `Conversation:messagesCount` | `(int)model.getMessages().stream().filter((m)->!m.isSystemMessage()).count()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L69) |
| `fillMetadata` | `metadata.set` | `Conversation:Account` | `model.getAccount()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L72) |
| `fillMetadata` | `metadata.set` | `Conversation:Account:id` | `a.getUserID()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L74) |
| `fillMetadata` | `metadata.set` | `Conversation:Account:name` | `a.getName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L75) |
| `fillMetadata` | `metadata.set` | `Conversation:Account:phoneNumber` | `a.getPhoneNumber()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L76) |
| `fillMetadata` | `metadata.set` | `Conversation:Account:username` | `a.getUsername()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L77) |
| `fillMetadata` | `metadata.add` | `Conversation:Participants:count` | `Integer.toString(model.getParticipants().size())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L85) |
| `fillMetadata` | `metadata.set` | `Conversation:Admins:count` | `Long.toString(groupAdminsCount)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L99) |
| `fillMetadata` | `metadata.set` | `Conversation:isOwnerAdmin` | `true` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L104) |

## iped.parsers.ufed.handler.ContactHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ContactHandler.java#L24) · herda `AccountableHandler<Contact>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ContactHandler.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ContactHandler.java#L26) |

Getters sem parâmetros (incluem propriedades computadas): [getTitle()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ContactHandler.java#L78) → `String`.

## iped.parsers.ufed.handler.ContactPhotoHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ContactPhotoHandler.java#L13) · herda `BaseModelHandler<ContactPhoto>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(ContactPhotoHandler.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ContactPhotoHandler.java#L15) |

## iped.parsers.ufed.handler.EmailHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L23) · herda `BaseModelHandler<Email>` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getTitle()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L104) → `String`.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `fillMetadata` | `metadata.set` | `MESSAGE_ATTACHMENT_COUNT` | `Integer.toString(model.getAttachments().size())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L52) |
| `fillMetadata` | `metadata.set` | `Communication:Direction` | `ConversationConstants.DIRECTION_OUTGOING` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L58) |
| `fillMetadata` | `metadata.set` | `Communication:Direction` | `ConversationConstants.DIRECTION_INCOMING` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L60) |
| `fillMetadata` | `metadata.set` | `Communication:Direction` | `ConversationConstants.DIRECTION_INCOMING` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L64) |
| `fillMetadata` | `metadata.add` | `Message.MESSAGE_FROM` | `new EmailPartyStringBuilder().withName(from.getName()).withUserId(from.getIdentifier()).build()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L70) |
| `fillMetadata` | `metadata.add` | `Message.MESSAGE_FROM_NAME` | `from.getName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L71) |
| `fillMetadata` | `metadata.add` | `Message.MESSAGE_FROM_EMAIL` | `from.getIdentifier()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L72) |
| `fillMetadata` | `metadata.add` | `Message.MESSAGE_TO` | `new EmailPartyStringBuilder().withName(to.getName()).withUserId(to.getIdentifier()).build()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L77) |
| `fillMetadata` | `metadata.add` | `Message.MESSAGE_TO_NAME` | `to.getName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L78) |
| `fillMetadata` | `metadata.add` | `Message.MESSAGE_TO_EMAIL` | `to.getIdentifier()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L79) |
| `fillMetadata` | `metadata.add` | `Message.MESSAGE_CC` | `new EmailPartyStringBuilder().withName(to.getName()).withUserId(to.getIdentifier()).build()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L84) |
| `fillMetadata` | `metadata.add` | `Message.MESSAGE_CC_NAME` | `to.getName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L85) |
| `fillMetadata` | `metadata.add` | `Message.MESSAGE_CC_EMAIL` | `to.getIdentifier()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L86) |
| `fillMetadata` | `metadata.add` | `Message.MESSAGE_BCC` | `new EmailPartyStringBuilder().withName(to.getName()).withUserId(to.getIdentifier()).build()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L91) |
| `fillMetadata` | `metadata.add` | `Message.MESSAGE_BCC_NAME` | `to.getName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L92) |
| `fillMetadata` | `metadata.add` | `Message.MESSAGE_BCC_EMAIL` | `to.getIdentifier()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L93) |
| `fillMetadata` | `metadata.add` | `Message.MESSAGE_RECIPIENT_ADDRESS` | `addr` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L101) |

## iped.parsers.ufed.handler.InstantMessageHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L43) · herda `BaseModelHandler<InstantMessage>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(InstantMessageHandler.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L45) |
| `cache` | `Map<String, IItemReader>` | map | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L47) |
| `IGNORED_FIELDS` (static) | `Set<String>` | collection | `Set.of("Label", "Labels")` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L199) |

Getters sem parâmetros (incluem propriedades computadas): [getIgnoredFields()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L201) → `Set<String>`; [getTitle()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L260) → `String`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `loadFileReferenceInSourceModels` | `attachment.setField` | `comment` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L328) |
| `loadFileReferenceInSourceModels` | `attachment.setField` | `sourceModelReferenceId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L329) |
| `loadFileReferenceInSourceModels` | `attachment.setField` | `ContentType` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L330) |
| `loadFileReferenceInSourceModels` | `attachment.setField` | `Filename` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L331) |

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `fillMetadata` | `metadata.set` | `parentViewPosition` | `model.getAnchorId()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L64) |
| `fillMetadata` | `metadata.set` | `MESSAGE_ATTACHMENT_COUNT` | `Integer.toString(allAttachments.size())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L70) |
| `fillMetadata` | `metadata.set` | `Communication:Direction` | `ConversationConstants.DIRECTION_OUTGOING` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L76) |
| `fillMetadata` | `metadata.set` | `Communication:Direction` | `ConversationConstants.DIRECTION_INCOMING` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L78) |
| `fillMetadata` | `metadata.set` | `Communication:Direction` | `ConversationConstants.DIRECTION_INCOMING` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L82) |
| `fillMetadata` | `metadata.add` | `Communication:To` | `new ChatHandler(model.getChat()).getTitle(false, false)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L116) |
| `fillMetadata` | `metadata.add` | `Communication:To:id` | `chatId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L120) |
| `fillMetadata` | `metadata.add` | `Communication:To:name` | `chatName` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L125) |
| `fillMetadata` | `metadata.add` | `ufed:Label` | `label` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L132) |
| `fillMetadata` | `metadata.add` | `ufed:Reply:referenceId` | `replied.getInstantMessage().getId()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L157) |
| `fillMetadata` | `metadata.add` | `ufed:Reply:quotedMessageLabel` | `label` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L183) |
| `fillMetadata` | `metadata.set` | `ufed:isSystemMessage` | `Boolean.toString(true)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L190) |
| `fillMetadata` | `metadata.set` | `Geographic.LATITUDE` | `model.getPosition().getLatitude()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L194) |
| `fillMetadata` | `metadata.set` | `Geographic.LONGITUDE` | `model.getPosition().getLongitude()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L195) |

## iped.parsers.ufed.handler.PartyHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L26) · herda `BaseModelHandler<Party>` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `logger` (static) | `Logger` | scalar-or-object | `LoggerFactory.getLogger(PartyHandler.class)` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L28) |
| `source` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L30) |
| `cache` | `Map<String, IItemReader>` | map | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L31) |

Getters sem parâmetros (incluem propriedades computadas): [getTitle()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L129) → `String`.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `fillMetadata` | `metadata.add` | `prefix` | `getTitle()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L46) |
| `fillMetadata` | `metadata.add` | `prefix + CONVERSATION_SUFFIX_ID` | `StringUtils.firstNonBlank(model.getIdentifier(), ref.getUserID())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L49) |
| `fillMetadata` | `metadata.add` | `prefix + CONVERSATION_SUFFIX_NAME` | `StringUtils.firstNonBlank(model.getName(), ref.getName())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L50) |
| `fillMetadata` | `metadata.add` | `prefix + CONVERSATION_SUFFIX_PHONE` | `ref.getPhoneNumber()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L51) |
| `fillMetadata` | `metadata.add` | `prefix + CONVERSATION_SUFFIX_USERNAME` | `ref.getUsername()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L52) |
| `fillMetadata` | `metadata.add` | `prefix + CONVERSATION_SUFFIX_ID` | `model.getIdentifier()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L54) |
| `fillMetadata` | `metadata.add` | `prefix + CONVERSATION_SUFFIX_NAME` | `model.getName()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L55) |

## iped.parsers.ufed.handler.UserAccountHandler

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/UserAccountHandler.java#L12) · herda `AccountableHandler<UserAccount>` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getTitle()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/UserAccountHandler.java#L18) → `String`.

## iped.parsers.ufed.model.Accountable

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L13) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-1873500968452011349L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L15) |
| `photos` | `List<ContactPhoto>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L17) |
| `contactEntries` | `Map<String, List<ContactEntry>>` | map | `new LinkedHashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L19) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L27) → `String`; [getSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L28) → `String`; [getAccount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L29) → `String`; [getUserID()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L31) → `Optional<List<ContactEntry>>`; [getPhoneNumber()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L35) → `Optional<List<ContactEntry>>`; [getEmailAddress()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L39) → `Optional<List<ContactEntry>>`; [getContactEntries()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L43) → `Map<String, List<ContactEntry>>`; [getPhotos()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L47) → `List<ContactPhoto>`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getName` | `getFieldAsString` | `Name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L27) |
| `getSource` | `getFieldAsString` | `Source` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L28) |
| `getAccount` | `getFieldAsString` | `Account` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L29) |

## iped.parsers.ufed.model.Attachment

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L14) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-1061991406347039102L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L16) |
| `referencedFile` | `ReferencedFile` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L18) |
| `unreferencedContent` | `byte[]` | array | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L19) |
| `fileId` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L20) |

Getters sem parâmetros (incluem propriedades computadas): [getFilename()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L27) → `String`; [getContentType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L28) → `String`; [getURL()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L29) → `String`; [getTitle()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L30) → `String`; [getTranscript()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L31) → `String`; [getAttachmentExtractedPath()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L32) → `String`; [getReferencedFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L34) → `ReferencedFile`; [getUnreferencedContent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L42) → `byte[]`; [getFileId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L51) → `String`; [hasContent()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L66) → `boolean`; [isFileRelated()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L101) → `boolean`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getFilename` | `getFieldAsString` | `Filename` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L27) |
| `getContentType` | `getFieldAsString` | `ContentType` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L28) |
| `getURL` | `getFieldAsString` | `URL` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L29) |
| `getTitle` | `getFieldAsString` | `Title` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L30) |
| `getTranscript` | `getFieldAsString` | `Transcript` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L31) |
| `getAttachmentExtractedPath` | `getFieldAsString` | `attachment_extracted_path` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L32) |

## iped.parsers.ufed.model.BaseModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L24) · herda `—` · implementa `Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-5923250360810627885L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L26) |
| `modelType` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L28) |
| `id` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L29) |
| `fields` | `Map<String, Object>` | map | `new TreeMap<>(new FieldsComparator())` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L30) |
| `attributes` | `Map<String, String>` | map | `new LinkedHashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L31) |
| `additionalInfo` | `List<KeyValueModel>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L32) |
| `jumpTargets` | `Set<JumpTarget>` | collection | `new HashSet<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L33) |
| `relatedModels` | `List<BaseModel>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L34) |
| `otherModelFields` | `Map<String, List<BaseModel>>` | map | `new LinkedHashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L35) |
| `referenceLoaded` | `boolean` | scalar-or-object | `false` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L37) |

Getters sem parâmetros (incluem propriedades computadas): [getFields()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L62) → `Map<String, Object>`; [getAttributes()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L148) → `Map<String, String>`; [getAdditionalInfo()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L152) → `List<KeyValueModel>`; [getJumpTargets()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L156) → `Set<JumpTarget>`; [getRelatedModels()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L160) → `List<BaseModel>`; [getOtherModelFields()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L164) → `Map<String, List<BaseModel>>`; [getDeletedState()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L169) → `String`; [getDecodingConfidence()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L173) → `String`; [isRelated()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L177) → `boolean`; [isDeleted()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L181) → `boolean`; [getSourceIndex()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L185) → `int`; [getExtractionId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L193) → `int`; [getMediaType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L201) → `MediaType`; [getModelType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L208) → `String`; [getId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L212) → `String`; [getPaId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L220) → `String`; [isReferenceLoaded()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L228) → `boolean`.

## iped.parsers.ufed.model.BaseModel$DeletedState

`ENUM` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L39) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `Unknown` (enum) (static) | `DeletedState` | scalar-or-object | `new DeletedState()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L40) |
| `Intact` (enum) (static) | `DeletedState` | scalar-or-object | `new DeletedState()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L40) |
| `Deleted` (enum) (static) | `DeletedState` | scalar-or-object | `new DeletedState()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L40) |
| `Missed` (enum) (static) | `DeletedState` | scalar-or-object | `new DeletedState()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L40) |
| `Trash` (enum) (static) | `DeletedState` | scalar-or-object | `new DeletedState()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L40) |

## iped.parsers.ufed.model.BaseModel$FieldsComparator

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L244) · herda `—` · implementa `Comparator<String>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `rankingMap` (static) | `Map<String, Integer>` | map | `new HashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L246) |

## iped.parsers.ufed.model.Chat

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L19) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-568791121571161053L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L21) |
| `TYPE_ONEONONE` (static) | `String` | scalar-or-object | `"OneOnOne" ⇒ OneOnOne` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L23) |
| `TYPE_GROUP` (static) | `String` | scalar-or-object | `"Group" ⇒ Group` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L24) |
| `TYPE_BROADCAST` (static) | `String` | scalar-or-object | `"Broadcast" ⇒ Broadcast` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L25) |
| `TYPE_UNKNOWN` (static) | `String` | scalar-or-object | `"Unknown" ⇒ Unknown` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L26) |
| `SOURCE_WHATSAPP` (static) | `String` | scalar-or-object | `"WhatsApp" ⇒ WhatsApp` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L28) |
| `SOURCE_WHATSAPP_BUSINESS` (static) | `String` | scalar-or-object | `"WhatsApp Business" ⇒ WhatsApp Business` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L29) |
| `SOURCE_TELEGRAM` (static) | `String` | scalar-or-object | `"Telegram" ⇒ Telegram` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L30) |
| `participants` | `List<Party>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L32) |
| `photos` | `List<ContactPhoto>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L33) |
| `messages` | `List<InstantMessage>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L35) |
| `messagesByIdentifier` | `ConcurrentHashMap<String, InstantMessage>` | map | `new ConcurrentHashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L36) |
| `messagesByUfedId` | `ConcurrentHashMap<String, InstantMessage>` | map | `new ConcurrentHashMap<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L37) |
| `activityLog` | `List<ChatActivity>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L39) |
| `referencedAccount` | `Optional<ReferencedAccountable>` | scalar-or-object | `Optional.empty()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L41) |

Getters sem parâmetros (incluem propriedades computadas): [getSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L48) → `String`; [getServiceIdentifier()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L49) → `String`; [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L50) → `String`; [getFieldId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L51) → `String`; [getStartTime()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L52) → `Date`; [getLastActivity()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L53) → `Date`; [getAccount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L54) → `String`; [getChatType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L55) → `String`; [getParticipants()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L58) → `List<Party>`; [getPhoneOwnerParticipant()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L62) → `Optional<Party>`; [getOtherParticipants()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L66) → `List<Party>`; [getPhotos()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L70) → `List<ContactPhoto>`; [getMessages()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L74) → `List<InstantMessage>`; [getActivityLog()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L78) → `List<ChatActivity>`; [getReferencedAccount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L103) → `Optional<ReferencedAccountable>`; [isGroup()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L111) → `boolean`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getSource` | `getFieldAsString` | `Source` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L48) |
| `getServiceIdentifier` | `getFieldAsString` | `ServiceIdentifier` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L49) |
| `getName` | `getFieldAsString` | `Name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L50) |
| `getFieldId` | `getFieldAsString` | `Id` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L51) |
| `getStartTime` | `getField` | `StartTime` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L52) |
| `getLastActivity` | `getField` | `LastActivity` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L53) |
| `getAccount` | `getFieldAsString` | `Account` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L54) |
| `getChatType` | `getFieldAsString` | `ChatType` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L55) |

## iped.parsers.ufed.model.ChatActivity

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ChatActivity.java#L9) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `1824242543657876491L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ChatActivity.java#L11) |
| `participant` | `Party` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ChatActivity.java#L13) |

Getters sem parâmetros (incluem propriedades computadas): [getAction()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ChatActivity.java#L19) → `String`; [getSystemMessageId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ChatActivity.java#L20) → `UUID`; [getSystemMessageTimeStamp()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ChatActivity.java#L21) → `Date`; [getSystemMessageBody()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ChatActivity.java#L22) → `String`; [getParticipant()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ChatActivity.java#L24) → `Party`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getAction` | `getFieldAsString` | `Action` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ChatActivity.java#L19) |
| `getSystemMessageId` | `getField` | `SystemMessageId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ChatActivity.java#L20) |
| `getSystemMessageTimeStamp` | `getField` | `SystemMessageTimeStamp` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ChatActivity.java#L21) |
| `getSystemMessageBody` | `getFieldAsString` | `SystemMessageBody` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ChatActivity.java#L22) |

## iped.parsers.ufed.model.Contact

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Contact.java#L13) · herda `Accountable` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `9129744519486979882L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Contact.java#L15) |
| `referencedContact` | `Optional<ReferencedAccountable>` | scalar-or-object | `Optional.empty()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Contact.java#L18) |

Getters sem parâmetros (incluem propriedades computadas): [getType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Contact.java#L25) → `String`; [getGroup()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Contact.java#L26) → `String`; [getInteractionStatuses()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Contact.java#L27) → `String`; [getReferencedContact()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Contact.java#L29) → `Optional<ReferencedAccountable>`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getType` | `getFieldAsString` | `Type` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Contact.java#L25) |
| `getGroup` | `getFieldAsString` | `Group` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Contact.java#L26) |
| `getInteractionStatuses` | `getFieldAsString` | `InteractionStatuses` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Contact.java#L27) |

## iped.parsers.ufed.model.ContactEntry

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactEntry.java#L8) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `8086132367609753299L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactEntry.java#L10) |

Getters sem parâmetros (incluem propriedades computadas): [getCategory()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactEntry.java#L16) → `String`; [getValue()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactEntry.java#L17) → `String`; [getDomain()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactEntry.java#L18) → `String`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getCategory` | `getFieldAsString` | `Category` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactEntry.java#L16) |
| `getValue` | `getFieldAsString` | `Value` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactEntry.java#L17) |
| `getDomain` | `getFieldAsString` | `Domain` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactEntry.java#L18) |

## iped.parsers.ufed.model.ContactPhoto

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactPhoto.java#L12) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-7306239929532046153L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactPhoto.java#L14) |
| `referencedFile` | `Optional<ReferencedFile>` | scalar-or-object | `Optional.empty()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactPhoto.java#L16) |

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactPhoto.java#L23) → `String`; [getPhotoNodeId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactPhoto.java#L24) → `String`; [getUrl()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactPhoto.java#L25) → `String`; [getReferencedFile()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactPhoto.java#L27) → `Optional<ReferencedFile>`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getName` | `getFieldAsString` | `Name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactPhoto.java#L23) |
| `getPhotoNodeId` | `getFieldAsString` | `PhotoNodeId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactPhoto.java#L24) |
| `getUrl` | `getFieldAsString` | `Url` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactPhoto.java#L25) |

## iped.parsers.ufed.model.Coordinate

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Coordinate.java#L11) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-958609997234875590L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Coordinate.java#L13) |
| `referencedLocation` | `ReferencedLocation` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Coordinate.java#L15) |

Getters sem parâmetros (incluem propriedades computadas): [getLongitude()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Coordinate.java#L21) → `String`; [getLatitude()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Coordinate.java#L22) → `String`; [getReferencedLocation()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Coordinate.java#L24) → `ReferencedLocation`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getLongitude` | `getFieldAsString` | `Longitude` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Coordinate.java#L21) |
| `getLatitude` | `getFieldAsString` | `Latitude` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Coordinate.java#L22) |

## iped.parsers.ufed.model.Email

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L11) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `8185611534854025504L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L12) |
| `from` | `Optional<Party>` | scalar-or-object | `Optional.empty()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L13) |
| `to` | `List<Party>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L14) |
| `cc` | `List<Party>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L15) |
| `bcc` | `List<Party>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L16) |
| `attachments` | `List<Attachment>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L17) |

Getters sem parâmetros (incluem propriedades computadas): [getFolder()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L24) → `String`; [getSubject()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L25) → `String`; [getBody()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L26) → `String`; [getSnippet()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L27) → `String`; [getTimeStamp()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L28) → `Date`; [getEmailHeader()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L29) → `String`; [getAccount()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L30) → `String`; [getStatus()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L31) → `String`; [getSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L32) → `String`; [getLabels()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L34) → `List<String>`; [getFrom()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L39) → `Optional<Party>`; [getTo()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L41) → `List<Party>`; [getCc()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L42) → `List<Party>`; [getBcc()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L43) → `List<Party>`; [getAttachments()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L44) → `List<Attachment>`; [isFromPhoneOwner()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L46) → `boolean`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getFolder` | `getFieldAsString` | `Folder` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L24) |
| `getSubject` | `getFieldAsString` | `Subject` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L25) |
| `getBody` | `getFieldAsString` | `Body` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L26) |
| `getSnippet` | `getFieldAsString` | `Snippet` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L27) |
| `getTimeStamp` | `getField` | `TimeStamp` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L28) |
| `getEmailHeader` | `getFieldAsString` | `EmailHeader` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L29) |
| `getAccount` | `getFieldAsString` | `Account` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L30) |
| `getStatus` | `getFieldAsString` | `Status` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L31) |
| `getSource` | `getFieldAsString` | `Source` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L32) |
| `getLabels` | `getFieldAsList` | `Labels` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L35) |

## iped.parsers.ufed.model.ForwardedMessageData

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ForwardedMessageData.java#L8) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-8207503266072934828L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ForwardedMessageData.java#L10) |
| `originalSender` | `Party` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ForwardedMessageData.java#L12) |

Getters sem parâmetros (incluem propriedades computadas): [getLabel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ForwardedMessageData.java#L18) → `String`; [getTimeCreated()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ForwardedMessageData.java#L19) → `Date`; [getOriginalSender()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ForwardedMessageData.java#L21) → `Party`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getLabel` | `getFieldAsString` | `Label` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ForwardedMessageData.java#L18) |
| `getTimeCreated` | `getField` | `TimeCreated` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ForwardedMessageData.java#L19) |

## iped.parsers.ufed.model.GenericModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/GenericModel.java#L6) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `3266298225119371138L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/GenericModel.java#L8) |

## iped.parsers.ufed.model.InstantMessage

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L19) · herda `BaseModel` · implementa `Comparable<InstantMessage>`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-6119178123925362471L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L21) |
| `EMPTY_GUID` (static) | `String` | scalar-or-object | `"00000000-0000-0000-0000-000000000000" ⇒ 00000000-0000-0000-0000-000000000000` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L23) |
| `chat` | `Chat` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L44) |
| `from` | `Party` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L45) |
| `to` | `List<Party>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L46) |
| `attachments` | `List<Attachment>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L47) |
| `sharedContacts` | `List<Contact>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L48) |
| `messageExtraData` | `InstantMessageExtraData` | scalar-or-object | `new InstantMessageExtraData()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L49) |
| `embeddedMessage` | `InstantMessage` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L51) |
| `activityLog` | `ChatActivity` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L52) |
| `position` | `Coordinate` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L53) |

Getters sem parâmetros (incluem propriedades computadas): [getBody()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L65) → `String`; [getType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L66) → `String`; [getPlatform()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L67) → `String`; [getIdentifier()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L68) → `String`; [getTimeStamp()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L69) → `Date`; [getSource()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L70) → `String`; [getLabel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L71) → `String`; [getSourceApplication()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L72) → `String`; [isLocationSharing()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L73) → `boolean`; [getSubject()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L74) → `String`; [getStatus()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L76) → `MessageStatus`; [getChat()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L80) → `Chat`; [getFrom()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L85) → `Optional<Party>`; [getTo()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L93) → `List<Party>`; [getAttachments()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L97) → `List<Attachment>`; [getForwardedEmbeddedMessage()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L104) → `Optional<InstantMessage>`; [getForwardedEmbeddedAttachments()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L115) → `List<Attachment>`; [getOwnAttachmentsNotForwarded()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L134) → `List<Attachment>`; [getAllAttachments()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L154) → `List<Attachment>`; [getSharedContacts()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L178) → `List<Contact>`; [getExtraData()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L182) → `InstantMessageExtraData`; [getEmbeddedMessage()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L186) → `Optional<InstantMessage>`; [getPosition()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L194) → `Coordinate`; [getActivityLog()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L202) → `ChatActivity`; [isSystemMessage()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L211) → `boolean`; [isFromPhoneOwner()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L215) → `boolean`; [getLabels()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L223) → `List<String>`; [getOwnLabels()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L233) → `Set<String>`; [isEdited()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L277) → `boolean`; [isReplyMessage()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L281) → `boolean`; [isForwardedMessage()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L287) → `boolean`; [getAnchorId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L393) → `String`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getBody` | `getFieldAsString` | `Body` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L65) |
| `getType` | `getFieldAsString` | `Type` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L66) |
| `getPlatform` | `getFieldAsString` | `Platform` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L67) |
| `getIdentifier` | `getFieldAsString` | `Identifier` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L68) |
| `getTimeStamp` | `getField` | `TimeStamp` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L69) |
| `getSource` | `getFieldAsString` | `Source` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L70) |
| `getLabel` | `getFieldAsString` | `Label` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L71) |
| `getSourceApplication` | `getFieldAsString` | `SourceApplication` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L72) |
| `isLocationSharing` | `getField` | `IsLocationSharing` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L73) |
| `getSubject` | `getFieldAsString` | `Subject` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L74) |
| `getStatus` | `getFieldAsString` | `Status` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L77) |
| `getLabels` | `getFieldAsList` | `Labels` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L224) |
| `getOwnLabels` | `getField` | `Labels` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L236) |
| `hasLabel` | `getField` | `Labels` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L261) |

## iped.parsers.ufed.model.InstantMessage$CallStatus

`ENUM` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L40) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `Unknown` (enum) (static) | `CallStatus` | scalar-or-object | `new CallStatus()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L41) |
| `NotEstablishedUnknownReason` (enum) (static) | `CallStatus` | scalar-or-object | `new CallStatus()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L41) |
| `Established` (enum) (static) | `CallStatus` | scalar-or-object | `new CallStatus()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L41) |
| `Missed` (enum) (static) | `CallStatus` | scalar-or-object | `new CallStatus()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L41) |
| `Rejected` (enum) (static) | `CallStatus` | scalar-or-object | `new CallStatus()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L41) |

## iped.parsers.ufed.model.InstantMessage$MessageStatus

`ENUM` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L25) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `Unknown` (enum) (static) | `MessageStatus` | scalar-or-object | `new MessageStatus()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L26) |
| `Default` (enum) (static) | `MessageStatus` | scalar-or-object | `new MessageStatus()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L26) |
| `Unsent` (enum) (static) | `MessageStatus` | scalar-or-object | `new MessageStatus()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L26) |
| `Sent` (enum) (static) | `MessageStatus` | scalar-or-object | `new MessageStatus()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L26) |
| `Delivered` (enum) (static) | `MessageStatus` | scalar-or-object | `new MessageStatus()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L26) |
| `Read` (enum) (static) | `MessageStatus` | scalar-or-object | `new MessageStatus()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L26) |
| `Unread` (enum) (static) | `MessageStatus` | scalar-or-object | `new MessageStatus()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L26) |

## iped.parsers.ufed.model.InstantMessageExtraData

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessageExtraData.java#L12) · herda `—` · implementa `Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `7156735745956175538L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessageExtraData.java#L14) |
| `messageLabels` | `List<MessageLabel>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessageExtraData.java#L16) |
| `forwardedMessage` | `ForwardedMessageData` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessageExtraData.java#L17) |
| `quotedMessage` | `QuotedMessageData` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessageExtraData.java#L18) |
| `replyMessage` | `ReplyMessageData` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessageExtraData.java#L19) |
| `otherData` | `List<BaseModel>` | collection | `new ArrayList<>()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessageExtraData.java#L20) |

Getters sem parâmetros (incluem propriedades computadas): [getMessageLabels()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessageExtraData.java#L22) → `List<MessageLabel>`; [getForwardedMessage()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessageExtraData.java#L26) → `Optional<ForwardedMessageData>`; [getQuotedMessage()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessageExtraData.java#L34) → `Optional<QuotedMessageData>`; [getReplyMessage()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessageExtraData.java#L42) → `Optional<ReplyMessageData>`; [getOtherData()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessageExtraData.java#L50) → `List<BaseModel>`.

## iped.parsers.ufed.model.JumpTarget

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/JumpTarget.java#L12) · herda `—` · implementa `Serializable`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `5023511640740911716L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/JumpTarget.java#L14) |
| `id` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/JumpTarget.java#L16) |
| `isModel` | `boolean` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/JumpTarget.java#L17) |

Getters sem parâmetros (incluem propriedades computadas): [getId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/JumpTarget.java#L19) → `String`; [isModel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/JumpTarget.java#L25) → `boolean`; [hashCode()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/JumpTarget.java#L52) → `int`.

## iped.parsers.ufed.model.KeyValueModel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/KeyValueModel.java#L8) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `7457842257760567678L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/KeyValueModel.java#L9) |

Getters sem parâmetros (incluem propriedades computadas): [getKey()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/KeyValueModel.java#L15) → `String`; [getValue()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/KeyValueModel.java#L16) → `String`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getKey` | `getFieldAsString` | `Key` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/KeyValueModel.java#L15) |
| `getValue` | `getFieldAsString` | `Value` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/KeyValueModel.java#L16) |

## iped.parsers.ufed.model.MessageLabel

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/MessageLabel.java#L8) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `7409005813881439153L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/MessageLabel.java#L10) |

Getters sem parâmetros (incluem propriedades computadas): [getLabel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/MessageLabel.java#L16) → `String`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getLabel` | `getFieldAsString` | `Label` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/MessageLabel.java#L16) |

## iped.parsers.ufed.model.Party

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L15) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-8316756774909953715L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L17) |
| `SYSTEM_MESSAGE` (static) | `String` | scalar-or-object | `"System Message" ⇒ System Message` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L19) |
| `referencedContact` | `Optional<ReferencedAccountable>` | scalar-or-object | `Optional.empty()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L21) |

Getters sem parâmetros (incluem propriedades computadas): [getIdentifier()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L28) → `String`; [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L29) → `String`; [getDateDelivered()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L30) → `Date`; [getDateRead()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L31) → `Date`; [getDatePlayed()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L32) → `Date`; [isPhoneOwner()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L34) → `boolean`; [isGroupAdmin()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L39) → `boolean`; [isSystemMessage()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L44) → `boolean`; [getReferencedContact()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L48) → `Optional<ReferencedAccountable>`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getIdentifier` | `getFieldAsString` | `Identifier` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L28) |
| `getName` | `getFieldAsString` | `Name` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L29) |
| `getDateDelivered` | `getField` | `DateDelivered` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L30) |
| `getDateRead` | `getField` | `DateRead` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L31) |
| `getDatePlayed` | `getField` | `DatePlayed` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L32) |
| `isPhoneOwner` | `getField` | `IsPhoneOwner` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L35) |
| `isGroupAdmin` | `getField` | `IsGroupAdmin` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L40) |

## iped.parsers.ufed.model.QuotedMessageData

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/QuotedMessageData.java#L6) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `7261352646322121901L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/QuotedMessageData.java#L8) |

Getters sem parâmetros (incluem propriedades computadas): [getOriginalMessageID()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/QuotedMessageData.java#L15) → `String`; [getReferenceId()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/QuotedMessageData.java#L16) → `String`; [getLabel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/QuotedMessageData.java#L17) → `String`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getOriginalMessageID` | `getFieldAsString` | `OriginalMessageID` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/QuotedMessageData.java#L15) |
| `getReferenceId` | `getFieldAsString` | `ReferenceId` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/QuotedMessageData.java#L16) |
| `getLabel` | `getFieldAsString` | `Label` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/QuotedMessageData.java#L17) |

## iped.parsers.ufed.model.ReplyMessageData

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ReplyMessageData.java#L5) · herda `BaseModel` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `5592672053101949285L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ReplyMessageData.java#L7) |
| `instantMessage` | `InstantMessage` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ReplyMessageData.java#L9) |

Getters sem parâmetros (incluem propriedades computadas): [getLabel()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ReplyMessageData.java#L15) → `String`; [getOriginalMessageID()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ReplyMessageData.java#L16) → `String`; [getInstantMessage()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ReplyMessageData.java#L18) → `InstantMessage`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getLabel` | `getFieldAsString` | `Label` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ReplyMessageData.java#L15) |
| `getOriginalMessageID` | `getFieldAsString` | `OriginalMessageID` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ReplyMessageData.java#L16) |

## iped.parsers.ufed.model.UserAccount

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/UserAccount.java#L8) · herda `Accountable` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `serialVersionUID` (static) | `long` | scalar-or-object | `-86919640944906671L` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/UserAccount.java#L10) |

Getters sem parâmetros (incluem propriedades computadas): [getUsername()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/UserAccount.java#L16) → `String`; [getPassword()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/UserAccount.java#L17) → `String`; [getServerAddress()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/UserAccount.java#L18) → `String`; [getTimeCreated()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/UserAccount.java#L19) → `Date`.

### Acessos a campos dinâmicos

| Método Java | Acesso | Campo literal/expressão | Código |
|---|---|---|---|
| `getUsername` | `getFieldAsString` | `Username` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/UserAccount.java#L16) |
| `getPassword` | `getFieldAsString` | `Password` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/UserAccount.java#L17) |
| `getServerAddress` | `getFieldAsString` | `ServerAddress` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/UserAccount.java#L18) |
| `getTimeCreated` | `getField` | `TimeCreated` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/UserAccount.java#L19) |

## iped.parsers.ufed.reference.AbstractReferencedItem

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/AbstractReferencedItem.java#L5) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `item` | `IItemReader` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/AbstractReferencedItem.java#L7) |

Getters sem parâmetros (incluem propriedades computadas): [getItem()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/AbstractReferencedItem.java#L13) → `IItemReader`.

## iped.parsers.ufed.reference.ReferencedAccountable

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedAccountable.java#L7) · herda `AbstractReferencedItem` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedAccountable.java#L13) → `String`; [getPhoneNumber()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedAccountable.java#L17) → `String`; [getUsername()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedAccountable.java#L21) → `String`; [getUserID()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedAccountable.java#L25) → `String`.

## iped.parsers.ufed.reference.ReferencedFile

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedFile.java#L14) · herda `AbstractReferencedItem` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `childPornSets` | `List<String>` | collection | `Collections.emptyList()` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedFile.java#L16) |

Getters sem parâmetros (incluem propriedades computadas): [getChildPornSets()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedFile.java#L27) → `List<String>`; [getHash()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedFile.java#L31) → `String`; [getLength()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedFile.java#L39) → `Long`; [getTrueExt()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedFile.java#L43) → `String`; [getThumb()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedFile.java#L47) → `byte[]`; [getTranscription()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedFile.java#L51) → `String`; [getTranscriptConfidence()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedFile.java#L55) → `String`; [getDuration()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedFile.java#L59) → `Float`.

## iped.parsers.ufed.reference.ReferencedLocation

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedLocation.java#L8) · herda `AbstractReferencedItem` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

Getters sem parâmetros (incluem propriedades computadas): [getLocations()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedLocation.java#L14) → `String`; [getType()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedLocation.java#L18) → `String`; [getName()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedLocation.java#L22) → `String`; [getDescription()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedLocation.java#L26) → `String`; [getStreet1()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedLocation.java#L30) → `String`; [getHouseNumber()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedLocation.java#L34) → `String`; [getCity()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedLocation.java#L38) → `String`; [getState()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedLocation.java#L42) → `String`; [getCountry()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedLocation.java#L46) → `String`; [getPositionAddress()](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedLocation.java#L50) → `String`.

## iped.parsers.ufed.util.UfedUtils

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/util/UfedUtils.java#L11) · herda `—` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

### Chamadas candidatas de projeção e ligação

| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |
|---|---|---|---|---|
| `removeUfedMetadata` | `metadata.remove` | `ExtraProperties.UFED_META_PREFIX + property` | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/util/UfedUtils.java#L30) |

## Testes e fixtures da família

Fixtures são listadas por caminho; não foram executadas nesta catalogação.

- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/ufed/ReportGeneratorTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/ufed/ReportGeneratorTest.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/ufed/UfedChatFixtures.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/ufed/UfedChatFixtures.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/ufed/UfedChatParserTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/ufed/UfedChatParserTest.java#L1)
- [iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/ufed/model/InstantMessageAttachmentsTest.java](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/ufed/model/InstantMessageAttachmentsTest.java#L1)
